"""Configura URLs, faz commit e push para o fluxo Vercel.

Diferente de tools/deploy.py, este NÃO mexe no GitHub Pages: o Vercel já
faz deploy automático a cada push na branch main.

Uso:
    python tools/deploy_vercel.py ^
      --apps-script-url "https://script.google.com/macros/s/SEU_ID/exec" ^
      --whatsapp-url "https://chat.whatsapp.com/SEU_CONVITE"

Depois, valide com:
    python tools/validar_publicacao.py --url "https://SEU_PROJETO.vercel.app" --browser

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from deploy import (  # noqa: E402
    BRANCH,
    ROOT,
    atualizar_urls,
    carregar_config,
    fazer_commit,
    garantir_remote,
    validar_estrutura_local,
)


def push():
    print("[4] Enviando para o GitHub (o Vercel vai redeployar automaticamente)...")
    proc = subprocess.run(
        ["git", "push", "origin", BRANCH], cwd=str(ROOT), text=True, capture_output=True
    )
    if proc.stdout:
        print(proc.stdout.rstrip())
    if proc.returncode != 0:
        print(proc.stderr.rstrip(), file=sys.stderr)
        raise SystemExit("ERRO: não foi possível fazer o push.")
    print("[4] Push concluído.")


def main():
    parser = argparse.ArgumentParser(description="Deploy VIS SPHURA via Vercel (push -> auto deploy).")
    parser.add_argument("--apps-script-url", default="", help="URL /exec do Apps Script")
    parser.add_argument("--whatsapp-url", default="", help="Link de convite da Comunidade")
    parser.add_argument("--config", default="deploy_config.json", help="Arquivo local de configuração")
    parser.add_argument("--yes", action="store_true", help="Não pede confirmação")
    args = parser.parse_args()

    validar_estrutura_local()
    config = carregar_config(args.config)
    apps_url = args.apps_script_url or str(config.get("apps_script_url", "")).strip()
    whats_url = args.whatsapp_url or str(config.get("whatsapp_url", "")).strip()
    if not apps_url or not whats_url:
        print("AVISO: URLs não preenchidas — mudanças serão enviadas em modo demonstração.")

    alterou = atualizar_urls(apps_url, whats_url)
    mensagem = "VIS SPHURA: configura URLs de producao (Vercel)" if alterou else "VIS SPHURA: ajustes para deploy Vercel"
    fazer_commit(mensagem)
    garantir_remote()

    print("\nResumo:")
    print("  Branch:     main")
    print("  Destino:    https://github.com/Rosceliomaster/vissphura.git")
    print("  Publicação: automática pelo Vercel a cada push\n")
    if not args.yes:
        resposta = input("Confirmar commit e push? [s/N] ").strip().lower()
        if resposta not in ("s", "sim", "y", "yes"):
            print("Operação cancelada.")
            return

    push()
    print("\nAguarde o deploy do Vercel e valide com:")
    print('  python tools/validar_publicacao.py --url "https://SEU_PROJETO.vercel.app" --browser')


if __name__ == "__main__":
    main()
