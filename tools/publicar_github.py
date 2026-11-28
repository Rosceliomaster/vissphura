"""Integra e publica o projeto VIS SPHURA no GitHub Pages.

Pré-requisito: GitHub CLI autenticado -> gh auth login

Uso:
    python tools/publicar_github.py \
        --apps-script-url "https://script.google.com/macros/s/SEU_ID/exec" \
        --whatsapp-url "https://chat.whatsapp.com/SEU_CONVITE"

Para apenas criar/publicar sem alterar as URLs (modo demonstração):
    python tools/publicar_github.py --yes

Opções úteis:
    --repo vis-sphura       Nome do repositório (padrão: vis-sphura)
    --owner USUARIO         Dono do repo (padrão: usuário autenticado no gh)
    --yes                   Não pede confirmação antes de publicar
    --no-pages              Não tenta ativar o GitHub Pages via API

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN_JS = ROOT / "js" / "main.js"
PLACEHOLDER_APPS = "COLE_AQUI_A_URL_DO_APP_DA_WEB_EXEC"
PLACEHOLDER_GRUPO = "COLE_AQUI_O_LINK_DO_GRUPO_WHATSAPP"


def executar(comando, *, entrada=None, verificar=True, silencioso=False):
    """Executa um comando na raiz do projeto e devolve o CompletedProcess."""
    processo = subprocess.run(
        comando,
        cwd=str(ROOT),
        input=entrada,
        text=True,
        capture_output=True,
    )
    if processo.stdout and not silencioso:
        print(processo.stdout.rstrip())
    if processo.stderr and not silencioso:
        print(processo.stderr.rstrip(), file=sys.stderr)
    if verificar and processo.returncode != 0:
        raise SystemExit(f"Falha ao executar: {' '.join(comando)}")
    return processo


def validar_urls(apps_url, whats_url):
    if apps_url and not (
        apps_url.startswith("https://script.google.com/macros/s/") and "/exec" in apps_url
    ):
        raise SystemExit("ERRO: --apps-script-url deve ser a URL /exec do Apps Script.")
    if whats_url and not whats_url.startswith("https://"):
        raise SystemExit("ERRO: --whatsapp-url deve começar com https://")


def atualizar_main_js(apps_url, whats_url):
    """Substitui apenas os placeholders, preservando o resto do arquivo."""
    if not apps_url and not whats_url:
        print("Aviso: nenhuma URL informada — site permanecerá em modo demonstração.")
        return False

    texto = MAIN_JS.read_text(encoding="utf-8")
    original = texto

    if apps_url:
        texto, n = re.subn(
            r"const GOOGLE_SCRIPT_URL = '[^']*';",
            f"const GOOGLE_SCRIPT_URL = '{apps_url}';",
            texto,
            count=1,
        )
        if n != 1:
            raise SystemExit("ERRO: não encontrei a constante GOOGLE_SCRIPT_URL em js/main.js.")

    if whats_url:
        texto, n = re.subn(
            r"const WHATSAPP_GROUP_URL = '[^']*';",
            f"const WHATSAPP_GROUP_URL = '{whats_url}';",
            texto,
            count=1,
        )
        if n != 1:
            raise SystemExit("ERRO: não encontrei a constante WHATSAPP_GROUP_URL em js/main.js.")

    if texto == original:
        print("js/main.js já estava com as URLs configuradas.")
        return False

    MAIN_JS.write_text(texto, encoding="utf-8")
    print("js/main.js atualizado com as URLs reais.")
    return True


def garantir_commit(mensagem):
    if not (ROOT / ".git").exists():
        executar(["git", "init", "-b", "main"])
        print("Repositório Git inicializado.")
    executar(["git", "add", "."], silencioso=True)
    status = executar(["git", "status", "--porcelain"], silencioso=True).stdout.strip()
    if status:
        executar(["git", "commit", "-m", mensagem], silencioso=True)
        print("Commit criado com as alterações.")
    else:
        print("Nenhuma alteração para commitar.")


def publicar(owner, repo, criar_pages):
    url_repo = f"https://github.com/{owner}/{repo}.git"

    existe = executar(["gh", "repo", "view", f"{owner}/{repo}"], verificar=False, silencioso=True)
    if existe.returncode == 0:
        print(f"Repositório {owner}/{repo} já existe — usando o existente.")
        remotos = executar(["git", "remote"], silencioso=True).stdout.split()
        if "origin" in remotos:
            executar(["git", "remote", "set-url", "origin", url_repo], silencioso=True)
        else:
            executar(["git", "remote", "add", "origin", url_repo], silencioso=True)
        executar(["git", "push", "-u", "origin", "main"])
    else:
        print(f"Criando repositório público {owner}/{repo}...")
        executar([
            "gh", "repo", "create", f"{owner}/{repo}",
            "--public", "--source=.", "--remote=origin", "--push",
        ])

    if criar_pages:
        print("Ativando GitHub Pages (branch main, raiz)...")
        correpo = executar(["gh", "api", f"/repos/{owner}/{repo}/pages"], verificar=False, silencioso=True)
        if correpo.returncode == 0:
            print("GitHub Pages já estava ativado.")
        else:
            payload = json.dumps({"source": {"branch": "main", "path": "/"}})
            ativou = executar(
                ["gh", "api", "--method", "POST", f"/repos/{owner}/{repo}/pages", "--input", "-"],
                entrada=payload,
                verificar=False,
                silencioso=True,
            )
            if ativou.returncode == 0:
                print("GitHub Pages ativado via API.")
            else:
                print(
                    "Não foi possível ativar via API. Ative manualmente:\n"
                    f"  https://github.com/{owner}/{repo}/settings/pages\n"
                    "  Source: Deploy from a branch → Branch: main → /(root) → Save"
                )

    print("\n====================================================")
    print(f"Site: https://{owner}.github.io/{repo}/")
    print("====================================================")
    print("\nPróximos passos:")
    print("1. Aguarde 1-2 minutos e abra a URL acima.")
    print("2. Teste o cadastro: aceite → modal → link do grupo.")
    print("3. Confira se a linha chegou em Cadastros_Aceite e apague o teste.")
    print("4. Confira o certificado e os PDFs.")


def main():
    parser = argparse.ArgumentParser(
        description="Publica o VIS SPHURA no GitHub Pages e configura as URLs do projeto."
    )
    parser.add_argument("--apps-script-url", default="", help="URL /exec do Google Apps Script")
    parser.add_argument("--whatsapp-url", default="", help="Link de convite do grupo/comunidade")
    parser.add_argument("--repo", default="vis-sphura", help="Nome do repositório (padrão: vis-sphura)")
    parser.add_argument("--owner", default="", help="Dono do repositório (padrão: usuário autenticado)")
    parser.add_argument("--yes", action="store_true", help="Não pedir confirmação")
    parser.add_argument("--no-pages", action="store_true", help="Não ativar o GitHub Pages via API")
    args = parser.parse_args()

    if shutil.which("gh") is None:
        raise SystemExit("ERRO: GitHub CLI (gh) não encontrado. Instale e rode: gh auth login")

    auth = executar(["gh", "auth", "status"], verificar=False, silencioso=True)
    if auth.returncode != 0:
        raise SystemExit("ERRO: GitHub não autenticado. Rode: gh auth login")

    validar_urls(args.apps_script_url, args.whatsapp_url)

    owner = args.owner or executar(
        ["gh", "api", "user", "--jq", ".login"], silencioso=True
    ).stdout.strip()
    if not owner:
        raise SystemExit("ERRO: não foi possível descobrir seu usuário do GitHub. Use --owner.")

    alterou = atualizar_main_js(args.apps_script_url, args.whatsapp_url)
    mensagem = (
        "VIS SPHURA: configura URLs de producao"
        if alterou
        else "VIS SPHURA: atualizacao antes da publicacao"
    )
    garantir_commit(mensagem)

    print(f"\nSerá publicado em: https://github.com/{owner}/{args.repo}")
    print(f"Site final: https://{owner}.github.io/{args.repo}/\n")
    if not args.yes:
        resposta = input("Confirmar publicação? [s/N] ").strip().lower()
        if resposta not in ("s", "sim", "y", "yes"):
            print("Publicação cancelada pelo usuário.")
            return

    publicar(owner, args.repo, not args.no_pages)


if __name__ == "__main__":
    main()
