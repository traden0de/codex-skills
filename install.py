"""Установить скиллы или глобальные инструкции Codex из локальной копии. Python 3.9+."""

import argparse
import json
import os
import re
import shutil
import stat
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "skills"


def default_home() -> Path:
    home = os.environ.get("CODEX_HOME") or "~/.codex"
    return Path(home).expanduser()


def read_instructions(path: Path) -> bytes:
    info = path.lstat()
    flags = getattr(info, "st_file_attributes", 0)
    if not stat.S_ISREG(info.st_mode) or flags & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError(f"Ожидался обычный файл без ссылок — {path}")
    return path.read_bytes()


def install_global_agents(home: Path, args: argparse.Namespace) -> int:
    source = ROOT / "global" / "AGENTS.md"
    target = home / "AGENTS.md"
    override = home / "AGENTS.override.md"
    print(f"Глобальные инструкции — {target}")

    if source.resolve() != source:
        raise ValueError("Шаблон глобальных инструкций не должен быть ссылкой.")
    expected = read_instructions(source)
    if not expected.decode("utf-8-sig").strip():
        raise ValueError("Шаблон глобальных инструкций пуст.")

    if os.path.lexists(override) and read_instructions(override).decode("utf-8-sig").strip():
        raise ValueError(f"Приоритет имеет {override}. Сравните инструкции вручную.")

    if os.path.lexists(target):
        if read_instructions(target) != expected:
            raise ValueError(f"Локальный файл {target} отличается. Сравните его с {source}.")
        print("= AGENTS.md — содержимое совпадает")
        return 0

    print("+ AGENTS.md — отсутствует")
    if args.check:
        return 1
    if args.dry_run:
        return 0

    home.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as output:
        output.write(expected)
    if read_instructions(target) != expected:
        raise ValueError(f"Не удалось подтвердить содержимое {target}.")
    print(f"Установлен {target}")
    return 0


def read_catalog():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))

    if not isinstance(catalog, dict) or not catalog:
        raise ValueError("Каталог скиллов пуст или повреждён.")

    for name, entry in catalog.items():
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
            raise ValueError(f"Недопустимое имя скилла {name!r}.")

        if not isinstance(entry, dict) or not isinstance(entry.get("group"), str):
            raise ValueError(f"Не задана группа для {name}.")

        dependencies = entry.get("requires")
        if not isinstance(dependencies, list) or not all(
            isinstance(dep, str) and dep in catalog for dep in dependencies
        ):
            raise ValueError(f"Проверьте зависимости {name}.")

    return catalog


def resolve_selection(catalog, args):
    if args.skill:
        requested = args.skill
    elif args.group:
        requested = [name for name, info in catalog.items() if info["group"] == args.group]
    else:
        requested = list(catalog)

    if not requested:
        raise ValueError(f"Не найдена группа {args.group!r}.")

    selected = []
    visiting = set()

    def add(name):
        if name not in catalog:
            raise ValueError(f"Неизвестный скилл {name!r}.")

        if name in visiting:
            raise ValueError(f"Циклическая зависимость у {name}.")

        if name in selected:
            return

        visiting.add(name)

        for dependency in catalog[name]["requires"]:
            add(dependency)

        visiting.remove(name)
        selected.append(name)

    for name in requested:
        add(name)

    return selected


def snapshot(directory):
    """Сравниваем файлы по содержимому. Не переходим по ссылкам и junction."""
    files = {}

    def visit(path):
        info = path.lstat()
        flags = getattr(info, "st_file_attributes", 0)

        if stat.S_ISLNK(info.st_mode) or flags & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(f"Переход по ссылке запрещён — {path}")

        if stat.S_ISDIR(info.st_mode):
            for item in path.iterdir():
                visit(item)
        elif stat.S_ISREG(info.st_mode):
            files[path.relative_to(directory)] = path.read_bytes()
        else:
            raise ValueError(f"Неподдерживаемый тип файла — {path}")

    visit(directory)
    return files


def install(names, destination, args):
    planned = []
    conflict = False

    if SOURCE.resolve() != SOURCE or not SOURCE.is_dir():
        raise ValueError("Исходный каталог skills недоступен или является ссылкой.")

    if destination == SOURCE or SOURCE in destination.parents:
        raise ValueError("Каталог установки не должен находиться в исходной папке skills.")

    for name in names:
        source = SOURCE / name
        target = destination / name
        expected = snapshot(source)
        skill = expected.get(Path("SKILL.md"), b"").decode("utf-8")
        lines = skill.splitlines()

        if not lines or lines[0] != "---" or "---" not in lines[1:]:
            raise ValueError(f"Отсутствует SKILL.md или его заголовок у {name}.")

        header = lines[1:lines.index("---", 1)]
        if f"name: {name}" not in header or not any(line.startswith("description:") for line in header):
            raise ValueError(f"Проверьте name и description в {name}/SKILL.md.")

        if not os.path.lexists(target):
            print(f"+ {name} — отсутствует")
            planned.append((source, target, expected))
        elif snapshot(target) == expected:
            print(f"= {name} — уже установлен, содержимое совпадает")
        else:
            print(f"! {name} — содержимое отличается, требуется сравнение")
            conflict = True

    if conflict:
        print("Установка остановлена до записи. Существующие файлы сохранены.")
        return 2

    if args.check:
        return 1 if planned else 0

    if args.dry_run:
        return 0

    for source, target, expected in planned:
        destination.mkdir(parents=True, exist_ok=True)
        shutil.copytree(source, target)

        if snapshot(target) != expected:
            raise ValueError(f"Не удалось подтвердить содержимое {target}.")

        print(f"Установлен {target.name}")

    print(f"Проверено скиллов — {len(names)}. Добавлено — {len(planned)}.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--all", action="store_true", help="Все скиллы")
    selection.add_argument("--global-agents", action="store_true", help="Только глобальный AGENTS.md")
    selection.add_argument("--group", metavar="GROUP", help="Группа из catalog.json")
    selection.add_argument("--skill", nargs="+", metavar="NAME", help="Имена скиллов")
    selection.add_argument("--list", action="store_true", help="Показать каталог")

    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Проверить без установки")
    mode.add_argument("--dry-run", action="store_true", help="Показать план без установки")
    parser.add_argument(
        "--dest",
        type=Path,
        help="Каталог скиллов, а для --global-agents — каталог, содержащий AGENTS.md",
    )
    args = parser.parse_args()

    if args.global_agents:
        home = (args.dest or default_home()).expanduser().resolve()
        return install_global_agents(home, args)

    catalog = read_catalog()
    if args.list:
        for name, info in catalog.items():
            dependencies = ", ".join(info["requires"]) or "нет"
            print(f"{info['group']} / {name}   Зависимости — {dependencies}")
        return 0

    destination = (args.dest or default_home() / "skills").expanduser().resolve()
    print(f"Каталог скиллов — {destination}")
    return install(resolve_selection(catalog, args), destination, args)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, shutil.Error) as error:
        print(f"Ошибка установки — {error}", file=sys.stderr)
        sys.exit(2)
