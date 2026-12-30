# CSS, SCSS и Modules

- **Расположение.** Локальные стили хранить рядом с компонентом. Глобальные стили, сброс, типографику, токены, миксины и контрольные точки размещать в общей части выбранной архитектуры.
- **Порядок CSS.** Позиционирование → Flexbox, Grid и расположение → размеры → отступы → переполнение → типографика и цвет текста → фон, рамки и тени → взаимодействие → трансформации, прозрачность и фильтры → переходы и анимации. Между непустыми группами одна пустая строка. Учитывать каскад и порядок сокращённых и отдельных свойств.
- **Вложенность.** В CSS/SCSS Modules использовать плоские локальные классы. Допускать вложенность для состояний, псевдоэлементов и зависимых селекторов. Для собственных глобальных стилей применять БЭМ.
- **Имена в стилях.** В Modules — короткие локальные имена в camelCase, например `root`, `header`, `userName`. В глобальных стилях — `user-card__name`. Для переменных — `--color-primary` и `$color-primary`.
- **Токены.** В приложениях выделять базовые значения и смысловые роли, например `--blue-500` и `--color-primary`. Для небольших проектов достаточно одного набора переменных.
- **Единицы.** Для текста предпочитать rem, межстрочный интервал без единиц, отступы через токены, границы в px. Для размеров использовать подходящие относительные или фиксированные единицы и при необходимости `clamp()`.
- **Адаптивность.** Выбирать Mobile First или Desktop First по аудитории, требованиям и существующей реализации. Учитывать основной рабочий сценарий.
- **Медиазапросы.** В SCSS использовать централизованные миксины внутри соответствующего селектора. В CSS располагать медиазапрос рядом с правилом, при поддержке вложенности — внутри него.
- **Качество стилей.** Не сжимать правила в одну строку. Разделять классы и группы свойств. Исключать лишнее дублирование, мёртвые стили, глубокую вложенность, бессмысленные имена, случайные z-index, необоснованные `!important`, inline-стили и `transition: all`. Предусматривать hover, focus-visible, disabled и уменьшение анимации. Не обрезать текст фиксированной высотой и не маскировать переполнение страницы.

Вместо `.card {display:flex;gap:12px;width:100%;padding:16px;background:white}` в новом компоненте используй нужные группы и существующие токены. Определи используемые переменные до подключения примера. В режиме чистого оформления сохрани исходные значения.

```scss
@use '../../styles/breakpoints' as viewport;

.card {
    position: relative;

    display: flex;
    flex-direction: column;
    gap: var(--space-3);

    width: 100%;

    padding: var(--space-4);

    overflow-wrap: anywhere;

    line-height: 1.5;
    color: var(--color-text);

    background-color: var(--color-surface);
    border-radius: var(--radius-md);

    @include viewport.wide {
        padding: var(--space-6);
    }
}

.editButton {
    padding: var(--space-2) var(--space-3);

    color: var(--color-on-primary);

    background-color: var(--color-primary);

    cursor: pointer;

    transition: background-color 160ms ease;

    &:hover:not(:disabled) {
        background-color: var(--color-primary-hover);
    }

    &:focus-visible {
        outline: 2px solid var(--color-focus);
        outline-offset: 3px;
    }

    &:disabled {
        cursor: not-allowed;

        opacity: 0.6;
    }

    @media (prefers-reduced-motion: reduce) {
        transition: none;
    }
}
```

Пример централизованного Mobile First миксина для _breakpoints.scss

```scss
$wide: 64rem;

@mixin wide {
    @media (min-width: $wide) {
        @content;
    }
}
```

В глобальном SCSS сохраняй границу БЭМ-блока. В Modules не копируй дерево DOM в селекторы.

```scss
.user-card {
    display: grid;

    &__name {
        font-weight: 600;
    }

    &--selected {
        outline: 2px solid var(--color-focus);
    }
}
```

Пример двух уровней цветов для :root. Подключай один раз в точке входа. Для темы переопределяй смысловые роли.

```css
:root {
    --blue-700: #1d4ed8;
    --white: #fff;

    --color-primary: var(--blue-700);
    --color-on-primary: var(--white);

    --space-2: 0.5rem;
    --space-3: 0.75rem;
    --space-4: 1rem;
    --space-6: 1.5rem;
}
```

В длинном значении grid-template или box-shadow делай переносы по смыслу. Шаг 4 px допускает реализацию через rem. Сохраняй работоспособность при увеличении шрифта. Локальные CSS-переменные можно располагать перед группами. Свойство box-sizing ставь в начале группы размеров. Обычные селекторы опиши перед их пересекающимися состояниями. Если несколько классов делят состояния focus-visible или disabled, помести блок общих состояний после их базовых правил. Сверь регистр currentColor с настройкой value-keyword-case. Не переставляй зависимые декларации ради формального порядка.
