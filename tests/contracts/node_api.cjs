require('reflect-metadata');

const assert = require('node:assert/strict');
const { test } = require('node:test');

const { Test } = require('@nestjs/testing');
const request = require('supertest');

const { createApp } = require('./build/backend-express/assets/createApp.js');
const { TasksModule } = require('./build/backend-nestjs/assets/tasks.module.js');

const cases = [
    ['1', 200, { id: 1, title: 'Demo' }],
    ['2', 404, { code: 'task_not_found' }],
    ['0', 400, { code: 'invalid_id' }],
    ['01', 400, { code: 'invalid_id' }],
    ['1x', 400, { code: 'invalid_id' }],
    ['1000000000', 400, { code: 'invalid_id' }],
];

const checkContract = async (server) => {
    for (const [raw, status, expected] of cases) {
        const response = await request(server)
            .get('/tasks/' + raw)
            .expect('Content-Type', /json/)
            .expect(status);

        assert.deepEqual(response.body, expected);
    }
};

test('Express 5 — контракт, ограничение полей и вызов источника', async () => {
    const calls = [];
    const app = createApp(async (id) => {
        calls.push(id);

        if (id === 1) {
            return {
                id,
                title: 'Demo',
                internalNote: 'private field',
            };
        }

        return undefined;
    });

    await checkContract(app);
    assert.deepEqual(calls, [1, 2]);
});

test('Express 5 — отказ зависимости', async () => {
    const app = createApp(async () => {
        throw new Error('test dependency error');
    });

    await request(app)
        .get('/tasks/1')
        .expect(500, {
            code: 'internal_error',
        });
});

test('NestJS — регистрация провайдера и контракт', async () => {
    const moduleRef = await Test.createTestingModule({
        imports: [TasksModule],
    }).compile();

    const app = moduleRef.createNestApplication();

    try {
        await app.init();
        await checkContract(app.getHttpServer());
    } finally {
        await app.close();
    }
});
