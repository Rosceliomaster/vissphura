"""Script independente para testar o endpoint /exec do Google Apps Script do VIS SPHURA.

Uso:
    python3 tests/test_apps_script_vis_sphura.py --url "https://script.google.com/macros/s/SEU_ID/exec"

Atenção: os envios gravam linhas reais na aba Cadastros_Aceite.
Apague as linhas de teste (Teste Vis Sphura...) antes de abrir o piloto ao público.
"""

import argparse
import json
import sys
import time
import urllib.error
import urllib.request


CASOS_DE_TESTE = [
    {
        "nome_teste": "Cadastro válido completo (Iniciante)",
        "payload": {
            "nome_completo": "Teste Vis Sphura Um",
            "whatsapp": "(11) 98765-4321",
            "cidade_uf": "Guarulhos - SP",
            "nivel_inicial": "Iniciante",
            "aceite_regras": "SIM",
        },
        "espera_sucesso": True,
    },
    {
        "nome_teste": "Cadastro válido completo (Intermediário)",
        "payload": {
            "nome_completo": "Teste Vis Sphura Dois",
            "whatsapp": "(11) 91234-5678",
            "cidade_uf": "São Paulo - SP",
            "nivel_inicial": "Intermediário",
            "aceite_regras": True,
        },
        "espera_sucesso": True,
    },
    {
        "nome_teste": "Cadastro sem aceite de regras (deve falhar)",
        "payload": {
            "nome_completo": "Teste Sem Aceite",
            "whatsapp": "(11) 99999-0000",
            "cidade_uf": "Guarulhos - SP",
            "nivel_inicial": "Iniciante",
            "aceite_regras": "NAO",
        },
        "espera_sucesso": False,
    },
]


def validar_url_exec(url: str) -> bool:
    url_limpa = url.strip()
    return (
        (url_limpa.startswith("https://script.google.com/macros/s/") or url_limpa.startswith("http://"))
        and "/exec" in url_limpa
    )


def enviar_requisicao(url: str, payload: dict, timeout: int = 20) -> tuple[int, str]:
    corpo_bytes = json.dumps(payload).encode("utf-8")
    requisicao = urllib.request.Request(
        url=url,
        data=corpo_bytes,
        headers={
            "Content-Type": "text/plain;charset=utf-8",
            "User-Agent": "VisSphura-Tester/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(requisicao, timeout=timeout) as resposta:
        return resposta.getcode(), resposta.read().decode("utf-8", errors="replace")


def interpretar_resposta(texto: str) -> dict | None:
    try:
        dados = json.loads(texto)
        return dados if isinstance(dados, dict) else None
    except json.JSONDecodeError:
        return None


def executar_testes(url: str, delay: float = 1.0) -> bool:
    if not validar_url_exec(url):
        print("[AVISO] A URL informada não parece ser um endpoint '/exec' válido do Google Apps Script.")

    print(f"\nIniciando testes no endpoint:\n{url}\n")
    todos_ok = True

    for indice, caso in enumerate(CASOS_DE_TESTE, start=1):
        nome_caso = caso["nome_teste"]
        payload = caso["payload"]
        espera_sucesso = caso["espera_sucesso"]

        print(f"[{indice}/{len(CASOS_DE_TESTE)}] {nome_caso}")
        try:
            status_code, corpo_texto = enviar_requisicao(url, payload)
            json_resp = interpretar_resposta(corpo_texto)

            print(f"   HTTP Status: {status_code}")
            if json_resp is not None:
                print(f"   JSON Retornado: {json.dumps(json_resp, ensure_ascii=False)}")
                ok_script = bool(json_resp.get("ok") is True)

                if espera_sucesso and ok_script:
                    print("   Resultado: APROVADO (sucesso esperado e confirmado).")
                elif not espera_sucesso and not ok_script:
                    print("   Resultado: APROVADO (falha esperada e bloqueada pelo script).")
                else:
                    print("   Resultado: ATENÇÃO (resposta JSON divergente do esperado).")
                    todos_ok = False
            else:
                print(f"   Resposta bruta (não-JSON): {corpo_texto[:300]}")
                if status_code in (200, 201, 302) and espera_sucesso:
                    print("   Resultado: PARCIAL (HTTP OK, mas resposta não veio em formato JSON).")
                else:
                    print("   Resultado: FALHA (não foi possível validar o retorno JSON).")
                    todos_ok = False

        except urllib.error.HTTPError as exc:
            print(f"   Resultado: FALHA (HTTPError {exc.code}: {exc.reason})")
            todos_ok = False
        except urllib.error.URLError as exc:
            print(f"   Resultado: FALHA (URLError: {exc.reason})")
            todos_ok = False
        except Exception as exc:
            print(f"   Resultado: FALHA (Erro inesperado: {exc})")
            todos_ok = False

        if indice < len(CASOS_DE_TESTE) and delay > 0:
            time.sleep(delay)

        print("-" * 55)

    return todos_ok


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Testa o envio de cadastros simulados para a URL /exec do VIS SPHURA."
    )
    parser.add_argument(
        "--url",
        required=True,
        help="URL pública (/exec) gerada na implantação do Google Apps Script.",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=1.0,
        help="Intervalo em segundos entre os envios de teste (padrão: 1.0).",
    )
    args = parser.parse_args()

    sucesso_geral = executar_testes(url=args.url, delay=args.delay)
    if sucesso_geral:
        print("\nResumo: Todos os cenários de teste passaram.")
        sys.exit(0)
    else:
        print("\nResumo: Um ou mais cenários falharam ou exigem revisão.")
        sys.exit(1)


if __name__ == "__main__":
    main()
