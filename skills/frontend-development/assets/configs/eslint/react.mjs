import hooks from 'eslint-plugin-react-hooks';

import typescript from './typescript.mjs';

export default [
    ...typescript,
    {
        files: ['**/*.{js,jsx,ts,tsx}'],
        plugins: {
            'react-hooks': hooks,
        },
        rules: {
            'react-hooks/rules-of-hooks': 'error',
            'react-hooks/exhaustive-deps': 'warn',
        },
    },
];
