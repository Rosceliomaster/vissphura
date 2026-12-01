"""Orquestrador: configura domínios na Vercel e valida o site publicado.

Uso (a partir de qualquer diretório, desde que o Python encontre este arquivo):
    python tools\rodar_dominios.py

Aplicar as alterações e validar:
    python tools\rodar_dominios.py --yes --validar

O token da Vercel é solicitado de forma segura (sem aparecer na tela) ou lido
da variável de ambiente VERCEL_TOKEN. Nunca é salvo em arquivo nem exibido.

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
"""

import argparse
import getpass
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIGURAR = ROOT / "tools" / "configurar_dominios_vercel.py"
VALIDAR = ROOT / "tools" / "validar_publicacao.py"
TOKEN_URL = "https://vercel.com/account/tokens"
PAINEL_URL = "https://vercel.com/dashboard"

PLACEHOLDERS = {
    "seu_token_aqui", "your_token_here", "cole_o_token_real_aqui",
    "coloque_seu_token", "token", "xxx", "abc123",
}


def executar(script, argumentos, ambiente):
    if not script.is_file():
        raise SystemExit("ERRO: script não encontrado: " + str(script))
    print("\n>>> " + " ".join([sys.executable, script.name] + argumentos))
    resultado = subprocess.run(
        [sys.executable, str(script)] + argumentos,
        cwd=str(ROOT),
        env=ambiente,
    )
    return resultado.returncode


def main():
    parser = argparse.ArgumentParser(
        description="Configura domínios do VIS SPHURA na Vercel e valida o site."
    )
    parser.add_argument("--yes", action="store_true", help="Aplica as alterações (padrão: simulação)")
    parser.add_argument("--validar", action="store_true", help="Roda a validação em vissphura.com.br")
    parser.add_argument("--abrir-painel", action="store_true", help="Abre o painel da Vercel no navegador")
    args = parser.parse_args()

    print("=== VIS SPHURA — domínios na Vercel ===")
    print("Pasta do projeto:", ROOT)
    print("Modo:", "APLICAÇÃO" if args.yes else "SIMULAÇÃO")

    token = os.environ.get("VERCEL_TOKEN", "").strip()
    if not token:
        print("\nSe ainda não tem um token, crie em:", TOKEN_URL)
        print("Escopo: Full Account (ou Projects + Domains com escrita).")
        token = getpass.getpass("Cole o token da Vercel (não aparece na tela): ").strip()

    if not token:
        raise SystemExit("ERRO: token vazio.")
    if token.lower() in PLACEHOLDERS:
        raise SystemExit(
            'ERRO: você usou texto de exemplo como token. Rode novamente e cole o token real.'
        )

    ambiente = os.environ.copy()
    ambiente["VERCEL_TOKEN"] = token

    codigo = executar(CONFIGURAR, ["--yes"] if args.yes else [], ambiente)
    if codigo != 0:
        print("\nA configuração falhou. Confira o escopo do token e tente novamente.")

    if args.validar:
        executar(VALIDAR, ["--url", "https://vissphura.com.br", "--browser"], ambiente)

    if args.abrir_painel:
        import webbrowser
        webbrowser.open(PAINEL_URL)

    print("\n=== Concluído ===")
    if not args.yes:
        print("Foi uma simulação. Para aplicar: python tools\\rodar_dominios.py --yes --validar")
    print("Para conferir manualmente:", PAINEL_URL)


if __name__ == "__main__":
    main()
