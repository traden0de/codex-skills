# Backend для Codex

[Вся коллекция](../../README.md) · [Установка и обновление](../installation.md) · [Проверки и ограничения](verification.md)

Семь скиллов образуют одну группу. Общее ядро отвечает за сквозные решения, четыре профиля учитывают язык и фреймворк. Ревью и рефакторинг доступны независимо. Установка одного профиля автоматически добавляет backend-development.

## Как начать

В чате Codex отправьте одну просьбу.

> Установи группу backend из https://github.com/traden0de/codex-skills по AGENTS.md. Проверь установку. Сохрани имеющиеся локальные изменения.

В клоне репозитория можно выполнить те же операции вручную.

```sh
python -X utf8 install.py --group backend --dry-run
python -X utf8 install.py --group backend
python -X utf8 install.py --group backend --check
```

Для Go и ревью достаточно `python -X utf8 install.py --skill backend-go backend-review`. Для установки скиллов через этот скрипт нужен только Python 3.9+. Сами приложения используют инструменты выбранного стека. Установка скиллов не добавляет библиотеки или серверы в ваш проект.

## Как выбрать скилл

**[`$backend-development`](../../skills/backend-development/SKILL.md)** — проектирование приложения и задачи на стыке технологий. Если выбор открыт, Codex предложит варианты с компромиссами. Слова «на твоё усмотрение» делегируют выбор. Для существующего сервиса действуют локальные соглашения.

> $backend-development Спроектируй сервис бронирования переговорных для существующего frontend. Команда знает Python и Go. Стек на твоё усмотрение. Покажи, как предотвратить двойное бронирование при двух одновременных запросах.

**[`$backend-go`](../../skills/backend-go/SKILL.md)** — HTTP, CLI и фоновые процессы на Go. Подходит для net/http, Chi, Gin и Fiber. Профиль учитывает отмену, работу с ресурсами, обработку ошибок и завершение goroutine.

> $backend-go Добавь чтение заявки по ID в существующий сервис на Chi. Соблюдай контракт ошибок, передавай отмену в хранилище, проверь маршрут через httptest.

**[`$backend-nestjs`](../../skills/backend-nestjs/SKILL.md)** — модули NestJS, границы ответственности провайдеров, валидация и жизненный цикл запроса. Для NestJS поверх Express выбирайте этот профиль.

> $backend-nestjs Добавь частичное обновление заявки. Различай отсутствие поля и явное null. Проверь права, DTO, регистрацию модуля и ответ для текущего клиента.

**[`$backend-express`](../../skills/backend-express/SKILL.md)** — самостоятельные приложения Express. Учитывает версию, порядок middleware, ошибки и существующие соглашения JavaScript или TypeScript.

> $backend-express Раздели создание приложения и открытие порта, добавь маршрут чтения заказа и проверь отказ источника через Supertest.

**[`$backend-python`](../../skills/backend-python/SKILL.md)** — FastAPI, Django, DRF, Flask, синхронные и асинхронные операции. Сохраняет менеджер окружения проекта.

> $backend-python Устрани N+1 в списке заказов Django REST Framework. Сохрани область доступа и формат ответа. Сравни количество запросов на двух объёмах данных.

**[`$backend-review`](../../skills/backend-review/SKILL.md)** — анализ с приоритетами и ссылками на конкретные строки. По умолчанию файлы остаются без изменений.

> $backend-review Проверь текущий diff обработчика заказа. Проследи повтор запроса, отмену, границы транзакции и восстановление после отказа брокера. Для каждой ошибки предложи регрессионный тест.

**[`$backend-refactoring`](../../skills/backend-refactoring/SKILL.md)** — четыре уровня изменений. Уровень 1 меняет только оформление. Уровень 2 допускает локальные упрощения. Уровень 3 разделяет ответственности и файлы. Уровень 4 охватывает согласованные изменения архитектуры и миграции.

> $backend-refactoring Уровень 3. Вынеси оформление заказа из HTTP-обработчика. Сохрани статусы, формат ошибок, границы транзакции и порядок побочных эффектов. Сравни поведение до и после.

## Решения по 22 этапам

