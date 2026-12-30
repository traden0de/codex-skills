import { UsersTable } from '../../../widgets/users-table';

import { useUsers } from '../model/useUsers';

export const UsersPage = () => {
    const { state, retry } = useUsers();

    if (state.status === 'loading') {
        return <p role="status">Загрузка пользователей…</p>;
    }

    if (state.status === 'error') {
        return (
            <section>
                <p role="alert">Не удалось загрузить пользователей</p>

                <button
                    type="button"
                    onClick={retry}
                >
                    Повторить
                </button>
            </section>
        );
    }

    return <UsersTable users={state.users} />;
};
