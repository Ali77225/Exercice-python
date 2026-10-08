produit = "clavier"
prix_ht = 19.90
quantite = 3
taux_tva = 0.2

total_ht = prix_ht * quantite
total_ttc = total_ht * (1 + taux_tva)
print(f"le total hors taxes arrondi est : {total_ht:.2f}")
print(f"le total ttc arrondi est : {total_ttc:.2f}")

prix_texte = "19.90"
print(float(prix_texte))
total_ht = prix_ht * quantite
total_ttc = total_ht * (1 + taux_tva)
print(f"le total hors taxes arrondi est : {total_ht:.2f}")
print(f"le total ttc arrondi est : {total_ttc:.2f}")


