phrase = input("Entrez une phrase : ")
phrase_min = phrase.lower()
mots = phrase_min.split()
#***nombre total**
nb_mots = len(mots)
#****mot le plus long****
mot_plus_long = max(mots, key=len)
#******nombre de voyelles*****
voyelles = "eayuio"
nb_voyelles = 0
for lettre in phrase_min:
    if lettre in voyelles:
        nb_voyelles += 1
#********construire nouvelle  phrase****
nouvelle_phrase = []
for m in mots:
    if len(m) % 2 == 0:
        nouvelle_phrase.append(m.upper())
    else:
        nouvelle_phrase.append(m)

nouvelle_phrase = " ".join(nouvelle_phrase)
print(f"\n--- Résultats ---")
print(f"Nombre total de mots : {nb_mots}")
print(f"Le mot le plus long : {mot_plus_long}")
print(f"Nombre total de voyelles : {nb_voyelles}")
print(f"Nouvelle phrase : {nouvelle_phrase}")