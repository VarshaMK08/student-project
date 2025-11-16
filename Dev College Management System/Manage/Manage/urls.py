"""
URL configuration for Manage project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("students/",views.view_student),
    path('students/add',views.add_student),
    path('professors/',views.view_professor),
    path('professors/add',views.add_professor),
    path('facilities/',views.view_facility),
    path('facilities/add/',views.add_facility),
    path('Events/',views.fetch_events),
    path('Hosts/',views.fetch_hosts),
    path('EventHost/',views.fetch_eventHost),
    path('Registration/',views.fetch_registration),
    path('add/event/',views.add_event),
    path('update/event/',views.update_event),
    path('delete/events',views.delete_event),
    path('add/host/',views.add_host),
    path('update/add/host/',views.update_add_host),
    path('update/host/',views.update_host),
    path('chatbox/', views.chatbox, name='chatbox'),



]
