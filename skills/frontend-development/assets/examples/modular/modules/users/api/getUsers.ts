import type { User } from '../types/user';

const isUser = (value: unknown): value is User => {
    return (
        typeof value === 'object' &&
        value !== null &&
        'id' in value &&
        typeof value.id === 'string' &&
        'name' in value &&
        typeof value.name === 'string'
    );
};

export const getUsers = async (signal: AbortSignal): Promise<User[]> => {
    const response = await fetch('/api/users', {
        signal,
    });

    if (!response.ok) {
        throw new Error('Не удалось получить список');
    }

    const data: unknown = await response.json();

    if (!Array.isArray(data) || !data.every(isUser)) {
        throw new Error('Некорректный список');
    }

    return data;
};
