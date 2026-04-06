from django.urls import path
from . import views

urlpatterns = [
    path('api/v1/users', views.create_user_v1),
    path('api/v2/users', views.create_user_v2),

    path('api/v1/users/<str:id>', views.get_user_v1),
    path('api/v2/users/<str:id>', views.get_user_v2),
]