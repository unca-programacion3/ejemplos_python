peliculas = [
    {"titulo": "Green Book", "anio": 2018},
    {"titulo": "The Shape of Water", "anio": 2017},
    {"titulo": "Moonlight", "anio": 2016},
    {"titulo": "Spotlight", "anio": 2015},
    {"titulo": "Birdman", "anio": 2014},
    {"titulo": "12 Years a Slave", "anio": 2013}
]

peliculas.sort(key=lambda pelicula: pelicula["titulo"])

for pelicula in peliculas:
    print(f"{pelicula['titulo']} fue lanzada en {pelicula['anio']}")
