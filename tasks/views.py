# the views way - overhere you write more code to handle the requests and responses

# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from django.shortcuts import get_object_or_404
# from .models import Task
# from .serializers import TaskSerializer

# # Create your views here.

# @api_view(['GET', 'POST'])
# def task_list(request):
#     if request.method == 'GET':
#         tasks = Task.objects.all()
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data)
    
#     elif request.method == 'POST':
#         serializer = TaskSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=201)
#         return Response(serializer.errors, status=400)
    


# @api_view(['GET', 'PUT', 'DELETE'])
# def task_detail(request, pk): # pk shortform for primary key
#     task = get_object_or_404(Task, pk=pk)

#     if request.method == 'GET':
#         serializer = TaskSerializer(task)
#         return Response(serializer.data)
    
#     elif request.method == 'PUT':
#         serializer = TaskSerializer(task, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=400)
    
#     elif request.method == 'DELETE':
#         task.delete()
#         return Response(status=204)

# The Class-based views / ViewSets way - overhere you write less code to handle the requests and responses

from rest_framework import viewsets
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
