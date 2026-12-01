"""Verifica para onde cada domínio do VIS SPHURA está redirecionando.

Não precisa de token nem de bibliotecas externas:

    python tools/verificar_redirecionamentos.py

Esperado depois das configurações na Vercel:
    vissphura.com        -> https://vissphura.com.br/
    www.vissphura.com    -> https://vissphura.com.br/
    www.vissphura.com.br -> https://vissphura.com.br/ (opcional)
    vissphura.com.br     -> https://vissphura.com.br/

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
"""

from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

URLS = [
    "https://vissphura.com.br/",
    "https://www.vissphura.com.br/",
    "https://vissphura.com/",
    "https://www.vissphura.com/",
    "https://vissphura.vercel.app/",
]

PRINCIPAL = "https://vissphura.com.br/"


class ColetorDeRedirecionamentos(HTTPRedirectHandler):
    def __init__(self):
        self.passos = []

    def _registrar(self, req, code):
        self.passos.append((code, req.full_url))

    def http_error_301(self, req, fp, code, msg, headers):
        self._registrar(req, code)
        return super().http_error_301(req, fp, code, msg, headers)

    def http_error_302(self, req, fp, code, msg, headers):
        self._registrar(req, code)
        return super().http_error_302(req, fp, code, msg, headers)

    def http_error_307(self, req, fp, code, msg, headers):
        self._registrar(req, code)
        return super().http_error_307(req, fp, code, msg, headers)

    def http_error_308(self, req, fp, code, msg, headers):
        self._registrar(req, code)
        return super().http_error_308(req, fp, code, msg, headers)


def verificar(url):
    coletor = ColetorDeRedirecionamentos()
    opener = build_opener(coletor)
    try:
        with opener.open(Request(url, method="HEAD"), timeout=20) as resposta:
            final = resposta.geturl()
            status = resposta.status
    except (HTTPError, URLError) as exc:
        return status if isinstance(exc.code, int) else 0, url, [], str(exc.reason)

    return status, final, coletor.passos, None


def main():
    print("=== Cadeia de redirecionamentos — VIS SPHURA ===\n")
    for url in URLS:
        status, final, passos, erro = verificar(url)
        print("ENTRADA:", url)
        for code, destino in passos:
            print("   {} -> {}".format(code, destino))
        if erro:
            print("   ERRO:", erro)
        else:
            print("   FINAL: {} {} -> {}".format(status, final,
                  "OK" if final == PRINCIPAL or url == PRINCIPAL or url.startswith("https://vissphura.vercel.app") else "PENDENTE"))
        print()

    print("Principal esperado:", PRINCIPAL)


if __name__ == "__main__":
    main()