| № | Задача | Рабочее решение |
|---|---|---|
| 1 | Организация и стек | Общее [ядро](../../skills/backend-development/SKILL.md) и независимые профили. Новые приложения на Node.js по умолчанию на TS. Действующий JS сохраняется |
| 2 | Архитектура | [Модульный монолит](../../skills/backend-development/references/architecture.md) для растущего приложения. Малому сервису достаточно простых слоёв. Clean, Hexagonal, DDD и микросервисы вводятся по отдельным причинам |
| 3 | Структура файлов | [Один пример для четырёх стеков](../../skills/backend-development/references/architecture.md) с границами транспорта, сценария и данных |
| 4 | Чистый код | [Смысловые блоки](../../skills/backend-development/references/workflow.md), многострочные условия, четыре пробела в TS, JS, Python и SQL, gofmt в Go, два пробела в YAML |
| 5 | Go | [Профиль Go](../../skills/backend-go/references/go.md) с шаблоном обработчика и табличными тестами |
| 6 | NestJS | [Сборка приложения](../../skills/backend-nestjs/references/nest.md), явная DI, проверка DTO и жизненного цикла |
| 7 | Express | [Профиль Express](../../skills/backend-express/references/express.md) и [общие правила Node.js](../../skills/backend-development/references/node.md) |
| 8 | Python | [Язык и конкурентность](../../skills/backend-python/references/python.md), [профили фреймворков](../../skills/backend-python/references/frameworks.md) |
| 9 | API | [REST и OpenAPI](../../skills/backend-development/references/api.md), [GraphQL, gRPC, SSE, WebSocket, BFF и gateway](../../skills/backend-development/references/transports.md) |
| 10 | SQL, ORM, миграции | [Источник данных](../../skills/backend-development/references/storage.md) по задаче, параметризованные запросы, совместимое изменение схемы |
| 11 | Транзакции | [Условная запись](../../skills/backend-development/references/storage.md), владелец commit, идемпотентность и конкурентная проверка |
| 12 | Авторизация | [Границы доверия](../../skills/backend-development/references/security.md) для субъекта, действия, ресурса и организации |
| 13 | Ввод и ошибки | [Контракт ошибок](../../skills/backend-development/references/api.md), раздельные проверки формата, правил и состояния |
| 14 | Конфигурация | [Проверка при запуске](../../skills/backend-development/references/security.md), явные типы и отделение секретов |
| 15 | Наблюдаемость | [Логи и метрики](../../skills/backend-development/references/operations.md) с контекстом запроса и ограниченным набором меток |
| 16 | Redis и производительность | [Измерение и кеширование](../../skills/backend-development/references/operations.md), область ключа и поведение при отказе |
| 17 | Очереди и cron | [Политика доставки](../../skills/backend-development/references/delivery.md), ограничение параллелизма и восстановление |
| 18 | Интеграции | [Сетевые вызовы и webhooks](../../skills/backend-development/references/delivery.md), [боты и CLI](../../skills/backend-development/references/transports.md), [файлы](../../skills/backend-development/references/security.md) |
| 19 | Docker и окружение | [Сборка, готовность и завершение](../../skills/backend-development/references/operations.md) |
| 20 | Тестирование | [Матрица сценариев](../../skills/backend-development/references/checks.md) и [запускаемые примеры](verification.md) |
| 21 | Изменение кода и контракт frontend | [Ревью](../../skills/backend-review/references/audit.md), [инварианты рефакторинга](../../skills/backend-refactoring/references/invariants.md), [совместимость клиента](../../skills/backend-development/references/api.md) |
| 22 | Поставка | [Установщик](../../install.py), [карта зависимостей](../../catalog.json), тесты установки и [инструкция для Codex](../../AGENTS.md) |

## Что скиллы решают самостоятельно

При точечной правке Codex следует проекту и проверяет только затронутое поведение. При открытом архитектурном выборе объясняет последствия и учитывает делегирование. При изменении данных выявляет владельца транзакции, необходимые гарантии и миграционные риски. Задача на разработку кода сама по себе не запускает развёртывание или миграции на рабочей базе. Правила Git общие с frontend, поэтому коммит и отправка выполняются по поручению.
