import css from './css.mjs';

export default {
    ...css,
    overrides: [
        {
            files: ['**/*.scss'],
            extends: ['stylelint-config-standard-scss'],
            customSyntax: 'postcss-scss',
            rules: css.rules,
        },
        ...css.overrides,
    ],
};
