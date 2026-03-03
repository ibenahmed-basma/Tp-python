def somme_recursive(liste):
    if len(liste) == 0:
        return 0
    return liste[0] + somme_recursive(liste[1:])


def moyenne(liste):
    if len(liste) == 0:
        return 0
    return somme_recursive(liste) / len(liste)