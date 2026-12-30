from flask import Flask, Response, jsonify

from tasks_core import InvalidTaskId, find_task


def get_task(task_id: str) -> tuple[Response, int]:
    try:
        task = find_task(task_id)
    except InvalidTaskId:
        return jsonify(code="invalid_id"), 400

    if task is None:
        return jsonify(code="task_not_found"), 404

    return jsonify(
        id=task.id,
        title=task.title,
    ), 200


def create_app() -> Flask:
    app = Flask(__name__)
    app.add_url_rule(
        "/tasks/<string:task_id>",
        view_func=get_task,
        methods=["GET"],
    )

    return app
