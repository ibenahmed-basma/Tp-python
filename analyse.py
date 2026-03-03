from calculs import moyenne

def analyser(etudiants, groupes, matieres, seuil_groupe=10, seuil_ecart=10):

    alertes = {
        "doublons_matiere": [],
        "profil_incomplet": [],
        "groupe_faible": [],
        "ecart_eleve": []
    }

    #  Plusieurs notes même matière
    for nom in etudiants:
        for matiere in etudiants[nom]:
            if len(etudiants[nom][matiere]) > 1:
                alertes["doublons_matiere"].append((nom, matiere))

    #  Profil incomplet
    for nom in etudiants:
        if len(etudiants[nom]) < len(matieres):
            alertes["profil_incomplet"].append(nom)

    #  Groupe faible
    for groupe in groupes:
        notes_groupe = []
        for nom in groupes[groupe]:
            for matiere in etudiants[nom]:
                notes_groupe.extend(etudiants[nom][matiere])

        if moyenne(notes_groupe) < seuil_groupe:
            alertes["groupe_faible"].append(groupe)

    #  Écart élevé
    for nom in etudiants:
        toutes_notes = []
        for matiere in etudiants[nom]:
            toutes_notes.extend(etudiants[nom][matiere])

        if toutes_notes:
            ecart = max(toutes_notes) - min(toutes_notes)
            if ecart > seuil_ecart:
                alertes["ecart_eleve"].append(nom)

    return alertes