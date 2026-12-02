"""Diagnostic complet de l'environnement d'exécution ULINZI (Ticket S1-D1)."""

from __future__ import annotations

import os
import shutil
import socket
import subprocess
import sys
from pathlib import Path

import pytest
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def test_python_version() -> None:
    """Vérifie que l'interpréteur est bien Python 3.11+ dans l'environnement virtuel."""
    assert sys.version_info >= (3, 11), f"Python 3.11+ requis, détecté : {sys.version}"


def test_sumo_binary_and_home() -> None:
    """Vérifie la présence de SUMO_HOME et l'exécutable sumo 1.18.0."""
    sumo_home = os.environ.get("SUMO_HOME")
    assert sumo_home and Path(sumo_home).exists(), f"SUMO_HOME invalide ou absent : {sumo_home}"

    sumo_exe = shutil.which("sumo") or str(Path(sumo_home) / "bin" / "sumo.exe")
    assert Path(sumo_exe).exists(), f"Exécutable sumo introuvable : {sumo_exe}"

    proc = subprocess.run([sumo_exe, "--version"], capture_output=True, text=True, check=True)
    assert "1.18." in proc.stdout, f"Version SUMO inattendue :\n{proc.stdout}"


def test_core_python_imports() -> None:
    """Vérifie l'importation de toutes les dépendances RL, graphe, SUMO et DB."""
    import gymnasium
    import libsumo
    import networkx
    import psycopg2
    import sb3_contrib
    import stable_baselines3
    import sumolib
    import torch
    import traci
    from sb3_contrib import MaskablePPO

    assert gymnasium.__version__
    assert stable_baselines3.__version__
    assert sb3_contrib.__version__
    assert torch.__version__
    assert networkx.__version__
    assert psycopg2.__version__
    assert MaskablePPO is not None
    assert hasattr(libsumo, "simulation")
    assert hasattr(traci, "start")
    assert hasattr(sumolib, "net")


def test_postgres_port_reachable() -> None:
    """Vérifie que PostgreSQL écoute bien sur l'hôte et le port configurés."""
    host = os.environ.get("PGHOST", "127.0.0.1")
    port = int(os.environ.get("PGPORT", "5433"))

    with socket.create_connection((host, port), timeout=3.0) as sock:
        assert sock.fileno() != -1


def test_postgres_database_connection() -> None:
    """Teste la connexion authentifiée à la base dédiée ULINZI si .env est configuré."""
    import psycopg2

    password = os.environ.get("PGPASSWORD", "")
    if not password or password == "A_COMPLETER_LOCALEMENT":
        pytest.skip("PGPASSWORD non configuré dans .env — test authentifié ignoré.")

    conn = psycopg2.connect(
        host=os.environ.get("PGHOST", "127.0.0.1"),
        port=int(os.environ.get("PGPORT", "5433")),
        dbname=os.environ.get("PGDATABASE", "ulinzi_db"),
        user=os.environ.get("PGUSER", "postgres"),
        password=password,
        connect_timeout=5,
    )
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            row = cur.fetchone()
            assert row is not None and "PostgreSQL" in row[0]
    finally:
        conn.close()


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))
