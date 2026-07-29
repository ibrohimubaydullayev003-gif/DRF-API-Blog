from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .permissions import IsOwnerOrReadOnly,IsCommentOwnerOrReadOnly
from .models import Category,Post,Comment,Like
from .serializers import CategorySerializer,PostSerializer,CommentSerializer,LikeSerializer
from rest_framework.pagination import PageNumberPagination
from django.db.models import Count, Q
from django.contrib.auth import get_user_model

class CustomPagination(PageNumberPagination):

    page_size = 5

    page_size_query_param = "page_size"

    max_page_size = 50


class PostListCreateAPIView(APIView):

    def get(self, request):

        posts = Post.objects.select_related("author","category").annotate(likes_count=Count("likes"),comments_count=Count("comments"))
        search = request.GET.get("search")

        if search:

            posts = posts.filter(Q(title__icontains=search) | Q(content__icontains=search))


    

        category = request.GET.get("category")

        if category:
            posts = posts.filter(category__id=category)


   

        created_at = request.GET.get("created_at")

        if created_at:

            posts = posts.filter(created_at__date=created_at)


        

        ordering = request.GET.get("ordering")
        if ordering in ["title","-title","created_at","-created_at"]:
            posts = posts.order_by(ordering)


        paginator = CustomPagination()

        page = paginator.paginate_queryset(posts,request)
        serializer = PostSerializer(page,many=True)
        return paginator.get_paginated_response(
            serializer.data
        )



    def post(self, request):

        if not request.user.is_authenticated:

            return Response(
                {
                    "msg":"Login qilish kerak"
                },
                status=status.HTTP_401_UNAUTHORIZED
            )


        serializer = PostSerializer(data=request.data,context={"request":request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(
            {
                "msg":"Post yaratildi",
                "status":status.HTTP_201_CREATED,
                "data":serializer.data
            },
            status=status.HTTP_201_CREATED

        )


class PostDetailAPIView(APIView):


    def get_object(self, pk):

        return get_object_or_404(Post,id=pk)


    def get(self, request, pk):

        post = self.get_object(pk)
        serializer = PostSerializer(post)


        return Response({
            "status":status.HTTP_200_OK,
            "data":serializer.data
        })



    def put(self, request, pk):
        post = self.get_object(pk)
        if post.author != request.user:
            return Response({
                    "msg":
                    "Faqat owner update qila oladi"
                },
                status=status.HTTP_403_FORBIDDEN
            )


        serializer = PostSerializer(post,data=request.data,partial=True,context={"request":request})


        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response({
            "msg":"Post yangilandi",
            "status":status.HTTP_200_OK,
            "data":serializer.data

        })



    def delete(self, request, pk):
        post = self.get_object(pk)
        if post.author != request.user:

            return Response({
                    "msg":
                    "Faqat owner delete qila oladi"
                },

                status=status.HTTP_403_FORBIDDEN

            )


        post.delete()


        return Response({
                "msg":
                "Post o'chirildi"
            },

            status=status.HTTP_204_NO_CONTENT

        )



class CommentListCreateAPIView(APIView):

    def get(self, request):

        comments = Comment.objects.select_related(
            "user",
            "post"
        ).all()


        serializer = CommentSerializer(
            comments,
            many=True
        )


        return Response({
            "status": status.HTTP_200_OK,
            "data": serializer.data
        })


    def post(self, request):

        if not request.user.is_authenticated:

            return Response({

                "msg": "Login qilish kerak"

            }, status=status.HTTP_401_UNAUTHORIZED)


        serializer = CommentSerializer(
            data=request.data,
            context={
                "request": request
            }
        )


        serializer.is_valid(
            raise_exception=True
        )


        serializer.save()


        return Response({

            "msg": "Comment yaratildi",

            "status": status.HTTP_201_CREATED,

            "data": serializer.data

        }, status=status.HTTP_201_CREATED)


class CommentDetailAPIView(APIView):


    def get_object(self, pk):

        return get_object_or_404(
            Comment,
            id=pk
        )


    def get(self, request, pk):

        comment = self.get_object(pk)


        serializer = CommentSerializer(
            comment
        )


        return Response({

            "status": status.HTTP_200_OK,

            "data": serializer.data

        })


    def put(self, request, pk):

        comment = self.get_object(pk)


        if comment.user != request.user:

            return Response({

                "msg": "Faqat comment egasi update qila oladi",

                "status": status.HTTP_403_FORBIDDEN

            }, status=status.HTTP_403_FORBIDDEN)



        serializer = CommentSerializer(

            comment,

            data=request.data,

            partial=True,

            context={
                "request":request
            }

        )


        serializer.is_valid(
            raise_exception=True
        )


        serializer.save()


        return Response({

            "msg": "Comment yangilandi",

            "status": status.HTTP_200_OK,

            "data": serializer.data

        })



    def delete(self, request, pk):

        comment = self.get_object(pk)


        if comment.user != request.user:

            return Response({

                "msg": "Faqat comment egasi delete qila oladi",

                "status": status.HTTP_403_FORBIDDEN

            }, status=status.HTTP_403_FORBIDDEN)



        comment.delete()


        return Response({

            "msg": "Comment o'chirildi",

            "status": status.HTTP_204_NO_CONTENT

        }, status=status.HTTP_204_NO_CONTENT)



class LikeCreateAPIView(APIView):

    def post(self, request):

        if not request.user.is_authenticated:

            return Response({

                "msg": "Login qilish kerak"

            }, status=status.HTTP_401_UNAUTHORIZED)


        serializer = LikeSerializer(

            data=request.data,

            context={
                "request": request
            }

        )


        serializer.is_valid(
            raise_exception=True
        )


        serializer.save()


        return Response({

            "msg": "Like bosildi",

            "status": status.HTTP_201_CREATED,

            "data": serializer.data

        }, status=status.HTTP_201_CREATED)


class LikeDeleteAPIView(APIView):


    def delete(self, request, pk):

        if not request.user.is_authenticated:

            return Response({

                "msg": "Login qilish kerak"

            }, status=status.HTTP_401_UNAUTHORIZED)



        like = get_object_or_404(

            Like,

            id=pk

        )


        if like.user != request.user:

            return Response({

                "msg": "Faqat o'zingizning like'ingizni o'chira olasiz",

                "status": status.HTTP_403_FORBIDDEN

            }, status=status.HTTP_403_FORBIDDEN)



        like.delete()


        return Response({

            "msg": "Like olib tashlandi",

            "status": status.HTTP_204_NO_CONTENT

        }, status=status.HTTP_204_NO_CONTENT)


