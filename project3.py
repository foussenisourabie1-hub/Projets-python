#ICI ON VEUT GERER UN SYSTEME DE VENTE DE BILLET ET AUSSI UN SYSTEME POUR FAIRE CORRESPONDRE UNE TRANCHE D'AGE 
# A UN TYPE DE FILM DONNE 
#comme ici nous avons 3 cas de figures,il est donc inconsevable d'utiliser que la boucle if/else
#nous allons donc introduire notre nouvelle boucle elif qui vient completer la boucle if/else qui
#est incomplete pour ce cas de figure 
#BIEN IMBRIQUER IF/ELIF/ELSE POUR EVITER QUE CERTAINS BLOCS NE SOIENT PZS EXECUTES
age=int(input("quel est ton age?"))
if(age<12):
 print("ton ticket coute 5 euro.")
elif(12<=age<65):
 print("ton ticket coute 8 euro.")
else:
 print("ton ticket coute 7euro.")
if(age<=12):
   print("tu regardera un film de -12ans ")
elif(12<age<=65):
    print("tu regardera un film de ton choix")
else:
    print("vous aurez place preferentielle")