def valider(enregistrement):
    nom, matiere, note, groupe = enregistrement

    if not nom:
        return (False, "Nom vide")
    if not matiere:
        return (False, "Matière vide")
    if not groupe:
        return (False, "Groupe vide")

    try:
        note = float(note)
    except:
        return (False, "Note non numérique")

    if note < 0 or note > 20:
        return (False, "Note hors intervalle [0,20]")

    return (True, "")