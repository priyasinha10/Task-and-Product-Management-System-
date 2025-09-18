from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import Task
from .serializers import TaskSerializer


class TaskListCreateAPIView(APIView):

    def get(self, request):
        try:
            user = request.user
            tasks = Task.objects.filter(assigned_user=user)

            # Filtering
            status_filter = request.query_params.get("status")
            product_filter = request.query_params.get("product")
            order_by_due_date = request.query_params.get("sort_due_date")

            if status_filter:
                tasks = tasks.filter(status=status_filter)
            if product_filter:
                tasks = tasks.filter(product_id=product_filter)
            if order_by_due_date in ["asc", "desc"]:
                tasks = tasks.order_by("due_date" if order_by_due_date == "asc" else "-due_date")

            serializer = TaskSerializer(tasks, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request):
        try:
            if not request.user or not request.user.is_authenticated:
                return Response({"error": "Authentication required"}, status=status.HTTP_401_UNAUTHORIZED)

            serializer = TaskSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save(assigned_user=request.user)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)




class TaskDetailAPIView(APIView):

    def get_object(self, pk, user):
        return get_object_or_404(Task, pk=pk, assigned_user=user)

    def get(self, request, pk):
        try:
            task = self.get_object(pk, request.user)
            serializer = TaskSerializer(task)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        try:
            task = self.get_object(pk, request.user)
            serializer = TaskSerializer(task, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, pk):
        try:
            task = self.get_object(pk, request.user)
            task.delete()
            return Response({"message": "Task deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
