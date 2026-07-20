"""
URL configuration for student_ai project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path, include
from students.views import (
    home,
    add_student,
    view_students,
    update_student,
    delete_student,
    ai_report
)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',home),
    path('add/', add_student),
    path('view/', view_students),
    path("update/<int:id>/", update_student),
    path("delete/<int:id>/", delete_student),
    path("ai/<int:id>/", ai_report, name="ai_report"),
    path("", include("accounts.urls")),
    
]
