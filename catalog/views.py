from django.shortcuts import render, redirect
from django.shortcuts import render, get_object_or_404
from datetime import datetime
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

from .models import Category,Genre,Movie


# Create your views here.
def main_page(request):
    categories = Category.objects.all()
    genres = Genre.objects.all()

    query = request.GET.get('q')
    movies = Movie.objects.all()

    if query:
        movies = Movie.objects.filter(name__icontains=query)

    context = {
        'categories':categories,
        'movies':movies,
        'genres':genres,
        'query':query
    }
    return render(request,'index.html', context)

#movie/views.py 
def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    return render(request, 'movie_detail.html', context={'movie': movie})


def category_detail(request,slug):
    category = get_object_or_404(Category,slug=slug)
    movies = Movie.objects.filter(category=category)
    query = request.GET.get('q')

    if query:
        movies = Movie.objects.filter(name__icontains=query)

    context = {
        'category':category,
        'movies':movies,
        'query':query
    }
    return render(request,'category_detail.html',context=context)


def add_movie(request):
    categories = Category.objects.all()
    genres = Genre.objects.all()

    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        country = request.POST.get("country")
        directed_by = request.POST.get("directed_by")
        age_rating = request.POST.get("age_rating")
        raiting = request.POST.get("raiting") or 5
        category_id = request.POST.get("category")
        genre_ids = request.POST.getlist("genres")
        image = request.FILES.get("image")
        trailir_video = request.FILES.get("trailir_video")

        movie = Movie.objects.create(
            name=name,
            description=description,
            country=country,
            directed_by=directed_by,
            age_rating=age_rating,
            raiting=raiting,
            category_id=category_id,
            image=image,
            trailir_video=trailir_video,
            created_date=datetime.now().date()
            )

        movie.genre.set(genre_ids)

        return redirect("main_page")

    return render(request, "add_movie.html", {
        "categories": categories,
        "genres": genres
    })

def add_category(request):
    if request.method == "POST":
        name = request.POST.get("name")
        Category.objects.create(
            name=name
        )
        return redirect("main_page")

    return render(request, "add_category.html")



def add_genre(request):
    if request.method == "POST":
        name = request.POST.get("name")
        Genre.objects.create(
            name=name
        )
        return redirect("main_page")

    return render(request, "add_genre.html")
    



def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            return render(request, "register.html", {
                "error": "Пароли не совпадают"
            })

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {
                "error": "Такой пользователь уже есть"
            })

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect("main_page")

    return render(request, "register.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("main_page")
        else:
            return render(request, "login.html", {
                "error": "Неверный логин или пароль"
            })

    return render(request, "login.html")