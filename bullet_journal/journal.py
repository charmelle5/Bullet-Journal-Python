import logging
from datetime import date
from typing import List

from bullet_journal.entrees import Entree, Tache
from bullet_journal.exceptions import (
EntreeIntrouvableErreur,
TransitionInterditeErreur,
)

logger = logging.getLogger(__name__)

class Journal:
    def __init__(self) -> None:
        # Dictionnaire pour stocker les entrées avec leur identifiant unique comme clé
        self.entrees: dict[str, Entree] = {}

    def ajouter_entree(self, entree: Entree) -> None:
        """Ajoute une entrée au journal."""
        self.entrees[entree.id] = entree

    def recuperer_entree(self, entree_id: str) -> Entree:
        """Retrouve une entrée par son identifiant unique."""
        if entree_id not in self.entrees:
            raise EntreeIntrouvableErreur(f"Aucune entrée trouvée avec l'ID : {entree_id}")
        return self.entrees[entree_id]

    def supprimer_entree(self, entree_id: str) -> None:
        """Supprime une entrée du journal."""
        if entree_id not in self.entrees:
            raise EntreeIntrouvableErreur(f"Impossible de supprimer : ID inconnu {entree_id}")
        del self.entrees[entree_id]

    def lister_taches_actives(self) -> List[Tache]:
        """Retourne la liste des tâches qui sont actuellement à l'état 'à faire'."""
        taches_actives = []
        for entree in self.entrees.values():
            if isinstance(entree, Tache) and entree.etat == "à faire":
                taches_actives.append(entree)
        return taches_actives

    def ajouter_tache(self, nom: str, description: str) -> Tache:
        """Cree une tache pour aujourd'hui et l'ajoute au journal."""
        tache = Tache(nom, description)
        self.ajouter_entree(tache)
        return tache

    def terminer_tache(self, entree_id: str) -> None:
        """Termine la tache qui a cet identifiant."""
        entree = self.recuperer_entree(entree_id)
        #on verifie que c'est bien une tache et pas une note ou un evenement
        if not isinstance(entree, Tache):
            raise TransitionInterditeErreur("seule une tache peut etre terminee")
        entree.terminer()

    def migrer_tache(self, entree_id: str, nouvelle_date: date) -> Tache:
        """Migre une tache vers une autre date et ajoute la copie au journal."""
        entree = self.recuperer_entree(entree_id)
        if not isinstance(entree, Tache):
            raise TransitionInterditeErreur("seule une tache peut etre migree")
        nouvelle_tache = entree.migrer(nouvelle_date)
        #la nouvelle tache a un nouvel id donc on l'ajoute au journal
        self.ajouter_entree(nouvelle_tache)
        return nouvelle_tache
