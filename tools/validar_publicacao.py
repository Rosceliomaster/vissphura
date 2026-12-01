"""Valida o site VIS SPHURA já publicado (Vercel ou GitHub Pages).

Uso:
    python tools/validar_publicacao.py --url "https://SEU_USUARIO.github.io/vis-sphura/"

Opções:
    --browser        usa Playwright (se instalado) para checar páginas e logo
    --enviar-teste   lembra que a inscrição deve ser testada no Google Forms

A inscrição oficial acontece no Google Forms. O script apenas lê as páginas,
verifica o iframe e os links — nunca grava dados.

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
"""

import argparse
import re
import sys
import time
import urllib.error
import urllib.request
from urllib.parse import urljoin

PAGINAS = [
    "index.html",
    "como-funciona.html",
    "premiacoes.html",
    "cadastro.html",
    "patrocinadores.html",
    "corrida.html",
    "diagnostico.html",
    "css/diagnostico.css",
    "js/diagnostico.js",
    "regulamento.html",
    "midia-kit.html",
    "regulamento.pdf",
    "midia-kit.pdf",
    "assets/logo-vis-sphura.png",
    "assets/favicon.svg",
    "css/style.css",
    "css/documentos.css",
    "js/main.js",
    "google-apps-script/Codigo.gs",
]

TITULO_ESPERADO = {
    "index.html": "VIS SPHURA",
    "como-funciona.html": "Como Funciona",
    "premiacoes.html": "Premiações",
    "cadastro.html": "Inscrição Oficial",
    "patrocinadores.html": "Patrocinadores",
    "corrida.html": "Vis a Vis",
    "diagnostico.html": "Diagnóstico de Forja",
    "regulamento.html": "Regulamento",
    "midia-kit.html": "Mídia Kit",
}


