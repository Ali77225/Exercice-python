import outils

notes_brut = ["12.5", "15", "abc", "9", "18.25"]

try :
  print(notes_brut)
  int(notes_brut[2])
except ValueError:
  print("Erreur : None")

moy = outils.moyenne(notes_brut)
print(moy)

