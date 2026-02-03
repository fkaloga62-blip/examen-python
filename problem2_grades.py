students= [ ("Ali", 12),("Fatou", 17),("Moussa", 9),("Awa", 14),("Ibrahima", 7)]
    #*****etudiants et notes******
print("Liste des étudiants et leurs notes :")
for nom, note in students:
    print(f"- {nom} : {note}/20")
    #****moyenne de la classe******
    total_notes = 0
note_max = students[0][1] 
note_min = students[0][1]

admis = []
ajournes = []
for nom, note in students:
    total_notes += note
#*********note maximale*****
if note > note_max:
        note_max = note
#****note minimale********
        if note < note_min:
         note_min = note

         if note >= 10:
          admis.append(nom)
else:
        ajournes.append(nom)

        moyenne = total_notes / len(students)
#*********affichons les résultats**
        print("-" * 20)
print(f"Moyenne de la classe : {moyenne}")
print(f"Note maximale : {note_max}")
print(f"Note minimale : {note_min}")
print("-" * 20)
print(f"Étudiants admis : {admis}")
print(f"Étudiants ajournés : {ajournes}")
        
