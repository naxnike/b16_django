from django.urls import path
from . import views
from .views import add_movie, main_page,movie_detail,category_detail,add_category,add_genre

urlpatterns = [
    path('main/',main_page,name='main_page'),
    path('movie/<int:pk>/', movie_detail, name='movie_detail'),
    path('category/<str:slug>/', category_detail, name='category_detail'),
    path("add-movie/", add_movie, name="add_movie"),
    path("add-category/", add_category, name="add_category"),
    path("add-genre/", add_genre, name="add_genre"),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
]