"""Tests de la configuration des logs."""

import logging

from bullet_journal.gestion_logs import configurer_logs


def test_fichiers_logs_crees(tmp_path):
    configurer_logs(str(tmp_path / "logs"))
    logging.getLogger("test").error("message de test")
    assert (tmp_path / "logs" / "debug.log").exists()
    assert (tmp_path / "logs" / "erreurs.log").exists()
