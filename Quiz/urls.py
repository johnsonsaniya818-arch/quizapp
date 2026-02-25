"""
URL configuration for Quiz project.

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
from quiz_app.views import SignUpView,LanguageCreateListView,LanguageDelete,LanguageReterive
from quiz_app.views import QuizzCreateList,QuizzDeleteView,QuestionCreate,ChoiceCreate
from rest_framework.authtoken.views import ObtainAuthToken

urlpatterns = [
    path('admin/', admin.site.urls),
    path("register/",SignUpView.as_view()),
    path("token/",ObtainAuthToken.as_view()),
    path("language/",LanguageCreateListView.as_view()),
    path("lan/",LanguageCreateListView.as_view()),
    path("lan/<int:pk>/",LanguageReterive.as_view()),
    path("deletelan/<int:pk>/",LanguageDelete.as_view()),
    path("quiz/<int:pk>/add-lan/",QuizzCreateList.as_view()),
    path("quiz/",QuizzCreateList.as_view()),
    path("removeq/<int:pk>/",QuizzDeleteView.as_view()),
    path("question/<int:pk>/add-quiz/",QuestionCreate.as_view()),
    path("question/",QuestionCreate.as_view()),
    path("question/<int:pk>/add-choice/",ChoiceCreate.as_view()),
]
