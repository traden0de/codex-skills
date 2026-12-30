import { useEffect, useState } from 'react';

import { getUsers } from '../../../entities/user';

import type { User } from '../../../entities/user';

type RequestState =
    | { status: 'loading' }
    | { status: 'error' }
    | {
          status: 'ready';
          users: User[];
      };

export const useUsers = () => {
    const [attempt, setAttempt] = useState(0);
    const [state, setState] = useState<RequestState>({
        status: 'loading',
    });

    useEffect(() => {
        const controller = new AbortController();
        const signal = controller.signal;

        const load = async () => {
            try {
                const users = await getUsers(signal);

                if (!signal.aborted) {
                    setState({
                        status: 'ready',
                        users,
                    });
                }
            } catch {
                if (!signal.aborted) {
                    setState({
                        status: 'error',
                    });
                }
            }
        };

        void load();

        return () => {
            controller.abort();
        };
    }, [attempt]);

    const retry = () => {
        setState({
            status: 'loading',
        });
        setAttempt((current) => current + 1);
    };

    return {
        state,
        retry,
    };
};
