import uuid
from datetime import date, datetime, time
from bullet_journal.exceptions import NomVideErreur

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
      
class Tache(Entree):
  
    def __init__(self, nom: str, description: str, date_prevue=None) -> None:
        #on appelle le __init__ de la classe mère avec super() pour generer les var sans les réecrie
        super().__init__(nom, description, date_prevue)
        #on ajoute l'attribut état qui est spécifique à la tache
        self.etat: str = "à faire"
      
    def terminer(self) -> None:
        self.etat = "terminée"
      
class Evenement(Entree):
  
    def __init__(self, nom: str, description: str, date_prevue=None, heure=None) -> None:
        #pareil que class tache on appelle super()
        super().__init__(nom, description, date_prevue)
        self.heure = heure
  
class Note(Entree):
    pass #comme on rajoute rien on a juste a mettre pass
