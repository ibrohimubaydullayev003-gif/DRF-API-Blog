from django.urls import path
from .views import *


urlpatterns = [

    path("posts/",PostListCreateAPIView.as_view()),
    path("posts/<uuid:pk>/", PostDetailAPIView.as_view()),
    path("comments/",CommentListCreateAPIView.as_view()),
    path("comments/<uuid:pk>/",CommentDetailAPIView.as_view()),
    path("like/",LikeCreateAPIView.as_view()),
    path("like/<uuid:pk>/",LikeDeleteAPIView.as_view()),

]