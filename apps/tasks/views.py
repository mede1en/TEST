from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet

from .models import Task
from .serializers import (
    TaskListSerializer,
    TaskDetailSerializer,
    TaskCreateUpdateSerializer
)


class TaskViewSet(ModelViewSet):

    queryset = Task.objects.all().order_by("-created_at")

    def get_serializer_class(self):

        if self.action == "list":
            return TaskListSerializer

        if self.action == "retrieve":
            return TaskDetailSerializer

        return TaskCreateUpdateSerializer
