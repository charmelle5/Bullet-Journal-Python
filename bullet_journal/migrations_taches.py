"""Migration des tâches non terminées en fin de journée ou en fin de mois.

En Bullet Journal, à la fin d'une journée (ou d'un mois), chaque tâche
encore « à faire » est reportée : on la marque comme migrée (symbole >)
et une copie est créée à la nouvelle date.
"""

import logging
from datetime import date, timedelta

from bullet_journal.entrees import Tache
from bullet_journal.journal import Journal

logger = logging.getLogger(__name__)


def taches_a_migrer(journal: Journal, jour: date) -> list[Tache]:
    """Retourne les tâches encore « à faire » prévues pour ce jour."""
    resultat = []
    for entree in journal.entrees.values():
        if (isinstance(entree, Tache) and entree.etat == "à faire"
                and entree.date_prevue == jour):
            resultat.append(entree)
    return resultat


def migrer_fin_de_journee(journal: Journal, jour: date,
                          nouvelle_date: date | None = None) -> list[Tache]:
    """Migre toutes les tâches non terminées d'un jour vers un autre.

    Par défaut, les tâches sont reportées au lendemain.
    Retourne la liste des nouvelles tâches créées.
    """
    if nouvelle_date is None:
        nouvelle_date = jour + timedelta(days=1)
    # on fait la liste avant de migrer car migrer_tache ajoute des entrées
    # au journal et on ne peut pas modifier un dict pendant qu'on le parcourt
    a_migrer = taches_a_migrer(journal, jour)
    nouvelles = []
    for tache in a_migrer:
        nouvelles.append(journal.migrer_tache(tache.id, nouvelle_date))
    logger.info("Fin de journée %s : %d tâche(s) migrée(s) au %s",
                jour, len(nouvelles), nouvelle_date)
    return nouvelles


def premier_jour_mois_suivant(annee: int, mois: int) -> date:
    """Retourne le 1er jour du mois qui suit annee/mois."""
    if mois == 12:
        return date(annee + 1, 1, 1)
    return date(annee, mois + 1, 1)


def migrer_fin_de_mois(journal: Journal, annee: int,
                       mois: int) -> list[Tache]:
    """Migre les tâches non terminées d'un mois au 1er du mois suivant.

    Retourne la liste des nouvelles tâches créées.
    """
    nouvelle_date = premier_jour_mois_suivant(annee, mois)
    # meme principe : on fait la liste d'abord, on migre ensuite
    a_migrer = []
    for entree in journal.entrees.values():
        if (isinstance(entree, Tache) and entree.etat == "à faire"
                and entree.date_prevue.year == annee
                and entree.date_prevue.month == mois):
            a_migrer.append(entree)
    nouvelles = []
    for tache in a_migrer:
        nouvelles.append(journal.migrer_tache(tache.id, nouvelle_date))
    logger.info("Fin de mois %02d/%d : %d tâche(s) migrée(s) au %s",
                mois, annee, len(nouvelles), nouvelle_date)
    return nouvelles
