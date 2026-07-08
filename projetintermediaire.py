# Écrire dans un fichier
with open("notes.txt", "w", encoding="utf-8") as f:
 f.write("Aminata : 14\n")
 f.write("Koné : 17\n")
# Lire tout le fichier
with open("notes.txt", "r", encoding="utf-8") as f:
 contenu = f.read()
print(contenu)
# Lire ligne par ligne
with open("notes.txt", "r", encoding="utf-8") as f:
 for ligne in f:
  print(ligne.strip()) # strip() enlève le \n