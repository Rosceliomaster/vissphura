"""Gera um pacote de deploy compatível com o VIS SPHURA real.

Diferente do pacote genérico colado pelo usuário, este copia os arquivos
atualmente em uso no projeto — js/main.js, Codigo.gs, deploy.py — para que
não haja divergência entre o pacote e o site publicado.

Uso:
    python tools/gerar_pacote_deploy.py

Saída:
    vis_sphura_deploy_pack.zip

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
"""

import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACK = ROOT / "vis_sphura_deploy_pack"
ZIP = ROOT / "vis_sphura_deploy_pack.zip"

LEIA_ME = """VIS SPHURA — PACOTE DE DEPLOY COMPATÍVEL
=========================================

Este pacote foi gerado a partir dos arquivos REAIS do projeto, não de uma
versão alternativa. Não substitua o js/main.js por versões genéricas.

CONTEÚDO
--------
  deploy.py                  atalho na raiz -> python deploy.py
  tools/deploy.py            commit + push + GitHub Pages
  deploy_config.example.json modelo das URLs (copie para deploy_config.json)
  js/main.js                 JavaScript real do site
  Codigo.gs                  Apps Script real (aba Cadastros_Aceite)
  .nojekyll                  necessário para GitHub Pages

COMO USAR
---------
1) Extraia dentro de:
   C:\\Users\\PC 2\\Downloads\\Site Projeto fisico saudavel
   (arquivos idênticos serão apenas sobrescritos por cópias iguais)

2) Autentique:
   cd "C:\\Users\\PC 2\\Downloads\\Site Projeto fisico saudavel"
   gh auth login

3) Preencha deploy_config.json:
   {
     "apps_script_url": "https://script.google.com/macros/s/SEU_ID/exec",
     "whatsapp_url": "https://chat.whatsapp.com/SEU_CONVITE"
   }

4) Rode:
   python deploy.py

O deploy usa o repositório Rosceliomaster/vissphura e publica em:
   https://rosceliomaster.github.io/vissphura/

O arquivo deploy_config.json está no .gitignore: as URLs nunca vão para o
repositório público.

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
"""


def gerar():
    if PACK.exists():
        shutil.rmtree(PACK)
    (PACK / "tools").mkdir(parents=True)
    (PACK / "js").mkdir(parents=True)

    copias = [
        (ROOT / "deploy.py", PACK / "deploy.py"),
        (ROOT / "tools" / "deploy.py", PACK / "tools" / "deploy.py"),
        (ROOT / "deploy_config.example.json", PACK / "deploy_config.example.json"),
        (ROOT / "js" / "main.js", PACK / "js" / "main.js"),
        (ROOT / "google-apps-script" / "Codigo.gs", PACK / "Codigo.gs"),
    ]
    for origem, destino in copias:
        if not origem.is_file():
            raise SystemExit(f"ERRO: arquivo de origem não encontrado: {origem}")
        shutil.copy2(origem, destino)

    (PACK / ".nojekyll").write_text("", encoding="utf-8")
    (PACK / "LEIA-ME.txt").write_text(LEIA_ME, encoding="utf-8")

    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        for arquivo in sorted(PACK.rglob("*")):
            if arquivo.is_file():
                zf.write(arquivo, arquivo.relative_to(PACK))

    print(f"Pacote gerado: {ZIP}")
    print(f"Tamanho: {ZIP.stat().st_size} bytes")
    print("Conteúdo:")
    with zipfile.ZipFile(ZIP) as zf:
        for nome in zf.namelist():
            print(f"  - {nome}")


if __name__ == "__main__":
    gerar()
