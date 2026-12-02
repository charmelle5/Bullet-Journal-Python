import uuid
import logging
from datetime import date, datetime, time

from bullet_journal.exceptions import (
NomVideErreur, 
TransitionInterditeErreur,
DateInvalideErreur,
)

logger = logging.getLogger(__name__)
class Entree:
  
    #nom et description sont des textes donc str
    #date prevue peut etre vide
    def __init__(self, nom: str, description: str, date_prevue= None) -> None:
    #si le nom est vide ou que des espaces on leve une erreur
        if nom.strip() == "":
            raise NomVideErreur("le nom ne peut pas etre vide")
        #on precise les types 
        self.id: str = str(uuid.uuid4())
        self.nom: str = nom
        self.description: str = description
        if date_prevue is None:
            self.date_prevue: date = date.today()
        else:
            self.date_prevue: date = date_prevue
        self.date_creation: datetime = datetime.now()
        #signifiants possibles sont * (priorite) et ! (idee)
        self.signifiants: set[str] = set()

    def ajouter_signifiant(self, signifiant: str) -> None:
        #on accepte que * et !
        if signifiant not in ("*", "!"):
            raise ValueError("signifiant inconnu, il faut * ou !")
        self.signifiants.add(signifiant)

    def retirer_signifiant(self, signifiant: str) -> None:
        #discard ne crash pas si le signifiant n'y est pas
        self.signifiants.discard(signifiant)


    def symbole(self) -> str:
        #chaque classe fille va redefinir cette methode avec son propre symbole
        return "?"

    def afficher(self) -> str:
        #marche pour toutes les entrees grace a symbole()
        #sorted pour que * et ! soient toujours dans le meme ordre
        signes = "".join(sorted(self.signifiants))
        if signes != "":
            signes = signes + " "
        return f"{signes}{self.symbole()} {self.nom} : {self.description}"
      
class Tache(Entree):
  
    def __init__(self, nom: str, description: str, date_prevue=None) -> None:
        #on appelle le __init__ de la classe mère avec super() pour generer les var sans les réecrie
        super().__init__(nom, description, date_prevue)
        #on ajoute l'attribut état qui est spécifique à la tache
        self.etat: str = "à faire"
      
    def terminer(self) -> None:
        #on peut pas terminer une tache qui a ete abandonnee
        if self.etat == "abandonnée":
            raise TransitionInterditeErreur("impossible de terminer une tache abandonnee")
        self.etat = "terminée"

    def abandonner(self) -> None:
        #une tache deja terminee na pas besoin detre abandonnee
        if self.etat == "terminée":
            raise TransitionInterditeErreur("impossible dabandonner une tache terminee")
        self.etat = "abandonnée"
        
    def migrer(self, nouvelle_date: date) -> "Tache":
        #on migre seulement une tache qui est encore a faire
        if self.etat != "à faire":
            raise TransitionInterditeErreur("on peut migrer que une tache a faire")
        if nouvelle_date <= self.date_prevue:
            raise DateInvalideErreur("la nouvelle date doit etre apres la date prevue")
        self.etat = "migrée"
        #on cree une nouvelle tache pour le nouveau jour, elle aura un nouvel id
        return Tache(self.nom, self.description, nouvelle_date)

    def planifier(self, date_future: date) -> None:
        #pareil on planifie seulement une tache a faire
        if self.etat != "à faire":
            raise TransitionInterditeErreur("on peut planifier que une tache a faire")
        if date_future <= self.date_prevue:
            raise DateInvalideErreur("la date doit etre dans le futur")
        self.etat = "planifiée"
        self.date_prevue = date_future
        
    def symbole(self) -> str:
        #le symbole depend de l'etat de la tache
        symboles = {
            "à faire": "•",
            "terminée": "×",
            "migrée": ">",
            "planifiée": "<",
            "abandonnée": "~",
        }
        return symboles[self.etat]
      
class Evenement(Entree):
  
    def __init__(self, nom: str, description: str, date_prevue=None, heure=None) -> None:
        #pareil que class tache on appelle super()
        super().__init__(nom, description, date_prevue)
        self.heure = heure

    def symbole(self) -> str:
        return "○"
  
class Note(Entree):
    def symbole(self) -> str:
        return "–"
