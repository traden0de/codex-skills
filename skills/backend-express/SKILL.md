---
name: backend-express
description: "Создавай и дорабатывай самостоятельные API, routers, middleware, обработчики ошибок, webhook и BFF на Express для JavaScript или TypeScript. Когда Express служит транспортом NestJS, сохраняй архитектуру NestJS и используй backend-nestjs."
---

# Express

Выясни major-версию Express, способ регистрации middleware, зависимости, тестовый раннер и модель модулей Node. Прочитай [правила Node.js](../backend-development/references/node.md) и [профиль Express](references/express.md). Остальные темы выбери по [карте](../backend-development/references/map.md).

Отделяй сборку приложения от открытия порта. Проверяй параметры за пределами типовой модели TS, передавай проверенные значения прикладной операции, обработай отказ ровно один раз. В существующем JS не начинай миграцию на TS без запроса. Для нового сервиса по умолчанию TypeScript.

Проверь приложение через реальный router, успешный результат, ошибочный ввод, отсутствие данных, отказ зависимостей и порядок middleware. Учитывай [общую проверку](../backend-development/references/checks.md). Пример [фабрики Express 5](assets/createApp.ts) работает без запуска постоянного сервера и принимает подставной источник.
