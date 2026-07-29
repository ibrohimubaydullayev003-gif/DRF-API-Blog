from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from .models import User
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from django.contrib.auth import authenticate

class SignUpSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True)
    confirm_password = serializers.CharField(write_only = True)
    id = serializers.CharField(read_only=True)

    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'username', 'email', 'phone_number', 'password', 'confirm_password']

    def validate(self, attrs):
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')
        if password and confirm_password and password != confirm_password:
            raise ValidationError({'msg': 'Parollar mos emas', 'status': status.HTTP_400_BAD_REQUEST})

        return attrs

    def validate_username(self, username):
        if User.objects.filter(username=username):
            raise ValidationError({'msg': "Bu Username band", 'status': status.HTTP_400_BAD_REQUEST})
        return username

    def validate_email(self, email):
        if User.objects.filter(email=email):
            raise ValidationError("BU Email band.")
        return email

    def create(self, validated_data):
        validated_data.pop("confirm_password")
        user = User.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        data = super().to_representation(instance)

        data["status"] = status.HTTP_201_CREATED
        data["msg"] = "SignUp successful"

        return data


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField(required=True, write_only=True)
    password = serializers.CharField(required=True, write_only=True)

    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')

        user = authenticate(username=username, password=password)

        if not user:
            raise ValidationError({'msg': "Username yoki parol noto'g'ri", 'status': status.HTTP_400_BAD_REQUEST})

        attrs['user'] = user

        return attrs
    def to_representation(self, instance):
        user = instance.get('user')


        refresh = RefreshToken.for_user(user)
        return {
            "message": "Login successful",
            "user": {
                "id": user.id,
                "username": user.username,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "email": user.email,
            },
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        }


class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ["id","first_name","last_name","username","email","phone_number",]


class ProfileUpdateSerializer(serializers.ModelSerializer):
    

    class Meta:
        model = User
        fields = ["first_name","last_name","username","email","phone_number",]

    def validate_username(self, username):

        if User.objects.filter(username=username):
            raise ValidationError({
                "msg": "Bu Username band",
                "status": status.HTTP_400_BAD_REQUEST
            })

        return username


    def validate_email(self, email):

        if User.objects.filter(email=email):
            raise ValidationError({
                "msg": "Bu Email band",
                "status": status.HTTP_400_BAD_REQUEST
            })

        return email


    def update(self, instance, validated_data):

        instance.first_name = validated_data.get("first_name", instance.first_name)
        instance.last_name = validated_data.get("last_name",instance.last_name)
        instance.username = validated_data.get("username",instance.username)
        instance.email = validated_data.get("email",instance.email)
        instance.phone_number = validated_data.get("phone_number",instance.phone_number)

        instance.save()

        return instance

class PasswordChangeSerializer(serializers.Serializer):
    
    old_password = serializers.CharField(required=True, write_only=True)
    new_password = serializers.CharField(required=True, write_only=True)
    confirm_password = serializers.CharField(required=True, write_only=True)

    def validate(self, attrs):
        old_password = attrs.get('old_password')
        new_password = attrs.get('new_password')
        confirm_password = attrs.get('confirm_password')

        request = self.context.get('request') 
        if request and not request.user.check_password(old_password):   
            raise ValidationError({
                'msg': "Eski parol noto'g'ri", 
                'status': status.HTTP_400_BAD_REQUEST
            })

        if new_password != confirm_password:
            raise ValidationError({
                'msg': "Yangi parollar bir-biriga mos emas", 
                'status': status.HTTP_400_BAD_REQUEST
            })
            
        if old_password == new_password:
            raise ValidationError({
                'msg': "Yangi parol eski paroldan farq qilishi kerak", 
                'status': status.HTTP_400_BAD_REQUEST
            })

        return attrs

    
    def save(self):
        request = self.context["request"]
        user = request.user
    
        user.set_password(self.validated_data["new_password"])
        user.save()
    
        return user


from rest_framework_simplejwt.exceptions import TokenError


class LogoutSerializer(serializers.Serializer):

    refresh=serializers.CharField()
    def save(self):

        try:
            token=RefreshToken(self.validated_data["refresh"])
            token.blacklist()
        except TokenError:
            raise ValidationError({
                "msg":"Token yaroqsiz"
            })





class FollowSerializer(serializers.Serializer):
    user_id = serializers.UUIDField()

    def validate(self, attrs):
        request = self.context["request"]
        user_id = attrs.get("user_id")

        try:
            user = User.objects.get(id=user_id)

        except User.DoesNotExist:

            raise ValidationError({
                "msg":"User topilmadi"
            })


        if user == request.user:

            raise ValidationError({
                "msg":
                "O'zingizni follow qila olmaysiz"
            })


        attrs["user"] = user

        return attrs

    def save(self):
        request = self.context["request"]
        user = self.validated_data["user"]
        request.user.following.add(user)


        return user



class UnFollowSerializer(serializers.Serializer):

    user_id = serializers.UUIDField()


    def validate(self, attrs):
        request = self.context["request"]
        user_id = attrs["user_id"]

        try:

            user = User.objects.get(id=user_id)

        except User.DoesNotExist:
            raise ValidationError({
                "msg":"User topilmadi"
            })

        attrs["user"] = user
        return attrs



    def save(self):
        request = self.context["request"]
        user = self.validated_data["user"]

        request.user.following.remove(user)

        return user