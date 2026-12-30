import type { User } from '../../types/user';

type UsersTableProps = {
    users: readonly User[];
};

export const UsersTable = ({ users }: UsersTableProps) => {
    if (users.length === 0) {
        return <p>Пользователей пока нет</p>;
    }

    return (
        <table>
            <caption>Список пользователей</caption>

            <thead>
                <tr>
                    <th scope="col">Имя</th>
                </tr>
            </thead>

            <tbody>
                {users.map((user) => (
                    <tr key={user.id}>
                        <td>{user.name}</td>
                    </tr>
                ))}
            </tbody>
        </table>
    );
};
