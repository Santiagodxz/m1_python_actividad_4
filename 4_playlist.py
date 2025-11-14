songs = []
rep_list = []

quant = int(input("Cuántas canciones desea ingresar?: "))

for song in range(quant):
    genre = input(f"Ingrese el genero de la canción {song}")
    songs.append(genre)

for genre in songs:
    if songs.count(genre) > 1:
        rep_list.append(genre)

print(f"Los generos repetidos son: {set(rep_list)}")

repeat = set(songs)
print(f"Los generos agregados son: {repeat}")