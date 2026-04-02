from rest_framework import serializers
from .models import Blog, Comment


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Comment
        fields='__all__'


class BlogSerializer(serializers.ModelSerializer):
    comments=CommentSerializer(many=True,read_only=True) #this line add the all the comment on blogs and the comments is come form the models where It is definds as related name
    class Meta:
        model= Blog
        fields='__all__'


    