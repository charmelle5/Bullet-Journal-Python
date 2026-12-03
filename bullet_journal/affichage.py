from datetime import date

from bullet_journal.entrees import Entree
from bullet_journal.journal import Journal


def entrees_du_jour(journal: Journal, jour: date) -> list[Entree]:
    resultat = []
    for entree in journal.entrees.values():
        if entree.date_prevue == jour:
            resultat.append(entree)
    return resultat


def afficher_daily_log(journal: Journal, jour: date) -> str:
    #on met la date en titre pour savoir ce qu'on a a faire ce jour la
    texte = jour.strftime("%d/%m/%Y") + "\n"
    for entree in entrees_du_jour(journal, jour):
        texte = texte + entree.afficher() + "\n"
    return texte
