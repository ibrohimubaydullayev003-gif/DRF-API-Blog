from django.db import models
import uuid

from accounts.models import User


from django.db import models
import uuid
from django.conf import settings


class Category(models.Model):

    id = models.AutoField(
        primary_key=True
    )

    name = models.CharField(
        max_length=100,
        unique=True
    )


    def __str__(self):
        return self.name




class Post(models.Model):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )


    title = models.CharField(
        max_length=255
    )


    content = models.TextField()


    image = models.ImageField(
        upload_to="posts/",
        blank=True,
        null=True
    )


    category = models.ForeignKey(

        Category,

        on_delete=models.CASCADE,

        related_name="posts"

    )


    author = models.ForeignKey(

        User,

        on_delete=models.CASCADE,

        related_name="posts"

    )


    created_at = models.DateTimeField(

        auto_now_add=True

    )


    updated_at = models.DateTimeField(

        auto_now=True

    )


    def __str__(self):

        return self.title




class Comment(models.Model):

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False

    )


    text = models.TextField()


    created_at = models.DateTimeField(

        auto_now_add=True

    )


    user = models.ForeignKey(

        User,

        on_delete=models.CASCADE,

        related_name="comments"

    )


    post = models.ForeignKey(

        Post,

        on_delete=models.CASCADE,

        related_name="comments"

    )


    def __str__(self):

        return self.user.username





class Like(models.Model):

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False

    )


    user = models.ForeignKey(

        User,

        on_delete=models.CASCADE,

        related_name="likes"

    )


    post = models.ForeignKey(

        Post,

        on_delete=models.CASCADE,

        related_name="likes"

    )


    created_at = models.DateTimeField(

        auto_now_add=True

    )


    class Meta:

        unique_together = (

            "user",

            "post"

        )


    def __str__(self):

        return f"{self.user.username} - {self.post.title}"