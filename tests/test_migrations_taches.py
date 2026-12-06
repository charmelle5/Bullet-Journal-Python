"""Tests de la migration de fin de journée et de fin de mois."""

from datetime import date

from bullet_journal.entrees import Note, Tache
from bullet_journal.journal import Journal
from bullet_journal.migrations_taches import (
    migrer_fin_de_journee,
    migrer_fin_de_mois,
    premier_jour_mois_suivant,
)


def test_migrer_fin_de_journee_au_lendemain():
    """Seules les tâches à faire du jour sont migrées au lendemain."""
    mon_journal = Journal()
    a_faire = Tache("Courses", "Pain", date(2026, 12, 1))
    finie = Tache("Sport", "Courir", date(2026, 12, 1))
    autre_jour = Tache("Lire", "Roman", date(2026, 12, 5))
    note = Note("Idée", "Gâteau", date(2026, 12, 1))
    for entree in (a_faire, finie, autre_jour, note):
        mon_journal.ajouter_entree(entree)
    finie.terminer()

    nouvelles = migrer_fin_de_journee(mon_journal, date(2026, 12, 1))

    assert len(nouvelles) == 1
    assert nouvelles[0].nom == "Courses"
    assert nouvelles[0].date_prevue == date(2026, 12, 2)
    assert nouvelles[0].id in mon_journal.entrees
    assert a_faire.etat == "migrée"
    assert finie.etat == "terminée"
    assert autre_jour.etat == "à faire"


def test_migrer_fin_de_journee_date_choisie():
    """On peut choisir la date vers laquelle migrer."""
    mon_journal = Journal()
    mon_journal.ajouter_entree(Tache("Courses", "Pain", date(2026, 12, 1)))
    nouvelles = migrer_fin_de_journee(mon_journal, date(2026, 12, 1),
                                      date(2026, 12, 10))
    assert nouvelles[0].date_prevue == date(2026, 12, 10)


def test_migrer_fin_de_journee_rien_a_migrer():
    """Un jour sans tâche à faire ne migre rien."""
    mon_journal = Journal()
    assert migrer_fin_de_journee(mon_journal, date(2026, 12, 1)) == []


def test_migrer_fin_de_mois():
    """Les tâches à faire du mois vont au 1er du mois suivant."""
    mon_journal = Journal()
    t1 = Tache("Courses", "Pain", date(2026, 11, 3))
    t2 = Tache("Sport", "Courir", date(2026, 11, 28))
    t3 = Tache("Noël", "Cadeaux", date(2026, 12, 20))
    for tache in (t1, t2, t3):
        mon_journal.ajouter_entree(tache)

    nouvelles = migrer_fin_de_mois(mon_journal, 2026, 11)

    assert len(nouvelles) == 2
    assert all(n.date_prevue == date(2026, 12, 1) for n in nouvelles)
    assert t1.etat == "migrée" and t2.etat == "migrée"
    assert t3.etat == "à faire"


def test_premier_jour_mois_suivant_decembre():
    """Décembre passe bien à janvier de l'année suivante."""
    assert premier_jour_mois_suivant(2026, 12) == date(2027, 1, 1)
    assert premier_jour_mois_suivant(2026, 5) == date(2026, 6, 1)
