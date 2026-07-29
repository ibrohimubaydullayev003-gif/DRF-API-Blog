from django.urls import path
from .views import *

urlpatterns = [

    path("signup/",SignUpAPIView.as_view()),
    path("login/",LoginAPIView.as_view()),
    path("profil/",ProfileAPIView.as_view()),
    path("profilupdate/",ProfileUpdateView.as_view()),
    path('password-change/', PasswordChangeAPIView.as_view()),
    path('token-refresh/', TokenRefreshView.as_view()),
    path('logout/', LogoutAPIView.as_view()),
    path("follow/",FollowAPIView.as_view()),
    path("unfollow/",UnFollowAPIView.as_view()),


]