"""Valida o site VIS SPHURA já publicado no GitHub Pages.

Uso:
    python tools/validar_publicacao.py --url "https://SEU_USUARIO.github.io/vis-sphura/"

Opções:
    --browser        usa Playwright (se instalado) para checar páginas e logo
    --enviar-teste   envia UM cadastro de teste real (grava linha na planilha!)

Por padrão não envia nada para a planilha: apenas lê páginas e valida o formulário
sem aceite. O envio real só acontece com --enviar-teste.

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
"""

import argparse
import re
import sys
import urllib.error
import urllib.request
from urllib.parse import urljoin

PAGINAS = [
    "index.html",
    "como-funciona.html",
    "premiacoes.html",
    "cadastro.html",
    "patrocinadores.html",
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
    "cadastro.html": "Cadastro",
    "patrocinadores.html": "Patrocinadores",
    "regulamento.html": "Regulamento",
    "midia-kit.html": "Mídia Kit",
}


def buscar(url, timeout=15):
    """GET simples; devolve (status, tipo, tamanho, corpo)."""
    req = urllib.request.Request(url, headers={"User-Agent": "VisSphura-Validador/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            corpo = resp.read()
            return resp.getcode(), resp.headers.get("Content-Type", ""), str(len(corpo)), corpo
    except Exception as exc:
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
            ("COLE_AQUI_A_URL_DO_APP_DA_WEB_EXEC", "URL do Apps Script ainda é placeholder"),
            ("COLE_AQUI_O_LINK_DO_GRUPO_WHATSAPP", "Link do grupo ainda é placeholder"),
        ):
            if trecho in js:
                falhas.append(descricao)
                print(f"  FALHA {descricao}")
            else:
                print(f"  OK    {descricao} -> configurado")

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

        # Validação sem aceite: não grava nada na planilha.
        page.goto(urljoin(base, "cadastro.html"), wait_until="load")
        page.fill("#nomeCompleto", "Validacao Sem Aceite")
        page.fill("#whatsapp", "11980027861")
        page.fill("#cidadeUf", "Sao Paulo/SP")
        page.select_option("#nivelInicial", "Iniciante")
        page.evaluate("() => { document.getElementById('formCadastro').requestSubmit(); }")
        page.wait_for_timeout(300)
        erro = page.locator("#err-aceite").inner_text()
        aberto = page.evaluate("() => document.getElementById('modalSucesso').classList.contains('is-open')")
        ok = "É preciso aceitar" in erro and not aberto
        print(f"  {'OK ' if ok else 'FALHA'} cadastro sem aceite foi bloqueado")
        if not ok:
            falhas.append("aceite obrigatório não bloqueou")

        if enviar_teste:
            print("\n  ATENÇÃO: --enviar-teste ativo — será gravada uma linha real na planilha.")
            page.locator("#aceiteRegras").check()
            page.fill("#nomeCompleto", "TESTE PUBLICACAO VIS SPHURA")
            page.evaluate("() => { document.getElementById('formCadastro').requestSubmit(); }")
            page.wait_for_timeout(600)
            aberto = page.evaluate("() => document.getElementById('modalSucesso').classList.contains('is-open')")
            botao = page.locator("#btnGrupo").inner_text()
            print(f"  {'OK ' if aberto else 'FALHA'} modal apareceu | botão: {botao}")
            if not aberto:
                falhas.append("modal de confirmação não apareceu")
            print("  >>> Apague a linha 'TESTE PUBLICACAO VIS SPHURA' de Cadastros_Aceite.")

        browser.close()
    return falhas


def main():
    parser = argparse.ArgumentParser(description="Valida a publicação do VIS SPHURA no GitHub Pages.")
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
    print("  [ ] Abrir o cadastro real e confirmar a linha em Cadastros_Aceite")
    print("  [ ] Testar o botão do grupo e conferir o convite da Comunidade")
    print("  [ ] Emitir/visualizar o certificado e baixar os dois PDFs")
    print("  [ ] Apagar linhas de teste da planilha")
    print("  [ ] Divulgar a abertura da turma")


if __name__ == "__main__":
    main()
