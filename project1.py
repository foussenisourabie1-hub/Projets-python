#ICI ON VEUT CONNAITRE  LE NOM L'AGEDE L'UTILISATEUR 
#input est utiliser pour poser des questions aux utilisateur
#pour poser une question a un utilisateur sachant que la reponse souhaiter
#  est tout d'autre qu'un simple caractère il est necessaire d'utiliser 
# le type de la reponse souhaiter avant de commencer dans notre cas on utiliser Int car la reponse souhaiter(age)est un entier 
# on a aussi employée  la bouble if else 
# aussi n'oublions pas l'importance  du f pour affiche .en outre le fameux f nous permert ici d'afficher un cartere en milieu de phrase
#  mais se caractere doit obligatoire etreente accolade {}
Nom = input ("comment t'appelles-tu?")
age = int (input("quel age as-tu?"))
if age >= 18:
    print(f"salut {Nom} tu es majeur!")
else:
    print(f"salut {Nom} tu es encore mineur")
