from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from rest_framework import status

from .models import Category, Post, Comment, Like

class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = ["id", "name"]


    def validate_name(self, value):

        queryset = Category.objects.filter(name__iexact=value)

        if self.instance:
            queryset = queryset.exclude(id=self.instance.id)

        if queryset.exists():
            raise ValidationError({
                "msg": "Bu category allaqachon mavjud",
                "status": status.HTTP_400_BAD_REQUEST
            })

        return value


    def create(self, validated_data):

        return Category.objects.create(**validated_data)


    def update(self, instance, validated_data):

        instance.name = validated_data.get("name",instance.name)

        instance.save()

        return instance

class PostSerializer(serializers.ModelSerializer):

    author = serializers.CharField(
        source="author.username",
        read_only=True
    )

    category = serializers.StringRelatedField(read_only=True)

    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source="category",
        write_only=True
    )

    like_count = serializers.SerializerMethodField()

    comment_count = serializers.SerializerMethodField()


    class Meta:

        model = Post

        fields = ["id","title","content","image","author","category","category_id","like_count","comment_count","created_at","updated_at"]


    def get_like_count(self, obj):

        return obj.likes.count()


    def get_comment_count(self, obj):

        return obj.comments.count()


    def validate_title(self, value):

        if len(value) < 3:

            raise ValidationError({
                "msg":"Title kamida 3 ta belgidan iborat bo'lishi kerak",
                "status":400
            })

        return value


    def create(self, validated_data):

        request=self.context["request"]

        validated_data["author"]=request.user

        return Post.objects.create(**validated_data)


    def update(self,instance,validated_data):

        instance.title=validated_data.get("title",instance.title)
        instance.content=validated_data.get("content",instance.content)
        instance.image=validated_data.get("image",instance.image)
        instance.category=validated_data.get("category",instance.category)
        instance.save()

        return instance


class CommentSerializer(serializers.ModelSerializer):

    user = serializers.CharField(
        source="user.username",
        read_only=True
    )

    class Meta:

        model = Comment

        fields = ["id","text","user","post","created_at"]

        read_only_fields = [ "created_at"]


    def validate_text(self,value):

        if len(value.strip())<2:

            raise ValidationError({
                "msg":"Comment juda qisqa",
                "status":400
            })

        return value


    def create(self,validated_data):

        request=self.context["request"]
        validated_data["user"]=request.user
        return Comment.objects.create(**validated_data)


    def update(self,instance,validated_data):

        instance.text=validated_data.get("text",instance.text)
        instance.save()

        return instance

class LikeSerializer(serializers.ModelSerializer):

    class Meta:

        model=Like

        fields=["id","post"]


    def validate(self,attrs):

        request=self.context["request"]
        user=request.user
        post=attrs["post"]


        if post.author==user:

            raise ValidationError({
                "msg":"O'zingizning postingizga like bosa olmaysiz",
                "status":400
            })


        if Like.objects.filter(user=user,post=post):

            raise ValidationError({
                "msg":"Siz oldin like bosgansiz",
                "status":400
            })


        return attrs


    def create(self,validated_data):
        request=self.context["request"]
        validated_data["user"]=request.user
        return Like.objects.create(**validated_data)