#ICI ON VEUT AUE L'UTILISATEUR ENTRE UN NOM ET UN MOT DE PASSE BIEN SPECIFIQUES POUR AVOIR ACCES 
# pour se faire on utilisera i
# la boucle if/else 
# cependant vu qu'on veut faire combiner deux caracteristiques bien distincts on utilisera l'operateur bolleen "and" 
Name=input("what's your name?")
password=int(input("your password ?"))
if (Name=="admin"and password ==123):
    print("authorized acces")
else:
    print("action failled")