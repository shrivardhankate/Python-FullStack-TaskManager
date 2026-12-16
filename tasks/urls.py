from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from django.urls import include
from rest_framework.routers import DefaultRouter
from .api_views import TaskViewSet

router = DefaultRouter()

router.register(
    'tasks',
    TaskViewSet,
    basename='task'
)

urlpatterns = [
    path('', views.home, name='home'),

    path('register/', views.register, name='register'),

    path('login/', auth_views.LoginView.as_view(
        template_name='tasks/login.html'
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(),
         name='logout'),

    path('complete/<int:task_id>/',
         views.complete_task, name='complete_task'),

    path('edit/<int:task_id>/',
         views.edit_task, name='edit_task'),

    path('delete/<int:task_id>/',
         views.delete_task, name='delete_task'),
    path('api/', include(router.urls)),
    
    path('api-auth/', include('rest_framework.urls')),
]