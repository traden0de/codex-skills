from django.urls import path
from rest_framework import serializers, status
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from tasks_core import InvalidTaskId, find_task


class TaskSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(read_only=True)


class TaskView(APIView):
    permission_classes = [AllowAny]

    def get(self, request: Request, task_id: str) -> Response:
        try:
            task = find_task(task_id)
        except InvalidTaskId:
            return Response(
                {"code": "invalid_id"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if task is None:
            return Response(
                {"code": "task_not_found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(TaskSerializer(task).data)


urlpatterns = [
    path("tasks/<str:task_id>", TaskView.as_view()),
]
