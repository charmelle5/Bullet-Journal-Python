from bullet_journal.entrees import Tache, Note
from bullet_journal.journal import Journal
from bullet_journal.exceptions import EntreeIntrouvableErreur

# 1. On initialise le journal
mon_journal = Journal()

# 2. On crée des entrées (grâce aux classes de ta collègue)
tache1 = Tache("Examen maths", "Réviser Proba")
tache2 = Tache("Finir oral", "Faire Powerpoint")
note1 = Note("Idée", "Faire un gâteau")

# 3. On les ajoute au journal
mon_journal.ajouter_entree(tache1)
mon_journal.ajouter_entree(tache2)
mon_journal.ajouter_entree(note1)

# Test de lister_taches_actives : doit retourner les 2 tâches
taches_actives = mon_journal.lister_taches_actives()
print(f"Nombre de tâches actives : {len(taches_actives)}")  # Doit afficher 2

# Test de modification d'état : on termine la première tâche
tache1.terminer()

# On reliste : il ne doit plus en rester qu'une seule active
taches_actives_apres = mon_journal.lister_taches_actives()
print(f"Nombre de tâches actives après 1 fin : {len(taches_actives_apres)}")  # Doit afficher 1
print(f"Tâche active restante : {taches_actives_apres[0].nom}")  # Doit afficher 'Finir le projet'

# Test de récupération par ID
recup = mon_journal.recuperer_entree(tache2.id)
print(f"Tâche récupérée par ID : {recup.nom}")  # Doit afficher 'Finir le projet'

# Test d'erreur (doit déclencher l'exception)
try:
    mon_journal.recuperer_entree("id-inconnu-123")
except EntreeIntrouvableErreur as e:
    print(f"Exception bien attrapée : {e}")

# Test de suppression valide : on supprime note_1
mon_journal.supprimer_entree(note1.id)
try:
    mon_journal.recuperer_entree(note1.id)
except EntreeIntrouvableErreur as e:
    print(f"Suppression confirmée, entrée introuvable : {e}")

# Test de suppression d'un ID inconnu
try:
    mon_journal.supprimer_entree("id-inconnu-123")
except EntreeIntrouvableErreur as e:
    print(f"Erreur de suppression bien attrapée : {e}")