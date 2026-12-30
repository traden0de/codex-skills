# Установка и проверка

[К каталогу](../README.md) · [Инструкция для Codex](../AGENTS.md)

## Установка одной просьбой

> Установи группу backend из https://github.com/traden0de/codex-skills по инструкции в AGENTS.md. Проверь результат и перечисли установленные скиллы.

Основной репозиторий открыт для чтения по HTTPS. Для скачивания общедоступной версии не требуется вход в GitHub. В среде Codex может понадобиться разрешение на сетевой доступ и запись в пользовательскую папку.

## Установка из Git

Клонирование по HTTPS

```sh
git clone --depth 1 https://github.com/traden0de/codex-skills.git
cd codex-skills
```

Если на компьютере настроен SSH для GitHub, вместо команды HTTPS используйте `git clone --depth 1 git@github.com:traden0de/codex-skills.git`.

Выполняйте следующие команды из корня загруженной копии. В Windows можно заменить `python` на `py -3`, в macOS и Linux — на `python3`. Для установки достаточно Python 3.9+ без внешних пакетов.

| Действие | Команда |
|---|---|
| Посмотреть группы и зависимости | `python -X utf8 install.py --list` |
| Предпросмотр всей коллекции | `python -X utf8 install.py --all --dry-run` |
| Установить всё | `python -X utf8 install.py --all` |
| Установить только frontend | `python -X utf8 install.py --group frontend` |
| Установить все семь backend-скиллов | `python -X utf8 install.py --group backend` |
| Установить Go и Python вместе с общим ядром | `python -X utf8 install.py --skill backend-go backend-python` |
| Проверить установку backend | `python -X utf8 install.py --group backend --check` |
| Установить ревью и общую базу | `python -X utf8 install.py --skill frontend-review` |
| Сверить frontend с этой копией репозитория | `python -X utf8 install.py --group frontend --check` |
| Попробовать в отдельной папке | `python -X utf8 install.py --all --dest ./trial/skills` |

Используйте один способ выбора за вызов. Для нескольких имён достаточно одного флага --skill и списка через пробел. Для изолированной проверки повторите --dest при вызове --check. Флаг --dry-run ничего не записывает. Сам установщик работает с локальными файлами, сеть нужна только для получения репозитория.

## Куда попадут файлы

Корень установки — `$CODEX_HOME/skills`, если CODEX_HOME задан. Иначе используется `~/.codex/skills`. В Windows это обычно `%USERPROFILE%\.codex\skills`.

```text
skills/
    backend-development/
        SKILL.md
        references/
    backend-go/
    backend-nestjs/
    backend-express/
    backend-python/
    backend-review/
    backend-refactoring/
    frontend-development/
        SKILL.md
        agents/
        assets/
        references/
        scripts/
    frontend-review/
        SKILL.md
        agents/
        references/
    frontend-refactoring/
        SKILL.md
        agents/
        references/
```

Общие стандарты групп находятся в backend-development и frontend-development. Все специализации зависят от ядра своей группы. При выборе отдельного backend-review или backend-refactoring для работы с конкретным стеком можно дополнительно указать его профиль. Храните эти папки рядом. Пользовательские проекты, их конфигурации и зависимости установщик не меняет.

## Штатный skill-installer

Штатный установщик принимает пути из репозитория. Он не читает catalog.json, поэтому явно передайте ядро и нужные специализации. Пример установки backend в пустой каталог.

> $skill-installer Установи из traden0de/codex-skills ветки main папки skills/backend-development, skills/backend-go, skills/backend-nestjs, skills/backend-express, skills/backend-python, skills/backend-review и skills/backend-refactoring.

Пример для frontend

> $skill-installer Установи из репозитория traden0de/codex-skills ветки main папки skills/frontend-development, skills/frontend-review и skills/frontend-refactoring. Используй доступ Git. Сначала проверь, нет ли уже установленных копий.

На чистой установке можно передать три пути его штатному скрипту. Пример для системного скилла при стандартном расположении каталога в macOS или Linux.

```sh
python3 ~/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py --repo traden0de/codex-skills --ref main --method git --path skills/frontend-development skills/frontend-review skills/frontend-refactoring
```

Штатный скрипт может остановиться на существующей папке. Для повторной установки или добавления зависимостей удобнее install.py из этой коллекции.

## Без Python

1. Получите копию через Git или скачайте [архив ветки main](https://github.com/traden0de/codex-skills/archive/refs/heads/main.zip) в GitHub и распакуйте в отдельный каталог.
2. Посмотрите [каталог](../catalog.json). Выберите нужные имена и все их зависимости. Для всей коллекции берите только зарегистрированные каталоги из skills.
3. До копирования проверьте все целевые папки. При различиях сохраните локальные файлы и сначала разберите расхождение. Пропустите идентичные копии.
4. Скопируйте отсутствующие папки целиком со скрытыми файлами. Не создавайте дополнительный уровень skills/skills. Сравните перечень и содержимое файлов с источником.
5. Убедитесь, что рядом расположены все необходимые каталоги и внутри каждого есть SKILL.md.

## Повторная установка и обновление

Чтобы проверить новую версию, получите свежую копию репозитория в отдельной папке либо обновите чистый клон через `git pull --ff-only`. Выполните предварительную проверку. При отличиях сравните локальные изменения с новой версией. Прежде чем заменять каталог, сделайте резервную копию за пределами директории скиллов и согласуйте, какие изменения сохранить. Автоматической перезаписи нет.

Код выхода 0 означает успех выбранной операции. При --check код 1 указывает на отсутствующие папки. Код 2 означает конфликт, неверные аргументы или ошибку. Все найденные конфликты проверяются до начала копирования. Если во время записи произошёл сбой, выполните --check и сравните содержимое неполной папки с исходной версией.

## Проверка в Codex

Откройте новый чат и попробуйте `$backend-review Проверь текущие изменения без правок` или `$frontend-review Проверь текущие изменения без правок` для установленной группы в проекте с изменёнными файлами. Если скилл не появился, проверьте CODEX_HOME, расположение SKILL.md и перезапустите приложение. Если Git недоступен, скачайте ZIP и проверьте выбранную папку вручную. Не вставляйте секреты в чат или команды со ссылкой.
