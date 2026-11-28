"""Atalho de deploy do VIS SPHURA na raiz do projeto.

Uso:
    gh auth login
    python deploy.py

As URLs são lidas de deploy_config.json (arquivo local, ignorado pelo Git).
"""

import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parent / "tools" / "deploy.py"), run_name="__main__")
