"""Adiciona e verifica domínios no projeto Vercel do VIS SPHURA via REST API.

Pré-requisito: um Access Token da Vercel, informado pela variável de ambiente
VERCEL_TOKEN (nunca escreva o token em arquivos do repositório).

Uso (dry-run, não altera nada):
    python tools/configurar_dominios_vercel.py

Aplicar as alterações:
    python tools/configurar_dominios_vercel.py --yes

Opções:
    --project vissphura       Nome/ID do projeto na Vercel
    --team-id ID              ID do time (opcional)
    --slug SLUG               Slug do time (opcional)

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
"""

import argparse
import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

API = "https://api.vercel.com"
DOMINIOS = ["vissphura.com.br", "vissphura.com"]
REDIRECIONAMENTOS = {
    "vissphura.com": "vissphura.com.br",
    "www.vissphura.com": "vissphura.com.br",
}
PRINCIPAL = "vissphura.com.br"


def api(token, method, caminho, corpo=None, params=None):
    url = API + caminho
    if params:
        url += "?" + urlencode({k: v for k, v in params.items() if v})
    dados = json.dumps(corpo).encode("utf-8") if corpo is not None else None
    req = Request(
        url,
        data=dados,
        method=method,
        headers={
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json",
            "User-Agent": "VisSphura-Domains/1.0",
        },
    )
    try:
        with urlopen(req, timeout=30) as resp:
            texto = resp.read().decode("utf-8", errors="replace")
            return resp.status, json.loads(texto) if texto else {}
    except HTTPError as exc:
        texto = exc.read().decode("utf-8", errors="replace")
        try:
            detalhe = json.loads(texto)
        except json.JSONDecodeError:
            detalhe = {"erro": texto[:300]}
        return exc.code, detalhe
    except URLError as exc:
        return 0, {"erro": str(exc.reason)}


def mensagem_erro(status, dados):
    if status == 401:
        return "Token inválido ou expirado (VERCEL_TOKEN)."
    if status == 403:
        return (
            "Sem permissão: crie o token com escopo de Projects e Domains "
            "(ou 'Full Account') em Vercel -> Settings -> Tokens."
        )
    if status == 404:
        return "Projeto ou domínio não encontrado na Vercel."
    if status == 429:
        return "Muitas requisições — aguarde e tente de novo."
    return str(dados.get("error") or dados.get("erro") or dados)


def main():
    parser = argparse.ArgumentParser(description="Configura domínios do VIS SPHURA na Vercel.")
    parser.add_argument("--yes", action="store_true", help="Aplica as alterações (padrão: simulação)")
    parser.add_argument("--project", default="vissphura", help="Nome/ID do projeto")
    parser.add_argument("--team-id", default="", help="ID do time na Vercel")
    parser.add_argument("--slug", default="", help="Slug do time na Vercel")
    args = parser.parse_args()

    token = os.environ.get("VERCEL_TOKEN", "").strip()
    if not token:
        raise SystemExit(
            "ERRO: defina VERCEL_TOKEN no ambiente antes de rodar.\n"
            "  PowerShell: $env:VERCEL_TOKEN = '<token real da Vercel>'"
        )
    if token.lower() in {
        "seu_token_aqui", "your_token_here", "coloque_seu_token",
        "seu-token", "token", "xxx", "abc123",
    }:
        raise SystemExit(
            'ERRO: você usou o texto literal de exemplo como token.\n'
            'Substitua por um token real: Vercel -> Settings -> Tokens -> Create Token.\n'
            'Dê escopo de Projects e Domains (ou Full Account) e nunca cole o token neste repositório.'
        )

    params = {"teamId": args.team_id, "slug": args.slug}
    projeto = args.project
    base = "/v9/projects/" + projeto + "/domains"

    print("Projeto Vercel:", projeto)
    print("Modo:", "APLICAÇÃO" if args.yes else "SIMULAÇÃO (use --yes para aplicar)")
    print("")

    status, dados = api(token, "GET", base, params=params)
    if status != 200:
        raise SystemExit("ERRO ao listar domínios: " + mensagem_erro(status, dados))

    atuais = {d.get("name"): d for d in (dados.get("domains") or [])}
    print("Domínios atuais:", ", ".join(sorted(atuais)) or "(nenhum)")

    if not args.yes:
        print("\nO que seria feito:")
        for dominio in DOMINIOS:
            acao = "já existe" if dominio in atuais else "adicionar"
            print("  -", acao + ":", dominio)
        for dominio, destino in REDIRECIONAMENTOS.items():
            if dominio in atuais:
                print("  - redirecionar:", dominio, "->", destino, "(301)")
        print("\nPara aplicar: python tools/configurar_dominios_vercel.py --yes")
        return

    # 1. Adicionar domínios que ainda não estão no projeto.
    for dominio in DOMINIOS:
        if dominio in atuais:
            print("OK   já cadastrado:", dominio)
            continue
        status, resp = api(token, "POST", "/v10/projects/" + projeto + "/domains",
                           {"name": dominio}, params=params)
        if status in (200, 201):
            print("OK   adicionado:", dominio)
            atuais[dominio] = resp
        else:
            print("FALHA ao adicionar", dominio + ":", mensagem_erro(status, resp))

    # 2. Verificar domínios adicionados.
    for dominio in DOMINIOS:
        status, resp = api(token, "POST", base + "/" + dominio + "/verify", params=params)
        if status in (200, 201):
            verificado = bool(resp.get("verified"))
            print(("OK   verificado: " if verificado else "AGUARDANDO verificação: ") + dominio)
            if not verificado:
                for challenge in resp.get("verification") or []:
                    print("      ", challenge.get("type"), challenge.get("domain"),
                          "=", challenge.get("value"))
        else:
            print("FALHA ao verificar", dominio + ":", mensagem_erro(status, resp))

    # 3. Redirecionar domínios secundários para o principal.
    for dominio, destino in REDIRECIONAMENTOS.items():
        if dominio not in atuais:
            continue
        status, resp = api(
            token, "PATCH", base + "/" + dominio,
            {"redirect": destino, "redirectStatusCode": 301}, params=params,
        )
        if status == 200:
            print("OK   redirecionamento:", dominio, "->", destino, "(301)")
        else:
            print("FALHA ao redirecionar", dominio + ":", mensagem_erro(status, resp))

    # 4. Relatório final.
    status, dados = api(token, "GET", base, params=params)
    print("\n=== Situação final ===")
    if status == 200:
        for d in sorted(dados.get("domains") or [], key=lambda x: x.get("name", "")):
            print("  {:<24} verificada={:<5} redireciona={}".format(
                d.get("name", ""), str(d.get("verified")), d.get("redirect") or "—"
            ))
    print("\nSite principal:", "https://" + PRINCIPAL)
    print("Se algum domínio ficou 'verificada=False', aguarde a propagação DNS e rode:")
    print("  python tools/configurar_dominios_vercel.py --yes")


if __name__ == "__main__":
    main()
