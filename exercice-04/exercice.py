ventes = [
    {"produits" : "café", "prix" : 2.5, "quantité" : 120},
    {"produits" : "thé", "prix" : 2.0, "quantité" : 80},
    {"produits" : "jus", "prix" : 3.5, "quantité" : 45},
]

#1
dictionnaire_ca_par_produits = {
    "ca_café": ventes[0]["prix"] * ventes[0]["quantité"],
    "ca_thé": ventes[1]["prix"] * ventes[1]["quantité"],
    "ca_jus": ventes[2]["prix"] * ventes[2]["quantité"]
}
print(dictionnaire_ca_par_produits)

#2
ca_total = dictionnaire_ca_par_produits["ca_café"] + dictionnaire_ca_par_produits["ca_thé"] + dictionnaire_ca_par_produits["ca_jus"]
print(ca_total)

#3
print(max(dictionnaire_ca_par_produits.values()))

meilleur_produit = max(dictionnaire_ca_par_produits, key=dictionnaire_ca_par_produits.get)
print(meilleur_produit)
