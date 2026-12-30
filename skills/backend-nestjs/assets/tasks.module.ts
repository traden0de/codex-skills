import {
    BadRequestException,
    Controller,
    Get,
    Injectable,
    Module,
    NotFoundException,
    Param,
} from '@nestjs/common';

type TaskView = {
    id: number;
    title: string;
};

@Injectable()
class TasksService {
    findById(id: number): TaskView | undefined {
        if (id !== 1) {
            return undefined;
        }

        return {
            id,
            title: 'Demo',
        };
    }
}

@Controller('tasks')
class TasksController {
    constructor(private readonly tasks: TasksService) {}

    @Get(':id')
    getTask(@Param('id') raw: string): TaskView {
        if (!/^[1-9][0-9]{0,8}$/.test(raw)) {
            throw new BadRequestException({
                code: 'invalid_id',
            });
        }

        const task = this.tasks.findById(Number(raw));

        if (!task) {
            throw new NotFoundException({
                code: 'task_not_found',
            });
        }

        return task;
    }
}

@Module({
    controllers: [TasksController],
    providers: [TasksService],
})
export class TasksModule {}
