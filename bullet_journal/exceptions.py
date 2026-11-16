#pour l'instant pass dans toutes les classe on les remplira en fct des etapes du projet

class ErreurDansBulletJournal(Exception):
    pass

class EntreeIntrouvableErreur(ErreurDansBulletJournal):
    pass

class TransitionInterditeErreur(ErreurDansBulletJournal):
    pass

class NomVideErreur(ErreurDansBulletJournal):
    pass

class DateInvalideErreur(ErreurDansBulletJournal):
    pass
