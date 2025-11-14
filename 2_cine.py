movies = []
quant = int(input("Cuantas peliculas hay?: "))

for movie in range(quant):
    long = float(input(f"Ingresa la duración de la pelicula {(movie) + 1}: "))
    # if long > 0 :
    movies.append(long)
    # else:
    #     print("Error: No es posible agregar ese valor\n")

for movie in movies:
    if 0 < movie < 100:
        print(f"La pelicula con duración {movie} está clasificada como: Corta")
    elif 100 < movie < 150:
        print(f"La pelicula con duración {movie} está clasificada como: Media")
    elif movie > 150:
        print(f"La pelicula con duración {movie} está clasificada como: Larga")
    else:
        break


    # if 0 < long < 100:
    #     print(f"La pelicula {movie} está clasificada como: Corta")
    # elif 100 < long < 150:
    #     print(f"La pelicula {movie} está clasificada como: Media")
    # elif long > 150:
    #     print(f"La pelicula {movie} está clasificada como: Larga")
    # else:
    #     print("La duración debe ser mayor a 0")