def buscar(url, timeout=15, tentativas=3):
    """GET com novas tentativas; devolve (status, tipo, tamanho, corpo)."""
    for tentativa in range(tentativas):
        req = urllib.request.Request(url, headers={"User-Agent": "VisSphura-Validador/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                corpo = resp.read()
                return resp.getcode(), resp.headers.get("Content-Type", ""), str(len(corpo)), corpo
        except Exception:
            if tentativa + 1 < tentativas:
                time.sleep(0.5)
    return 0, "", "", b""


def validar_http(base):
    falhas = []
    print("\n[1] Arquivos publicados")
    for caminho in PAGINAS:
        status, tipo, tamanho, _ = buscar(urljoin(base, caminho))
        ok = status == 200
        print(f"  {'OK ' if ok else 'FALHA'} {caminho:<38} HTTP {status}  {tamanho} bytes")
        if not ok:
            falhas.append(caminho)

    print("\n[2] Conteúdo crítico")
    status, _, _, corpo = buscar(urljoin(base, "js/main.js"))
    if status == 200:
        js = corpo.decode("utf-8", errors="replace")
        for trecho, descricao in (
            ("const GOOGLE_FORMS_URL = 'https://forms.gle/", "link do Google Forms configurado"),
            ("const WHATSAPP_GROUP_URL = 'https://chat.whatsapp.com/", "link da Comunidade configurado"),
            ("const WHATSAPP_CORRIDA_URL = 'https://chat.whatsapp.com/", "link do grupo de corrida configurado"),
            ("const WHATSAPP_FORJA_URL = 'https://chat.whatsapp.com/", "link do grupo da Forja configurado"),
        ):
            ok = trecho in js
            print(f"  {'OK ' if ok else 'FALHA'} {descricao}")
            if not ok:
                falhas.append(descricao)

    status, _, _, corpo = buscar(urljoin(base, "index.html"))
    if status == 200:
        html = corpo.decode("utf-8", errors="replace")
        for trecho, descricao in (
            ("Criação e Copyright ©", "crédito de autoria no rodapé"),
            ("Uracan Marketing Multimídia", "nome da autora no rodapé"),
            ('class="sponsor-bar"', "faixa fixa de patrocínios"),
            ("assets/logo-vis-sphura.png", "logotipo referenciado"),
        ):
            ok = trecho in html
            print(f"  {'OK ' if ok else 'FALHA'} {descricao}")
            if not ok:
                falhas.append(descricao)

    return falhas


def validar_navegador(base, enviar_teste):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("\n[3] Navegador: Playwright não instalado — etapa ignorada.")
        return []

    falhas = []
    print("\n[3] Navegador")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        page = browser.new_page()
        for pagina, titulo in TITULO_ESPERADO.items():
            page.goto(urljoin(base, pagina), wait_until="load")
            ok = titulo in page.title()
            print(f"  {'OK ' if ok else 'FALHA'} {pagina:<28} título: {page.title()}")
            if not ok:
                falhas.append(pagina)

        page.goto(urljoin(base, "index.html"), wait_until="load")
        w = page.evaluate("() => document.querySelector('img.brand__logo').naturalWidth")
        print(f"  {'OK ' if w > 0 else 'FALHA'} logotipo carregou ({w}px)")
        if w <= 0:
            falhas.append("logotipo não carregou")

        # Inscrição oficial: Google Forms embutido + link da Comunidade.
        page.goto(urljoin(base, "cadastro.html"), wait_until="load")
        iframe_src = page.locator("iframe").first.get_attribute("src") or ""
        ok = "docs.google.com/forms" in iframe_src and "embedded=true" in iframe_src
        print(f"  {'OK ' if ok else 'FALHA'} formulário Google Forms embutido")
        if not ok:
            falhas.append("formulário Google Forms não embutido")

        links_forms = page.evaluate(
            "() => Array.from(document.querySelectorAll('[data-forms-link]')).map(a => a.href)"
        )
        ok = any("forms.gle/" in link for link in links_forms)
        print(f"  {'OK ' if ok else 'FALHA'} botões apontam para o Forms")
        if not ok:
            falhas.append("botões de inscrição não apontam para o Forms")

        links_grupo = page.evaluate(
            "() => Array.from(document.querySelectorAll('[data-grupo-link]')).map(a => a.href)"
        )
        ok = any("chat.whatsapp.com/" in link for link in links_grupo)
        print(f"  {'OK ' if ok else 'FALHA'} botão da Comunidade configurado")
        if not ok:
            falhas.append("link da Comunidade não configurado")

        page.goto(urljoin(base, "corrida.html"), wait_until="load")
        links_corrida = page.evaluate(
            "() => Array.from(document.querySelectorAll('[data-grupo-corrida-link]')).map(a => a.href)"
        )
        ok = any("chat.whatsapp.com/" in link for link in links_corrida)
        print(f"  {'OK ' if ok else 'FALHA'} botão do grupo de corrida configurado")
        if not ok:
            falhas.append("link do grupo de corrida não configurado")

        page.goto(urljoin(base, "diagnostico.html"), wait_until="load")
        links_forja = page.evaluate(
            "() => Array.from(document.querySelectorAll('[data-grupo-forja-link]')).map(a => a.href)"
        )
        ok = any("chat.whatsapp.com/" in link for link in links_forja)
        print(f"  {'OK ' if ok else 'FALHA'} botão do grupo da Forja configurado")
        if not ok:
            falhas.append("link do grupo da Forja não configurado")

        if enviar_teste:
            print("\n  Inscrição agora acontece no Google Forms — preencha manualmente no navegador para testar.")

        browser.close()
    return falhas


def main():
    parser = argparse.ArgumentParser(description="Valida a publicação do VIS SPHURA no ar.")
    parser.add_argument("--url", required=True, help="URL base do site publicado")
    parser.add_argument("--browser", action="store_true", help="roda checagens com Playwright")
    parser.add_argument("--enviar-teste", action="store_true", help="envia um cadastro real de teste")
    args = parser.parse_args()

    base = args.url.rstrip("/") + "/"
    print(f"Validando: {base}")

    falhas = validar_http(base)
    if args.browser:
        falhas += validar_navegador(base, args.enviar_teste)

    print("\n====================================================")
    if falhas:
        print(f"RESULTADO: {len(falhas)} problema(s) encontrado(s):")
        for item in falhas:
            print(f"  - {item}")
        sys.exit(1)
    print("RESULTADO: site publicado e consistente.")
    print("====================================================")
    print("\nChecklist manual pendente:")
    print("  [ ] Fazer uma inscrição de teste no Google Forms e conferir a resposta")
    print("  [ ] Testar o botão do grupo e conferir o convite da Comunidade")
    print("  [ ] Emitir/visualizar o certificado e baixar os dois PDFs")
    print("  [ ] Conferir uma resposta de teste no Google Forms e apagá-la depois")
    print("  [ ] Divulgar a abertura da turma")


if __name__ == "__main__":
    main()
