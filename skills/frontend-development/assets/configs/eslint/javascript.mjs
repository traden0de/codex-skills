import js from '@eslint/js';
import globals from 'globals';

export const sourceRules = {
    curly: ['error', 'all'],
    eqeqeq: ['error', 'always'],
    'max-depth': ['warn', 4],
    'no-console': ['warn', {
        allow: ['warn', 'error'],
    }],
    'no-debugger': 'error',
    'no-duplicate-imports': ['error', {
        allowSeparateTypeImports: true,
    }],
    'no-nested-ternary': 'error',
    'no-var': 'error',
    'prefer-const': 'error',
};

export default [
    {
        ignores: ['**/dist/**', '**/build/**', '**/coverage/**', '**/.next/**'],
    },
    {
        files: ['**/*.{js,jsx,mjs}'],
        languageOptions: {
            globals: globals.browser,
            parserOptions: {
                ecmaFeatures: {
                    jsx: true,
                },
            },
        },
        rules: {
            ...js.configs.recommended.rules,
            ...sourceRules,
        },
    },
];
