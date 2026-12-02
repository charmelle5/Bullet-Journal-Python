import logging
import os

def configurer_logs(dossier: str ="logs") -> None:
    #creer dossier logs s'il existe pas sinon true
    os.makedirs(dossier, exist_ok=True)
    
    #on crée deux fichiers un pour historique complet et un pour les erreurs
    journal = logging.getLogger()
    journal.setLevel(logging.DEBUG)
    #chemin vers debug
    chemin_debug = os.path.join(dossier, "debug.log")

    # si les fichiers sont deja branches on les rajoute pas
    for handler in journal.handlers:
        if isinstance(handler, logging.FileHandler and handler.baseFilename == os.path.abspath(chemin_debug)):
            return

    #on fait le fichier qui enregistre tout
    fichier_debug = logging.FileHandler("debug.log")
    fichier_debug.setLevel(logging.DEBUG)

    #on fait le fichier qui enregistre que les grosses erreurs
    #mtn dans dossier logs
    fichier_erreurs = logging.FileHandler(os.path.join(dossier, "erreurs.log"))
    fichier_erreurs.setLevel(logging.ERROR)

    #on choisit comment on affiche le texte
    format_log = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s') #date - type de log - message
    fichier_debug.setFormatter(format_log)
    fichier_erreurs.setFormatter(format_log)

    #on donne nos fichiers au logger
    journal.addHandler(fichier_debug)
    journal.addHandler(fichier_erreurs)
