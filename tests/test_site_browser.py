"""Testes de navegação, formulário e certificado em navegador real.

Usa Playwright se disponível; se não estiver, tenta Selenium; se nenhum dos
dois estiver instalado, os testes são ignorados (skip) com mensagem clara —
a suíte estrutural continua rodando normalmente.

Executar: python3 -m unittest discover -s tests -v
"""

import functools
import http.server
import threading
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

try:
    from selenium import webdriver
    from selenium.common.exceptions import NoSuchElementException
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.options import Options as ChromeOptions
except ImportError:
    webdriver = None


class PlaywrightDriver:
    nome = "Playwright"

    def __init__(self, browser):
        self.page = browser.new_page()

    def goto(self, url):
        self.page.goto(url, wait_until="load")

    def title(self):
        return self.page.title()

    def get_text(self, seletor):
        return self.page.locator(seletor).inner_text()

    def is_visible(self, seletor):
        return self.page.locator(seletor).is_visible()

    def fill(self, seletor, valor):
        self.page.locator(seletor).fill(valor)

    def select(self, seletor, valor):
        self.page.locator(seletor).select_option(valor)

    def check(self, seletor):
        self.page.locator(seletor).check()

    def click(self, seletor):
        self.page.locator(seletor).click()

    def eval(self, script):
        return self.page.evaluate("function () { " + script + " }")

    def close(self):
        self.page.close()


class SeleniumDriver:
    nome = "Selenium"

    def __init__(self, browser):
        self.browser = browser

    def goto(self, url):
        self.browser.get(url)

    def title(self):
        return self.browser.title

    def get_text(self, seletor):
        return self.browser.find_element(By.CSS_SELECTOR, seletor).text

    def is_visible(self, seletor):
        try:
            return self.browser.find_element(By.CSS_SELECTOR, seletor).is_displayed()
        except NoSuchElementException:
            return False

    def fill(self, seletor, valor):
        el = self.browser.find_element(By.CSS_SELECTOR, seletor)
        el.clear()
        el.send_keys(valor)

    def select(self, seletor, valor):
        from selenium.webdriver.support.ui import Select
        Select(self.browser.find_element(By.CSS_SELECTOR, seletor)).select_by_value(valor)

    def check(self, seletor):
        el = self.browser.find_element(By.CSS_SELECTOR, seletor)
        if not el.is_selected():
            el.click()

    def click(self, seletor):
        self.browser.find_element(By.CSS_SELECTOR, seletor).click()

    def eval(self, script):
        return self.browser.execute_script(script)

    def close(self):
        pass


