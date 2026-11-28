"""Configura URLs, faz commit e push para o fluxo Vercel.

Diferente de tools/deploy.py, este NÃO mexe no GitHub Pages: o Vercel já
faz deploy automático a cada push na branch main.

Uso:
    python tools/deploy_vercel.py ^
      --forms-url "https://forms.gle/SEU_FORMULARIO" ^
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
    parser.add_argument("--forms-url", default="", help="Link do Google Forms oficial")
    parser.add_argument("--forms-corrida-url", default="", help="Link do Forms da frente de corrida")
    parser.add_argument("--whatsapp-url", default="", help="Link da Comunidade de treino")
    parser.add_argument("--whatsapp-corrida-url", default="", help="Link do grupo Vis a Vis Corrida")
    parser.add_argument("--config", default="deploy_config.json", help="Arquivo local de configuração")
    parser.add_argument("--yes", action="store_true", help="Não pede confirmação")
    args = parser.parse_args()

    validar_estrutura_local()
    config = carregar_config(args.config)
    urls_config = {
        "GOOGLE_FORMS_URL": args.forms_url or str(config.get("forms_url", "")).strip(),
        "GOOGLE_FORMS_CORRIDA_URL": args.forms_corrida_url or str(config.get("forms_corrida_url", "")).strip(),
        "WHATSAPP_GROUP_URL": args.whatsapp_url or str(config.get("whatsapp_url", "")).strip(),
        "WHATSAPP_CORRIDA_URL": args.whatsapp_corrida_url or str(config.get("whatsapp_corrida_url", "")).strip(),
    }
    if not any(urls_config.values()):
        print("AVISO: URLs não preenchidas — mantendo as configurações atuais.")

    alterou = atualizar_urls(urls_config)
    mensagem = "VIS SPHURA: configura inscricao via Forms e grupo (Vercel)" if alterou else "VIS SPHURA: ajustes para deploy Vercel"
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
