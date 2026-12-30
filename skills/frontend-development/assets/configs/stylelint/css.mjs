import groups from './groups.mjs';

const className = '^[a-z][a-z0-9]*(?:-[a-z0-9]+)*';
const part = '[a-z0-9]+(?:-[a-z0-9]+)*';

export default {
    extends: ['stylelint-config-standard'],
    plugins: ['stylelint-order'],
    rules: {
        'declaration-empty-line-before': null,
        'declaration-no-important': [true, {
            severity: 'warning',
        }],
        'max-nesting-depth': [3, {
            severity: 'warning',
        }],
        'selector-max-compound-selectors': [4, {
            severity: 'warning',
        }],
        'selector-class-pattern': className + '(?:__' + part + ')?(?:--' + part + ')?$',
        'order/properties-order': [groups, {
            unspecified: 'ignore',
        }],
    },
    overrides: [
        {
            files: ['**/*.module.css', '**/*.module.scss'],
            rules: {
                'selector-class-pattern': '^[a-z][a-zA-Z0-9]*$',
                'selector-pseudo-class-no-unknown': [true, {
                    ignorePseudoClasses: ['global', 'local'],
                }],
                'property-no-unknown': [true, {
                    ignoreProperties: ['composes'],
                }],
            },
        },
    ],
};
