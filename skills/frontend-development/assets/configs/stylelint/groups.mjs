const groups = [
    [
        'position', 'inset', 'inset-block', 'inset-inline', 'inset-block-start',
        'inset-block-end', 'inset-inline-start', 'inset-inline-end',
        'top', 'right', 'bottom', 'left', 'z-index', 'isolation',
    ],
    [
        'display', 'float', 'clear', 'flex', 'flex-flow', 'flex-direction',
        'flex-wrap', 'flex-grow', 'flex-shrink', 'flex-basis', 'order', 'grid',
        'grid-template', 'grid-template-areas', 'grid-template-columns', 'grid-template-rows',
        'grid-auto-flow', 'grid-auto-columns', 'grid-auto-rows', 'grid-area', 'grid-column',
        'grid-row', 'place-content', 'place-items', 'place-self', 'align-items', 'align-self',
        'align-content', 'justify-content', 'justify-items', 'justify-self', 'gap', 'row-gap',
        'column-gap', 'vertical-align',
    ],
    [
        'box-sizing', 'width', 'height', 'min-width', 'min-height', 'max-width', 'max-height',
        'aspect-ratio',
        'inline-size', 'block-size', 'min-block-size', 'min-inline-size', 'max-inline-size',
        'max-block-size', 'object-fit', 'object-position',
    ],
    [
        'margin', 'margin-block', 'margin-inline', 'margin-top', 'margin-right', 'margin-bottom',
        'margin-left', 'margin-inline-start', 'margin-inline-end', 'margin-block-start',
        'margin-block-end', 'padding', 'padding-block', 'padding-inline', 'padding-top',
        'padding-right', 'padding-bottom', 'padding-left', 'padding-inline-start',
        'padding-inline-end', 'padding-block-start', 'padding-block-end',
    ],
    [
        'overflow', 'overflow-x', 'overflow-y', 'overflow-wrap', 'overscroll-behavior',
        'scroll-behavior', 'scroll-margin', 'scroll-padding', 'text-overflow',
    ],
    [
        'font', 'font-family', 'font-size', 'font-weight', 'font-style', 'font-variant',
        'line-height', 'letter-spacing', 'word-break', 'word-spacing', 'white-space',
        'text-align', 'text-transform', 'text-decoration', 'text-wrap', 'color',
    ],
    [
        'background', 'background-color', 'background-image', 'background-size',
        'background-position', 'background-repeat', 'border', 'border-color', 'border-width',
        'border-style', 'border-radius', 'border-top', 'border-bottom', 'border-left',
        'border-right', 'outline', 'outline-offset', 'box-shadow', 'text-shadow', 'fill', 'stroke',
    ],
    ['cursor', 'pointer-events', 'user-select', 'touch-action', 'resize', 'appearance'],
    [
        'transform', 'translate', 'scale', 'rotate', 'transform-origin', 'opacity', 'visibility',
        'filter', 'backdrop-filter', 'clip-path',
    ],
    [
        'transition', 'transition-duration', 'transition-property', 'transition-delay',
        'transition-timing-function', 'animation', 'animation-name', 'animation-duration',
        'animation-delay', 'animation-timing-function', 'will-change',
    ],
];

export default groups.map((properties) => ({
    properties,
    order: 'flexible',
    emptyLineBefore: 'always',
    noEmptyLineBetween: true,
}));
