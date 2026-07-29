BLOG API SYSTEM
================


Project description:
-------------------

Blog API System Django REST Framework yordamida yaratilgan REST API loyihadir.

Tizimda foydalanuvchilar ro'yxatdan o'tishi,
login qilishi, JWT token orqali autentifikatsiya bo'lishi,
blog post yaratishi, comment yozishi va like bosishi mumkin.


Technologies:
-------------

Python
Django
Django REST Framework
JWT Authentication
SQLite (PostgreSQL ga o'tkazilishi mumkin)


Features:
---------


Authentication:

- User registration
- User login
- JWT access token
- JWT refresh token
- Logout blacklist
- Profile view
- Profile update
- Password change


Blog:

Category:
- Create
- Read
- Update
- Delete


Post:

- Create post
- List posts
- Detail post
- Update post
- Delete post

Additional:

- Search
- Category filter
- Ordering
- Pagination
- Like counter
- Comment counter


Comment:

- Create comment
- List comments
- Update comment
- Delete comment


Like:

- Like post
- Remove like


Permissions:
------------

Authenticated users can:

- Create posts
- Create comments
- Like posts


Only owners can:

- Update their posts
- Delete their posts
- Update their comments
- Delete their comments


API Authentication:
-------------------

All protected endpoints require:

Authorization:

Bearer ACCESS_TOKEN


Project structure:
------------------


config/
    settings.py
    urls.py


accounts/

    models.py
    serializers.py
    views.py


blog/

    models.py
    serializers.py
    views.py



Installation:
-------------


Clone project:

git clone repository_url


Create virtual environment:

python -m venv .venv


Activate:

.venv\Scripts\activate


Install requirements:

pip install -r requirements.txt


Run migrations:

python manage.py migrate


Run server:

python manage.py runserver



Future improvements:
--------------------

- PostgreSQL database
- Swagger documentation
- Automated tests
- Docker support
- Deployment





Postman: https://documenter.getpostman.com/view/56010445/2sBY4SMeb1