#ICI ON VEUT L'utilisateur CREER SA LISTE DE FILM PREFERES 
#
#
top_film=[]
prefer_movie1=input("entrer votre film préféré n1")
prefer_movie2=input("entrer votre film préféré n2")
prefer_movie3=input("entrer votre film préféré n3")
top_film.append(prefer_movie1)
top_film.append(prefer_movie2)
top_film.append(prefer_movie3)
print(f"le deuxieme film pref est:{top_film[1] }")
top_film.remove(prefer_movie3)
top_film.append("avatar")
print(f"votre liste finale:{top_film}")
