#ON VEUT DEMANDER A L'UTILISATEUR D'ENTRER UN UN FILM ,PUIS DE L'AJOUTER DANS NOTRE LISTE PREETABLIE DE FILM  
#on devra d'abord  initialiser une liste , demander a l'utilisateur d'ajouter un film grace a input,
#ensuite pour ajouter un element a une liste , on utilise le nom de la liste suivi de ".append" puis du nouvelle element a ajouter
#pour afficher un element on utilise son index dans notre cas "ma_liste[2]"
#!!!!!!!les indices dans une liste son numerotés toujours a partir de 0
ma_liste= ["BMF","snonfall","powerbook"]
new_movie=(input("entrer un film"))
("{new_movie}")
ma_liste. append (new_movie)
print(f"voici la nouvelle liste :{ma_liste}")
print(len(ma_liste))
print(ma_liste[2])
ma_liste.sort()
print(ma_liste)
