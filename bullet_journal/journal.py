from typing import List
from bullet_journal.entrees import Entree, Tache
from bullet_journal.exceptions import EntreeIntrouvableErreur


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