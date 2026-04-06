from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response

# SCENARIO 1

# VERSION 1
@api_view(['POST'])
def create_user_v1(request):
    return Response({
        "id": "101",
        "username": request.data.get('username'),
        "emailAddress": request.data.get('emailAddress')
    })

# VERSION 2
@api_view(['POST'])
def create_user_v2(request):
    return Response({
        "id": "101",
        "username": request.data.get('username'),
        "email": request.data.get('email')
    })


# SCENARIO 2

# VERSION 1
@api_view(['GET'])
def get_user_v1(request, id):
    return Response({
        "id": id,
        "username": "john"
    })

# VERSION 2
@api_view(['GET'])
def get_user_v2(request, id):
    return Response({
        "id": id,
        "username": "john",
        "profilePicture": "https://example.com/images/john.jpg"
    })