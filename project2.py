#ICI ON VEUT CONNAITRE LE NOM PUIS L'AGE ACTUEL   DE l'UTILISATEUR A PARTIR DE SON ANNEE DE NAISSANCE
#après avoir posé la question a l"utilisateur on creer une variable année_de_naissance a laquelle on affecte 
#2026(l'année du moment present) - l'année de naissance 
#on a aussi utiliser la boucle if else 
nom=input("comment t'appelle-tu")
année_de_naissance=int(input("quel est ton année denaissance"))
desk=2026- année_de_naissance
print(f"tu t'appelles {nom} et tu as  {desk }ans.")
if(desk>18 ) :
 print("tu es majeur")
else:
 print(" tu es mineur")