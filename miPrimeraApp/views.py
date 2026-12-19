from django.shortcuts import render

# Create your views here.
def index(request):
    datos_personales = {
        "nombre": "Fernando Rojas",
        "profesion": "Analista Programador",
        "edad": 29,
        "ciudad": "Talca",
        "foto": "img/images.jpeg",
    }

    return render(request, "index.html", datos_personales)


def videojuegos(request):
    lista_videojuegos = [
        {
            "titulo": "Hollow Knight",
            "desarrollador": "Team Cherry",
            "genero": "Metroidvania",
            "anio": 2017,
            "portada": "img/1.jpeg",
            "enlace": "https://store.steampowered.com/app/367520/Hollow_Knight/",
        },
        {
            "titulo": "Stardew Valley",
            "desarrollador": "ConcernedApe",
            "genero": "Simulacion y RPG",
            "anio": 2016,
            "portada": "img/2.jpeg",
            "enlace": "https://store.steampowered.com/app/413150/Stardew_Valley/",
        },
        {
            "titulo": "Celeste",
            "desarrollador": "Maddy Makes Games",
            "genero": "Plataformas",
            "anio": 2018,
            "portada": "img/3.jpeg",
            "enlace": "https://store.steampowered.com/app/504230/Celeste/",
        },
    ]

    return render(request, "videojuegos.html", {"lista": lista_videojuegos})
