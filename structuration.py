def structurer_donnees(valides):
    matieres = set()
    etudiants = {}
    groupes = {}

    for nom, matiere, note, groupe in valides:
        matieres.add(matiere)

        # Structure hiérarchique étudiant -> matière -> notes
        if nom not in etudiants:
            etudiants[nom] = {}
        if matiere not in etudiants[nom]:
            etudiants[nom][matiere] = []
        etudiants[nom][matiere].append(note)

        # Regroupement par groupe
        if groupe not in groupes:
            groupes[groupe] = set()
        groupes[groupe].add(nom)

    return matieres, etudiants, groupes