"""Teste HTTP opcional do endpoint /exec do Google Apps Script.

Por padrão é ignorado (skip), pois grava linhas reais na planilha.
Para habilitar, defina a variável de ambiente:

    VIS_SPHURA_APPS_SCRIPT_URL=https://script.google.com/macros/s/SEU_ID/exec

Ou use o script independente tests/test_apps_script_vis_sphura.py --url ...
"""

import json
import os
import unittest
import urllib.error
import urllib.request

URL_CONFIGURADA = os.environ.get("VIS_SPHURA_APPS_SCRIPT_URL", "").strip()
URL_INVALIDA = not (
    URL_CONFIGURADA.startswith("https://script.google.com/macros/s/")
    and "/exec" in URL_CONFIGURADA
)


def enviar(payload, timeout=20):
    corpo = json.dumps(payload).encode("utf-8")
    requisicao = urllib.request.Request(
        URL_CONFIGURADA,
        data=corpo,
        headers={"Content-Type": "text/plain;charset=utf-8", "User-Agent": "VisSphura-Tests/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(requisicao, timeout=timeout) as resposta:
        return resposta.getcode(), resposta.read().decode("utf-8", errors="replace")


def resposta_json(texto):
    try:
        dados = json.loads(texto)
        return dados if isinstance(dados, dict) else {}
    except json.JSONDecodeError:
        return {}


@unittest.skipIf(URL_INVALIDA, "Defina VIS_SPHURA_APPS_SCRIPT_URL com a URL /exec do Apps Script")
class TestAppsScriptHTTP(unittest.TestCase):
    def test_cadastro_valido_e_aceite_como_sim(self):
        status, corpo = enviar({
            "nome_completo": "Teste Vis Sphura Um",
            "whatsapp": "(11) 98765-4321",
            "cidade_uf": "Guarulhos - SP",
            "nivel_inicial": "Iniciante",
            "aceite_regras": "SIM",
        })
        self.assertEqual(status, 200)
        self.assertTrue(resposta_json(corpo).get("ok"), f"Resposta inesperada: {corpo[:200]}")

    def test_cadastro_valido_e_aceite_booleano(self):
        status, corpo = enviar({
            "nome_completo": "Teste Vis Sphura Dois",
            "whatsapp": "(11) 91234-5678",
            "cidade_uf": "São Paulo - SP",
            "nivel_inicial": "Intermediário",
            "aceite_regras": True,
        })
        self.assertEqual(status, 200)
        self.assertTrue(resposta_json(corpo).get("ok"), f"Resposta inesperada: {corpo[:200]}")

    def test_cadastro_sem_aceite_e_bloqueado(self):
        status, corpo = enviar({
            "nome_completo": "Teste Sem Aceite",
            "whatsapp": "(11) 99999-0000",
            "cidade_uf": "Guarulhos - SP",
            "nivel_inicial": "Iniciante",
            "aceite_regras": "NAO",
        })
        self.assertEqual(status, 200)
        self.assertFalse(resposta_json(corpo).get("ok"), f"O script deveria bloquear: {corpo[:200]}")

    def test_cadastro_sem_nome_e_bloqueado(self):
        status, corpo = enviar({
            "nome_completo": "",
            "whatsapp": "(11) 99999-0000",
            "cidade_uf": "Guarulhos - SP",
            "nivel_inicial": "Iniciante",
            "aceite_regras": "SIM",
        })
        self.assertEqual(status, 200)
        self.assertFalse(resposta_json(corpo).get("ok"), f"O script deveria bloquear: {corpo[:200]}")


if __name__ == "__main__":
    unittest.main()
