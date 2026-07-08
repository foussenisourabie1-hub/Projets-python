#Mini-projet : Gestionnaire de notes
etudiants = {}
def ajouter_etudiant(nom, notes):
  etudiants[nom] = notes
  print(f"'{nom}' ajouté avec {len(notes)} note(s).")
  def calculer_stats(notes):
   if not notes:
    return 0, 0, 0
  moyenne = sum(notes) / len(notes)
# TODO : remplacer les 0 par le vrai min et le vrai max
  return moyenne, 0, 0
def afficher_bulletin():
  print("\n" + "="*42)
  print(" BULLETIN DE NOTES")
  print("="*42)
  for nom, notes in etudiants.items():
   moy, mini, maxi = calculer_stats(notes)
   print(f" {nom:<18} | Moy:{moy:5.2f} | Min:{mini} | Max:{maxi}")
   print("="*42)
def sauvegarder(fichier):
  try:
    with open(fichier, "w", encoding="utf-8") as f:
        f.write("BULLETIN DE NOTES\n" + "="*42 + "\n")
        for nom, notes in etudiants.items():
            moy, mini, maxi = calculer_stats(notes)
    # TODO : écrire la ligne de chaque étudiant dans lefichier
    pass
    print(f"Sauvegardé dans '{fichier}'.")
  except Exception as e:
    print(f"Erreur : {e}")
# ── Programme principal ──
ajouter_etudiant("Aminata Diallo", [14, 16, 12, 18])
ajouter_etudiant("Koné Ibrahima", [9, 11, 13, 10])
ajouter_etudiant("Fatou Ouédraogo", [17, 15, 19, 16])
afficher_bulletin()
sauvegarder("bulletin.txt")
