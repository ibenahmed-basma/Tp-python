from validation import valider
from structuration import structurer_donnees
from analyse import analyser
from calculs import moyenne

 
# Données fournies
 

donnees = [
    ("Sara", "Math", 12, "G1"),
    ("Sara", "Info", 14, "G1"),
    ("Ahmed", "Math", 9, "G2"),
    ("Adam", "Chimie", 18, "G1"),
    ("Sara", "Math", 11, "G1"),
    ("Bouchra", "Info", "abc", "G2"),
    ("", "Math", 10, "G1"),
    ("Yassine", "Info", 22, "G2"),
    ("Ahmed", "Info", 13, "G2"),
    ("Adam", "Math", None, "G1"),
    ("Sara", "Chimie", 16, "G1"),
    ("Adam", "Info", 7, "G1"),
    ("Ahmed", "Math", 9, "G2"),
    ("Hana", "Physique", 15, "G3"),
    ("Hana", "Math", 8, "G3"),
]

 
# PARTIE 1 : Nettoyage
 

valides = []
erreurs = []
doublons_exact = set()
vus = set()

for ligne in donnees:
    if ligne in vus:
        doublons_exact.add(ligne)
    else:
        vus.add(ligne)

    est_valide, raison = valider(ligne)

    if est_valide:
        nom, matiere, note, groupe = ligne
        valides.append((nom, matiere, float(note), groupe))
    else:
        erreurs.append({"ligne": ligne, "raison": raison})

 
# PARTIE 2 : Structuration
 

matieres, etudiants, groupes = structurer_donnees(valides)

 
# PARTIE 3 : Calcul des moyennes
 
print("\n=== MOYENNES PAR ETUDIANT ===")

for nom in etudiants:
    toutes_notes = []
    print(f"\nEtudiant : {nom}")

    for matiere in etudiants[nom]:
        notes = etudiants[nom][matiere]
        moy_matiere = moyenne(notes)
        print(f"  {matiere} -> Moyenne : {moy_matiere:.2f}")
        toutes_notes.extend(notes)

    moy_generale = moyenne(toutes_notes)
    print(f"  Moyenne Generale : {moy_generale:.2f}")

 
# PARTIE 4 : Analyse avancée
 
alertes = analyser(etudiants, groupes, matieres)

print("\n=== ALERTES DETECTEES ===")
for type_alerte, contenu in alertes.items():
    print(type_alerte, ":", contenu)

print("\n=== MATIERES ===")
print(matieres)

print("\n=== GROUPES ===")
print(groupes)

print("\n=== ERREURS ===")
print(erreurs)

print("\n=== DOUBLONS EXACTS ===")
print(doublons_exact)