from django.shortcuts import render

# Create your views here.

from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,DestroyAPIView
from rest_framework import authentication,permissions
from rest_framework import serializers

from quiz_app.serializers import LanguageSerializer,UserSerializer,QuizzSerializer,questionSerializer,choiceSerializer
from quiz_app.models import Language,Quizz,Question
from Quiz.permissions import IsOwner


class SignUpView(CreateAPIView):

    serializer_class=UserSerializer

class LanguageCreateListView(CreateAPIView,ListAPIView):

    serializer_class=LanguageSerializer

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[IsOwner]

    queryset=Language.objects.all()

class LanguageReterive(RetrieveAPIView):

    serializer_class=LanguageSerializer

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[IsOwner]

    queryset=Language.objects.all()

class LanguageDelete(DestroyAPIView):

    serializer_class=LanguageSerializer

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[IsOwner]

    queryset=Language.objects.all()

class QuizzCreateList(CreateAPIView,ListAPIView):

    serializer_class=QuizzSerializer

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[IsOwner]

    queryset=Quizz.objects.all()

    def perform_create(self, serializer):
        
        id=self.kwargs.get("pk")

        lan_object=Language.objects.get(id=id)

        if lan_object!=self.request.user:

            raise serializers.ValidationError("you have no permission")

        serializer.save(owner=self.request.user,language_object=lan_object)

class QuizzDeleteView(DestroyAPIView):

    serializer_class=QuizzSerializer

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[IsOwner]

    queryset=Quizz.objects.all()

class QuestionCreate(CreateAPIView,ListAPIView):

    serializer_class=questionSerializer

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[IsOwner]

    def perform_create(self, serializer):
        
        id=self.kwargs.get("pk")

        quiz_instance=Quizz.objects.get(id=id)

        if quiz_instance!=self.request.user:

            raise serializers.ValidationError("you have no permission")

        serializer.save(quiz_object=quiz_instance,owner=self.request.user)

    queryset=Question.objects.all()

class ChoiceCreate(CreateAPIView):

    serializer_class=choiceSerializer

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[IsOwner]

    queryset=Question.objects.all()

    def perform_create(self, serializer):
    
        id=self.kwargs.get("pk")

        query_instance=Question.objects.get(id=id)

        serializer.save(query_object=query_instance)





