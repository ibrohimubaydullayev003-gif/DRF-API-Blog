from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import SignUpSerializer, LoginSerializer, ProfileSerializer, ProfileUpdateSerializer, PasswordChangeSerializer, LogoutSerializer
from .permissions import AllowAnyCustom
from .serializers import FollowSerializer, UnFollowSerializer

class SignUpAPIView(APIView):
    permission_classes = [AllowAnyCustom]
    def post(self, request):
        serializer = SignUpSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=status.HTTP_201_CREATED)

class LoginAPIView(APIView):
    permission_classes = [AllowAnyCustom]
    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        return Response(serializer.data, status=status.HTTP_200_OK)


class ProfileAPIView(APIView):

    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        serializer = ProfileSerializer(request.user)

        return Response({
            'msg': 'Profile',
            'status': status.HTTP_200_OK,
            'data': serializer.data
        })



class ProfileUpdateView(APIView):
    permission_classes = [IsAuthenticated]
    def put(self, request):
        serializer = ProfileUpdateSerializer(request.user,data=request.data,partial=True,context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()


        return Response({
                "msg": "Profile updated successfully",
                "status": status.HTTP_200_OK,
                "data": serializer.data
            })

class PasswordChangeAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request):
        serializer = PasswordChangeSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "msg": "Parol muvaffaqiyatli o'zgartirildi",
            "status": status.HTTP_200_OK
        })


class TokenRefreshView(APIView):

    permission_classes=[AllowAnyCustom]

    def post(self,request):

        refresh=request.data.get("refresh")

        token=RefreshToken(refresh)

        return Response({

            "refresh":str(token),
            "access":str(token.access_token)

        })

class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = LogoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "msg": "Tizimdan muvaffaqiyatli chiqildi (Logout successful)",
            "status": status.HTTP_200_OK
        })





class FollowAPIView(APIView):

    permission_classes = [ IsAuthenticated]


    def post(self,request):

        serializer = FollowSerializer(data=request.data,context={ "request":request})


        serializer.is_valid(raise_exception=True)

        serializer.save()

        return Response({
            "msg":"User follow qilindi",
            "status":status.HTTP_200_OK
        })



class UnFollowAPIView(APIView):

    permission_classes = [IsAuthenticated]
    def post(self,request):

        serializer = UnFollowSerializer(data=request.data,context={"request":request})

        serializer.is_valid(raise_exception=True)

        serializer.save()

        return Response({
            "msg":"User unfollow qilindi",
            "status":status.HTTP_200_OK

        })