class TestSiteBrowser(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = http.server.ThreadingHTTPServer(
            ("127.0.0.1", 0),
            functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT)),
        )
        cls.thread = threading.Thread(target=cls.servidor.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.servidor.server_address[1]}"
        cls.driver = None
        cls._pw = None
        cls._browser = None

        if sync_playwright is not None:
            try:
                cls._pw = sync_playwright().start()
                cls._browser = cls._pw.chromium.launch(headless=True)
                cls.driver = PlaywrightDriver(cls._browser)
            except Exception as exc:
                cls.driver = None
                cls._motivo_pw = str(exc)

        if cls.driver is None and webdriver is not None:
            try:
                opcoes = ChromeOptions()
                opcoes.add_argument("--headless=new")
                opcoes.add_argument("--no-sandbox")
                cls._browser = webdriver.Chrome(options=opcoes)
                cls.driver = SeleniumDriver(cls._browser)
            except Exception as exc:
                cls.driver = None
                cls._motivo_selenium = str(exc)

        if cls.driver is None:
            cls.servidor.shutdown()
            cls.thread.join()
            motivos = []
            if sync_playwright is None:
                motivos.append("Playwright não instalado")
            else:
                motivos.append(f"Playwright indisponível: {getattr(cls, '_motivo_pw', '')}")
            if webdriver is None:
                motivos.append("Selenium não instalado")
            else:
                motivos.append(f"Selenium indisponível: {getattr(cls, '_motivo_selenium', '')}")
            raise unittest.SkipTest("; ".join(motivos))

    @classmethod
    def tearDownClass(cls):
        if cls.driver is not None:
            try:
                cls.driver.close()
            except Exception:
                pass
        if cls._browser is not None:
            try:
                cls._browser.close()
            except Exception:
                pass
        if cls._pw is not None:
            try:
                cls._pw.stop()
            except Exception:
                pass
        cls.servidor.shutdown()
        cls.thread.join()

    def url(self, pagina):
        return f"{self.base_url}/{pagina}"

    def test_navegacao_entre_paginas(self):
        esperados = {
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
        for pagina, texto in esperados.items():
            with self.subTest(pagina=pagina):
                self.driver.goto(self.url(pagina))
                self.assertIn(texto, self.driver.title())
                self.assertTrue(self.driver.is_visible("header.site-header"))
                self.assertTrue(self.driver.is_visible("aside.sponsor-bar"))

    def test_link_interno_de_navegacao(self):
        self.driver.goto(self.url("index.html"))
        self.driver.click("nav.main-nav a[href='como-funciona.html']")
        self.assertIn("Como Funciona", self.driver.title())

    def test_inscricao_google_forms_embutido(self):
        self.driver.goto(self.url("cadastro.html"))
        src = self.driver.eval("return document.querySelector('iframe').getAttribute('src');")
        self.assertIn("docs.google.com/forms", src)
        self.assertIn("embedded=true", src)
        forms_links = self.driver.eval(
            "return Array.from(document.querySelectorAll('[data-forms-link]')).map(a => a.href);"
        )
        self.assertTrue(any("forms.gle/" in link for link in forms_links))
        grupo_links = self.driver.eval(
            "return Array.from(document.querySelectorAll('[data-grupo-link]')).map(a => a.href);"
        )
        self.assertTrue(any("chat.whatsapp.com/" in link for link in grupo_links))

    def test_frente_corrida_no_navegador(self):
        self.driver.goto(self.url("corrida.html"))
        hrefs = self.driver.eval(
            "return Array.from(document.querySelectorAll('[data-grupo-corrida-link]')).map(a => a.href);"
        )
        self.assertTrue(any("Kg9oU0zSGPUG8cDnSQ6xTT" in link for link in hrefs))
        forms = self.driver.eval(
            "return Array.from(document.querySelectorAll('[data-forms-corrida-link]')).map(a => a.href);"
        )
        self.assertTrue(any("forms.gle/" in link for link in forms))
        self.assertTrue(self.driver.is_visible("iframe"))

    def test_diagnostico_gera_e_salva_ciclo(self):
        self.driver.goto(self.url("diagnostico.html"))
        self.assertTrue(self.driver.is_visible("#btnCalcular"))
        links_forja = self.driver.eval(
            "return Array.from(document.querySelectorAll('[data-grupo-forja-link]')).map(a => a.href);"
        )
        self.assertTrue(any("chat.whatsapp.com/" in link for link in links_forja))
        self.driver.fill("#diagNome", "Teste Diagnostico")
        self.driver.fill("#diagWhatsapp", "11980027861")
        self.driver.fill("#diagIdade", "30")
        self.driver.fill("#diagAltura", "175")
        self.driver.fill("#diagPeso", "74")
        self.driver.fill("#diagCintura", "82")
        self.driver.select("#diagModalidade", "musculacao")
        self.driver.select("#diagNivel", "iniciante")
        for q in ("q1", "q2", "q3"):
            self.driver.check('input[name="%s"][value="meso"]' % q)
        self.driver.click("#btnCalcular")
        time.sleep(0.3)
        self.assertTrue(self.driver.is_visible("#resultado"))
        self.assertTrue(self.driver.is_visible("#planilha"))
        biotipo = self.driver.get_text(".diag-biotipo")
        self.assertTrue(any(n in biotipo for n in ("Ectomorfo", "Mesomorfo", "Endomorfo")))
        self.driver.click("#btnSalvarCiclo")
        time.sleep(0.2)
        self.assertIn("Abrir Ficha", self.driver.get_text("#diagHistorico"))

    def test_botoes_de_inscricao_em_todas_as_paginas(self):
        for pagina in ("index.html", "como-funciona.html", "premiacoes.html",
                       "patrocinadores.html", "regulamento.html", "cadastro.html",
                       "corrida.html"):
            with self.subTest(pagina=pagina):
                self.driver.goto(self.url(pagina))
                links = self.driver.eval(
                    "return Array.from(document.querySelectorAll('[data-forms-link], [data-forms-corrida-link]')).map(a => a.href);"
                )
                self.assertTrue(any("forms.gle/" in link for link in links))

    def test_documentos_oficiais_abrirem(self):
        for pagina, trecho in (("regulamento.html", "Regulamento do Piloto"),
                               ("midia-kit.html", "Patrocine a forja")):
            with self.subTest(pagina=pagina):
                self.driver.goto(self.url(pagina))
                self.assertTrue(self.driver.is_visible(".doc-paper"))
                self.assertIn(trecho, self.driver.get_text(".doc-paper"))
                self.assertTrue(self.driver.is_visible("[data-imprimir]"))

    def test_logotipo_carrega_em_todas_as_paginas(self):
        paginas = ("index.html", "como-funciona.html", "premiacoes.html",
                   "cadastro.html", "patrocinadores.html", "corrida.html",
                   "regulamento.html", "midia-kit.html")
        for pagina in paginas:
            with self.subTest(pagina=pagina):
                self.driver.goto(self.url(pagina))
                info = self.driver.eval(
                    "var img = document.querySelector('img.brand__logo');"
                    "return img ? { largura: img.naturalWidth, altura: img.naturalHeight } : null;"
                )
                self.assertIsNotNone(info, "img.brand__logo não encontrada")
                self.assertGreater(info["largura"], 0, "Logotipo do cabeçalho não carregou")
                self.assertGreater(info["altura"], 0, "Logotipo do cabeçalho não carregou")

        self.driver.goto(self.url("index.html"))
        self.assertGreater(
            self.driver.eval("return document.querySelector('img.hero-card__logo').naturalWidth;"), 0
        )
        self.driver.goto(self.url("premiacoes.html"))
        self.assertGreater(
            self.driver.eval("return document.querySelector('img.cert-form__logo').naturalWidth;"), 0
        )

    def test_certificado_canvas_renderiza(self):
        self.driver.goto(self.url("premiacoes.html"))
        self.driver.fill("#certNome", "Ana Maria da Silva")
        self.driver.eval("document.getElementById('certNome').dispatchEvent(new Event('input')); return true;")
        time.sleep(0.2)
        resultado = self.driver.eval(
            "var c = document.getElementById('certCanvas');"
            "var px = c.getContext('2d').getImageData(600, 400, 1, 1).data;"
            "return { base64: c.toDataURL('image/png').length, alpha: px[3], largura: c.width };"
        )
        self.assertGreater(resultado["base64"], 5000)
        self.assertGreater(resultado["alpha"], 0)
        self.assertEqual(resultado["largura"], 1200)

    def test_faixa_de_patrocicios_sem_credito_de_autoria(self):
        for pagina in ("index.html", "patrocinadores.html", "cadastro.html"):
            with self.subTest(pagina=pagina):
                self.driver.goto(self.url(pagina))
                texto = self.driver.get_text("aside.sponsor-bar")
                self.assertNotIn("Uracan", texto)
                self.assertIn("VIS SPHURA", texto)


if __name__ == "__main__":
    unittest.main()
