# ICI ON VEUT QUE L'UTILISATEUR EN L'OCCURANCE UN ETUDIANT DANS NOTRE CAS CREE UNE LISTE DE SES NOTES
#por ne pas a entrer plusieurs a répétition,nous allons utiliser la boucle "for"   
#la boucle "for" marche comme suit:
#on a besoin d'un compteur en l'occurance i puis de range suivi du nombre 
#de fois qu'on veut effectuer l"opération dans notre cas  on a choisi 4 
#n'oublions pas le {i+1} ,il est primordial pour notre code'
notes=[]
for i in range(4):
    while True:
     entrer_notes=int(input(f"entrer la note {i+1}:"))
     if(0<=entrer_notes<=20):
      notes.append(entrer_notes)
      break
     else:
        print("ta note doit etre comprise entre 0 et 20")
print("tes notes sont:{notes}")
moyenne=sum(notes)/len(notes)
print(f"ta moyenne est {moyenne}")
if (moyenne>=10):
    print("bravooo")
else:
    print("dommage")
