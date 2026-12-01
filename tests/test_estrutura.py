"""Testes estruturais e de conteúdo do site VIS SPHURA.

Executar: python3 -m unittest discover -s tests -v
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HTML_FILES = [
    "index.html",
    "como-funciona.html",
    "premiacoes.html",
    "cadastro.html",
    "patrocinadores.html",
    "corrida.html",
    "diagnostico.html",
    "regulamento.html",
    "midia-kit.html",
]
ARQUIVOS_OBRIGATORIOS = HTML_FILES + [
    "CHECKLIST_PUBLICACAO.md",
    "DOMINIOS.md",
    "DIVULGACAO_TREINO.md",
    "deploy.py",
    "deploy_config.example.json",
    "vercel.json",
    "css/style.css",
    "css/documentos.css",
    "js/main.js",
    "assets/favicon.svg",
    "assets/logo-vis-sphura.png",
    "google-apps-script/Codigo.gs",
    "tools/gerar_pdfs.py",
    "tools/publicar_github.py",
    "tools/deploy.py",
    "tools/deploy_vercel.py",
    "tools/configurar_dominios_vercel.py",
    "tools/rodar_dominios.py",
    "tools/verificar_redirecionamentos.py",
    "tools/gerar_pacote_deploy.py",
    "tools/validar_publicacao.py",
    "regulamento.pdf",
    "midia-kit.pdf",
    "README.md",
]


def ler(caminho):
    return (ROOT / caminho).read_text(encoding="utf-8")


def blocos(html, padrao):
    return re.findall(padrao, html, flags=re.DOTALL | re.IGNORECASE)


class TestEstrutura(unittest.TestCase):
    def test_arquivos_obrigatorios_existem(self):
        for caminho in ARQUIVOS_OBRIGATORIOS:
            with self.subTest(arquivo=caminho):
                arquivo = ROOT / caminho
                self.assertTrue(arquivo.is_file(), f"Arquivo ausente: {caminho}")
                self.assertGreater(arquivo.stat().st_size, 0, f"Arquivo vazio: {caminho}")

    def test_paginas_tem_estrutura_base(self):
        for nome in HTML_FILES:
            with self.subTest(pagina=nome):
                html = ler(nome)
                self.assertIn("<!DOCTYPE html>", html)
                self.assertIn('lang="pt-BR"', html)
                self.assertIn('name="viewport"', html)
                self.assertIn('href="css/style.css"', html)
                self.assertIn('src="js/main.js"', html)
                self.assertIn('<header class="site-header"', html)
                self.assertIn('<footer class="site-footer"', html)
                self.assertIn('<aside class="sponsor-bar"', html)

    def test_credito_autoria_presente_em_todas_as_paginas(self):
        for nome in HTML_FILES:
            with self.subTest(pagina=nome):
                html = ler(nome)
                self.assertIn("Criação e Copyright ©", html)
                self.assertIn("Uracan Marketing Multimídia", html)
                self.assertIn("11 98002-7861", html)

    def test_uracan_nao_aparece_em_area_comercial(self):
        for nome in HTML_FILES:
            with self.subTest(pagina=nome):
                html = ler(nome)
                faixas = blocos(html, r'<aside class="sponsor-bar".*?</aside>')
                self.assertEqual(len(faixas), 1, "Faixa fixa de patrocínios não encontrada")
                self.assertNotIn("Uracan", faixas[0], "Uracan dentro da faixa comercial")
                self.assertIn("VIS SPHURA", faixas[0])

        patrocinadores = ler("patrocinadores.html")
        for card in blocos(patrocinadores, r'<article class="card sponsor-card.*?</article>'):
            self.assertNotIn("Uracan", card, "Uracan dentro de card de patrocinador")
        convite = blocos(patrocinadores, r'<section[^>]*id="seja-patrocinador".*?</section>')
        self.assertEqual(len(convite), 1)
        self.assertNotIn("Uracan", convite[0], "Uracan dentro do convite comercial")

    def test_inscricao_oficial_google_forms(self):
        html = ler("cadastro.html")
        self.assertIn("viewform?embedded=true", html)
        self.assertIn("1FAIpQLSf_VNkoCv-duEQnRtjkC_yMTygONzuIHUpkTv7BdZJFdqsrnQ", html)
        self.assertIn("data-forms-link", html)
        self.assertIn("https://forms.gle/ifCJF1gzkNtdELmHA", html)
        self.assertIn("data-grupo-link", html)
        self.assertIn("https://chat.whatsapp.com/KSWxBuzgEOj5ic1xWGHkAw", html)
        self.assertNotIn('id="formCadastro"', html, "Formulário customizado ainda presente")

    def test_logotipo_integrado_no_site(self):
        for nome in HTML_FILES:
            with self.subTest(pagina=nome):
                html = ler(nome)
                self.assertIn(
                    '<img class="brand__logo" src="assets/logo-vis-sphura.png"',
                    html,
                    "Logotipo ausente no cabeçalho",
                )
        self.assertIn('hero-card__logo', ler("index.html"))
        self.assertIn('cert-form__logo', ler("premiacoes.html"))
        self.assertIn("assets/logo-vis-sphura.png", ler("js/main.js"))
        self.assertIn("logoImage", ler("js/main.js"))

    def test_configuracao_forms_e_grupo_no_js(self):
        js = ler("js/main.js")
        self.assertIn("const GOOGLE_FORMS_URL", js)
        self.assertIn("https://forms.gle/ifCJF1gzkNtdELmHA", js)
        self.assertIn("const WHATSAPP_GROUP_URL", js)
        self.assertIn("https://chat.whatsapp.com/KSWxBuzgEOj5ic1xWGHkAw", js)
        self.assertIn("[data-forms-link]", js)
        self.assertIn("[data-grupo-link]", js)
        self.assertNotIn("GOOGLE_SCRIPT_URL", js)

    def test_botoes_de_inscricao_apontam_para_forms(self):
        for nome in HTML_FILES:
            with self.subTest(pagina=nome):
                html = ler(nome)
                self.assertTrue(
                    "data-forms-link" in html or "data-forms-corrida-link" in html,
                    "Nenhum botão de inscrição encontrado",
                )
                self.assertIn("https://forms.gle/ifCJF1gzkNtdELmHA", html)

    def test_frente_corrida_integrada(self):
        corrida = ler("corrida.html")
        for trecho in (
            "Vis a Vis — Dia a Dia de Corrida",
            "2 min de caminhada firme + 1 min de trote leve",
            "Google Fit",
            "Strava",
            "Dia XX - Seu Nome Completo - [App / Distância ou Tempo]",
            "viewform?embedded=true",
            "data-grupo-corrida-link",
            "https://chat.whatsapp.com/Kg9oU0zSGPUG8cDnSQ6xTT",
            "data-forms-corrida-link",
        ):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, corrida)

        for nome in HTML_FILES:
            with self.subTest(pagina=nome):
                self.assertIn('href="corrida.html"', ler(nome))

        js = ler("js/main.js")
        self.assertIn("const GOOGLE_FORMS_CORRIDA_URL", js)
        self.assertIn("const WHATSAPP_CORRIDA_URL", js)
        self.assertIn("https://chat.whatsapp.com/Kg9oU0zSGPUG8cDnSQ6xTT", js)

        gs = ler("google-apps-script/Codigo.gs")
        self.assertIn("Cadastros_Corrida", gs)
        self.assertIn("modalidade", gs)
        self.assertIn("nivel_corrida", gs)
        self.assertIn("app_principal", gs)

    def test_diagnostico_de_forja(self):
        html = ler("diagnostico.html")
        for trecho in (
            "DIAGNÓSTICO DE",
            "Musculação", "Calistenia", "Aeróbico",
            "btnCalcular", "btnProximoCiclo", "btnSalvarCiclo",
            "btnBuscarHistorico", "fileImportar", "btnSalvarPdf",
            "btnSalvarBackup", "btnExportarCSV", "btnApagarMemoria",
            "Abrir minha ficha salva", "Restaurar cópia",
            "Salvar Ficha em PDF", "Salvar cópia (Backup)", "Apagar memória",
            "Limpar campos", "forja-grupo-card",
            "Participar do Grupo da Forja",
            "https://chat.whatsapp.com/D52f49aUwdI85iPDfAIkRN",
            "css/diagnostico.css", "js/diagnostico.js",
        ):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, html)

        js = ler("js/diagnostico.js")
        for trecho in (
            "Ectomorfo", "Mesomorfo", "Endomorfo",
            "Supino reto", "Barra fixa", "Fartlek",
            "function calcularBiotipo", "function gerarPlano",
            "localStorage.setItem", "window.print()",
            "vis_sphura_diag_", "30", "q1", "q2", "q3",
            "function exportarCSV", "function validarImportacao",
            "Abrir Ficha", "Confirmar exclusão?", "text/csv;charset=utf-8",
            "function salvarPdf", "document.title", "window.print()",
            'assets/logo-vis-sphura.png', "print-only-header", "print-only-footer",
            "print-capitalize", "plan-dia__marca",
            "https://vissphura.com.br", "11 98002-7861",
        ):
            with self.subTest(js=trecho):
                self.assertIn(trecho, js)

        principal = ler("js/main.js")
        self.assertIn("WHATSAPP_FORJA_URL", principal)
        self.assertIn("data-grupo-forja-link", principal)
        self.assertIn("https://chat.whatsapp.com/D52f49aUwdI85iPDfAIkRN", principal)

        css = ler("css/diagnostico.css")
        self.assertIn("@media print", css)
        self.assertIn("A4", css)
        self.assertIn("14mm 12mm 18mm 12mm", css)
        self.assertIn(".print-only-footer", css)
        self.assertIn("print-logo", css)
        self.assertIn(".forja-grupo-card", css)
        self.assertIn("table-layout: fixed", css)
        self.assertIn(".plan-dia__marca", css)
        self.assertIn("print-capitalize", css)

    def test_politica_medalha_fisica_opcional(self):
        premiacoes = ler("premiacoes.html")
        self.assertIn("Medalha eletrônica", premiacoes)
        self.assertIn("Medalha física", premiacoes)
        self.assertIn("custo de produção", premiacoes)
        self.assertIn("envio", premiacoes)
        self.assertIn("taxa operacional", premiacoes)
        self.assertIn("gratuitos", premiacoes.lower())

    def test_marcos_do_piloto_e_do_longo_prazo(self):
        paginas = "\n".join(ler(nome) for nome in ("index.html", "premiacoes.html"))
        for marco in ("1 Dia", "1 Semana", "15 Dias", "1 Mês",
                      "Bimestre", "Trimestre", "Semestre", "Ano"):
            with self.subTest(marco=marco):
                self.assertIn(marco, paginas)
        self.assertIn("milestone--longo", paginas)

    def test_links_internos_validos(self):
        for nome in HTML_FILES:
            html = ler(nome)
            for href in re.findall(r'href="([^"]+\.html)(#[^"]+)?"', html):
                arquivo, ancora = href
                with self.subTest(pagina=nome, link=f"{arquivo}{ancora or ''}"):
                    self.assertTrue((ROOT / arquivo).is_file(), f"Página inexistente: {arquivo}")
                    if ancora:
                        alvo = ler(arquivo)
                        ids = re.findall(r'id="([^"]+)"', alvo)
                        self.assertIn(ancora[1:], ids, f"Âncora inexistente: {arquivo}{ancora}")

    def test_paleta_roxo_e_lilas(self):
        css = ler("css/style.css").lower()
        for cor in ("#6d28d9", "#7e22ce", "#c084fc", "#e9d5ff", "#110e1b", "#191426"):
            with self.subTest(cor=cor):
                self.assertIn(cor, css)

    def test_apps_script_contrato(self):
        gs = ler("google-apps-script/Codigo.gs")
        for trecho in ("function doPost", "function doGet", "Cadastros_Aceite",
                       "aceiteMarcado", "ContentService", "setMimeType",
                       "Controle_30_Dias", "Premiacao_Certificados",
                       "Data_Hora_Cadastro", "Status_Grupo"):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, gs)
        self.assertIn("Criação e Copyright © Uracan Marketing Multimídia", gs)

    def test_navegacao_padronizada(self):
        for nome in HTML_FILES:
            with self.subTest(pagina=nome):
                html = ler(nome)
                for rotulo in ("Início", "Como Funciona", "Premiações",
                               "Vis a Vis Corrida", "Patrocinadores"):
                    self.assertIn(rotulo, html)
                self.assertNotIn("Premiações &amp; Conquistas", html)
                self.assertNotIn('<li><a href="cadastro.html">Cadastro</a></li>', html)

    def test_home_enxuta_e_trilha_unica(self):
        html = ler("index.html")
        for trecho in (
            "Fase 1 · Piloto de 30 dias",
            "Fase 2 · Jornada estendida",
            "até 23h59",
            "Dia XX - Nome Completo",
            "não entra na contagem",
            "comprovação complementar",
            "taxa operacional",
            "&#128170;",
        ):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, html)
        self.assertEqual(html.count('class="track"'), 1, "Trilha duplicada na home")

    def test_documentos_oficiais(self):
        regulamento = ler("regulamento.html")
        for trecho in ("Regulamento do Piloto de 30 Dias", "Cadastros_Aceite",
                       "Controle_30_Dias", "Premiacao_Certificados",
                       "medalha física", "Dia XX - Nome Completo", "data-imprimir"):
            with self.subTest(documento="regulamento", trecho=trecho):
                self.assertIn(trecho, regulamento)

        midia = ler("midia-kit.html")
        for trecho in ("Cotas de apoio", "Apoio pontual", "Especial",
                       "A combinar", "organização do VIS SPHURA", "data-imprimir"):
            with self.subTest(documento="midia-kit", trecho=trecho):
                self.assertIn(trecho, midia)

        for pdf in ("regulamento.pdf", "midia-kit.pdf"):
            with self.subTest(pdf=pdf):
                with (ROOT / pdf).open("rb") as arquivo:
                    self.assertEqual(arquivo.read(4), b"%PDF")

    def test_link_para_documentos_no_site(self):
        for nome in HTML_FILES:
            with self.subTest(pagina=nome):
                html = ler(nome)
                self.assertIn('href="regulamento.html"', html)
                self.assertIn('href="midia-kit.html"', html)

    def test_dominios_oficiais(self):
        texto = ler("DOMINIOS.md")
        for trecho in (
            "https://vissphura.com.br",
            "https://vissphura.com",
            "76.76.21.21",
            "cname.vercel-dns.com",
            "Redirect to another domain",
            "configurar_dominios_vercel.py",
            "rodar_dominios.py",
            "verificar_redirecionamentos.py",
            "--yes --validar",
            "VERCEL_TOKEN",
        ):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, texto)

    def test_script_dominios_vercel(self):
        script = ler("tools/configurar_dominios_vercel.py")
        for trecho in (
            "VERCEL_TOKEN", "/v10/projects/", "/verify", "redirectStatusCode",
            "vissphura.com.br", "vissphura.com", "--yes", "--team-id",
            "texto literal de exemplo", "escopo de Projects e Domains",
        ):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, script)

    def test_orquestrador_dominios(self):
        script = ler("tools/rodar_dominios.py")
        for trecho in (
            "getpass", "--abrir-painel", "--validar", "--yes",
            "vissphura.com.br", "VERCEL_TOKEN", "configurar_dominios_vercel.py",
            "validar_publicacao.py",
        ):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, script)

    def test_textos_de_divulgacao(self):
        texto = ler("DIVULGACAO_TREINO.md")
        for trecho in (
            "https://forms.gle/ifCJF1gzkNtdELmHA",
            "https://chat.whatsapp.com/KSWxBuzgEOj5ic1xWGHkAw",
            "https://vissphura.com.br",
            "Dia XX - Seu Nome Completo",
            "Criação e Copyright © Uracan Marketing Multimídia",
        ):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, texto)

    def test_readme_com_instrucoes(self):
        readme = ler("README.md")
        self.assertIn("unittest discover", readme)
        self.assertIn("Apps Script", readme)
        self.assertIn("não é patrocinadora", readme)
        self.assertIn("logo-vis-sphura.png", readme)
        self.assertIn("gerar_pdfs.py", readme)
        self.assertIn("publicar_github.py", readme)
        self.assertIn("validar_publicacao.py", readme)
        self.assertIn("gerar_pacote_deploy.py", readme)
        self.assertIn("deploy_vercel.py", readme)


if __name__ == "__main__":
    unittest.main()
