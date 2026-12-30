import express from 'express';

import type { ErrorRequestHandler, RequestHandler } from 'express';

type Task = {
    id: number;
    title: string;
};

type FindTask = (id: number) => Promise<Task | undefined>;

const handleError: ErrorRequestHandler = (error, _request, response, next) => {
    if (response.headersSent) {
        next(error);
        return;
    }

    response.status(500).json({
        code: 'internal_error',
    });
};

export const createApp = (findTask: FindTask) => {
    const app = express();

    const getTask: RequestHandler<{ id: string }> = async (request, response) => {
        const raw = request.params.id;

        if (!/^[1-9][0-9]{0,8}$/.test(raw)) {
            response.status(400).json({
                code: 'invalid_id',
            });
            return;
        }

        const task = await findTask(Number(raw));

        if (!task) {
            response.status(404).json({
                code: 'task_not_found',
            });
            return;
        }

        response.json({
            id: task.id,
            title: task.title,
        });
    };

    app.get('/tasks/:id', getTask);
    app.use(handleError);

    return app;
};
