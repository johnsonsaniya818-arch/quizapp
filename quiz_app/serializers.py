from rest_framework import serializers

from quiz_app.models import User,Language,Quizz,Question,Choices

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model=User

        fields=["id","username","password","phone"]

        read_only_fields=["id"]

    def create(self, data):
        return User.objects.create_user(**data)

class LanguageSerializer(serializers.ModelSerializer):

    class Meta:

        model=Language

        fields="__all__"

        read_only_fields=["id"]

class QuizzSerializer(serializers.ModelSerializer):

    class Meta:

        model=Quizz

        fields="__all__"

        read_only_fields=["id","created_at","language_object","owner"]

class questionSerializer(serializers.ModelSerializer):

    owner=serializers.StringRelatedField(read_only=True)

    choices=serializers.SerializerMethodField(read_only=True)

    class Meta:

        model=Question

        fields="__all__"

        read_only_fields=["id","quiz_object","owner"]

    def get_choices(self,object):

        choice_objects=Choices.objects.filter(query_object=object)

        serializer_instance=choiceSerializer(choice_objects,many=True)#to get the choices of that question

        return serializer_instance.data
    

class choiceSerializer(serializers.ModelSerializer):

    class Meta:

        model=Choices

        fields="__all__"

        read_only_fields=["id","query_object"]