# Codex Skills

Библиотека из **10 скиллов** для разработки, ревью и рефакторинга. Две независимые группы можно устанавливать целиком или по отдельности. Все инструкции на русском языке.

[Установка](docs/installation.md) · [Автовыбор скиллов](global/AGENTS.md) · [Backend и 22 этапа](docs/backend/README.md) · [Frontend и 134 решения](docs/frontend/standards.md) · [Каталог зависимостей](catalog.json)

## Установить через Codex

Чтобы установить все 10 скиллов и настроить их выбор в разных проектах, отправьте Codex одно сообщение.

> Установи все скиллы и глобальный AGENTS.md из https://github.com/traden0de/codex-skills. Следуй корневому AGENTS.md, проверь установку обоих компонентов. Сохрани мои локальные правила и покажи расхождения, если они есть.

Если нужны только скиллы, используйте этот запрос.

> Установи все скиллы из https://github.com/traden0de/codex-skills в мой пользовательский каталог Codex. Склонируй репозиторий, прочитай README.md и AGENTS.md, проверь установщик, выполни установку и проверь результат. Сохрани локальные изменения, если они есть.

Для выборочной установки замените «все скиллы» на «группу backend», «группу frontend» или «backend-go и backend-review». Установщик подключит общее ядро соответствующей группы.

**Открытый доступ.** Коллекцию можно скачать [одним ZIP-файлом](https://github.com/traden0de/codex-skills/archive/refs/heads/main.zip) или клонировать по HTTPS без авторизации в GitHub.

[Инструкция по установке, проверке и обновлению](docs/installation.md) · [Инструкции для Codex](AGENTS.md)

## Автовыбор скиллов

[Глобальный AGENTS.md](global/AGENTS.md) просит Codex определить стек по коду проекта, назвать выбранные скиллы до правок и учитывать местные соглашения. Например, для формы на React и нового эндпоинта в NestJS нужны `frontend-development` и `backend-nestjs`. При ревью этих же изменений основными станут `frontend-review` и `backend-review`.

Если скиллы уже установлены, достаточно одной просьбы.

> Установи только глобальный AGENTS.md из https://github.com/traden0de/codex-skills по инструкции в docs/installation.md. Проверь результат и сохрани мои локальные правила.

Команда `--all` устанавливает только скиллы. Для глобальных правил есть отдельная [установка и проверка](docs/installation.md#глобальные-правила). Корневой [AGENTS.md](AGENTS.md) относится к работе с этой коллекцией и остаётся в репозитории.

## Backend

| Скилл | Для чего нужен |
|---|---|
| [`$backend-development`](skills/backend-development/SKILL.md) | Выбор архитектуры, API, БД, очереди, интеграции и эксплуатация |
| [`$backend-go`](skills/backend-go/SKILL.md) | Go, net/http, Chi, Gin, Fiber, конкурентность, CLI |
| [`$backend-nestjs`](skills/backend-nestjs/SKILL.md) | NestJS, модули, DI, DTO, Pipes и Guards |
| [`$backend-express`](skills/backend-express/SKILL.md) | Express на TS или JS, middleware и обработка ошибок |
| [`$backend-python`](skills/backend-python/SKILL.md) | FastAPI, Django, DRF, Flask и asyncio |
| [`$backend-review`](skills/backend-review/SKILL.md) | Аудит контрактов, целостности и отказов без изменения файлов |
| [`$backend-refactoring`](skills/backend-refactoring/SKILL.md) | Четыре уровня переработки с сохранением поведения |

[Примеры вызова и карта решений](docs/backend/README.md) · [Как запустить проверки](docs/backend/verification.md)

## Frontend

| Скилл | Для чего нужен | Пример запроса |
|---|---|---|
| [`$frontend-development`](docs/frontend/development.md) | Создание и доработка интерфейсов | Добавь форму с несколькими email и обработкой ошибок |
| [`$frontend-review`](docs/frontend/review.md) | Поиск проблем без изменения файлов | Проверь текущий diff и предложи исправления |
| [`$frontend-refactoring`](docs/frontend/refactoring.md) | От форматирования до согласованной миграции | Разверни JSX и SCSS, сохрани поведение |

Для обеих групп разрешён автоматический выбор. Чтобы явно задать режим работы, начните запрос со знака `$` и имени скилла.

[Стандарт из 134 решений](docs/frontend/standards.md) · [Примеры трёх архитектур](skills/frontend-development/assets/examples/) · [Результаты испытаний](docs/frontend/verification.md)

## Установить вручную

Понадобятся Git и Python 3.9 или новее. Используется стандартная библиотека Python.

```sh
git clone --depth 1 https://github.com/traden0de/codex-skills.git
cd codex-skills
python -X utf8 install.py --all --dry-run
python -X utf8 install.py --all
python -X utf8 install.py --all --check
```

При желании установите глобальные правила из той же папки.

```sh
python -X utf8 install.py --global-agents --dry-run
python -X utf8 install.py --global-agents
python -X utf8 install.py --global-agents --check
```

В зависимости от системы команда запуска Python может называться `python3` или `py -3`. Если Python недоступен, используйте [установку без Python](docs/installation.md#без-python). Начните новый чат и проверьте скилл явным вызовом.

Повторный запуск оставляет одинаковые копии без изменений. При отличиях в одноимённых папках установщик останавливается до записи. Скиллы добавляются в пользовательский каталог. Репозиторий приложения и его зависимости остаются без изменений.

## Добавить новый скилл в коллекцию

1. Создайте `skills/<имя>/SKILL.md` с полями `name` и `description`. Имя в заголовке должно совпадать с именем каталога. Используйте строчные латинские буквы, цифры и дефисы.
2. Укажите группу и зависимости в [catalog.json](catalog.json). Пустой список `requires` подходит независимому скиллу.
3. Добавьте пример вызова в документацию и строку в каталог выше. Поддерживайте ссылки относительно текущего файла.
4. Запустите `python -X utf8 install.py --all --dry-run --dest ./tmp-check` и `python -X utf8 -m unittest discover -s tests -v`. Проверьте скилл на изолированной задаче. Не публикуйте секреты, личные настройки или рабочие данные.
