# Testes automatizados — VIS SPHURA

Suíte em Python (biblioteca padrão) para validar estrutura, conteúdo, comportamento no navegador e o endpoint do Google Apps Script.

## Executar tudo

Dentro da pasta raiz do projeto:

```bash
python3 -m unittest discover -s tests -v
```

Em Windows, se o comando for `python`:

```powershell
python -m unittest discover -s tests -v
```

Não exige `pytest` nem pacotes extras.

## O que cada arquivo testa

| Arquivo | Cobertura |
|---|---|
| `test_estrutura.py` | Arquivos obrigatórios (inclui logotipo, documentos e PDFs), HTML base, crédito de autoria, separação entre Uracan (autoria) e área comercial, logotipo integrado, documentos oficiais, aceite desmarcado por padrão, máscara/validação de WhatsApp, integração com Apps Script, medalha física opcional, marcos de 1 dia a 1 ano, links internos, paleta roxo/lilás e contrato do `Codigo.gs` |
| `test_site_browser.py` | Servidor HTTP local + navegador real: navegação entre páginas (inclui regulamento e mídia kit), abertura dos documentos com botão de impressão, carregamento do logotipo em todas as páginas, link interno, bloqueio sem aceite, envio válido com modal e botão do grupo, renderização do canvas do certificado, faixa de patrocínios sem crédito de autoria |
| `test_apps_script_http.py` | Testes HTTP opcionais contra a URL `/exec`: cadastros válidos (`"SIM"` e `true`) e bloqueio de cadastros sem aceite/sem nome |
| `test_apps_script_vis_sphura.py` | Script CLI independente com os mesmos cenários e relatório detalhado |

## Navegador (opcional)

Os testes de navegador usam **Playwright** se estiver instalado; se não estiverem, tentam **Selenium**; se nenhum dos dois existir, são **ignorados com mensagem clara** e os demais testes continuam rodando.

Para habilitar o Playwright:

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
```

Para habilitar o Selenium (com Chrome/Chromium instalado):

```bash
python3 -m pip install selenium
```

## Testes HTTP do Apps Script (opcional)

Por segurança, esses testes ficam ignorados até você fornecer a URL publicada. Eles **gravam linhas reais** na aba `Cadastros_Aceite`.

### Opção 1 — variável de ambiente

```bash
VIS_SPHURA_APPS_SCRIPT_URL="https://script.google.com/macros/s/SEU_ID/exec" python3 -m unittest discover -s tests -v
```

### Opção 2 — script independente

```bash
python3 tests/test_apps_script_vis_sphura.py --url "https://script.google.com/macros/s/SEU_ID/exec"
```

Depois de rodar, **apague da planilha as linhas** com `Teste Vis Sphura...` e `Teste Sem Aceite`.

Se receber HTML de login em vez de JSON, confira a implantação: **Executar como: Eu** e **Quem pode acessar: Qualquer pessoa**.

## Convenção de autoria

Os testes `test_credito_autoria_presente_em_todas_as_paginas` e `test_uracan_nao_aparece_em_area_comercial` garantem que **Uracan Marketing Multimídia — Fone: 11 98002-7861** apareça apenas como crédito de criação/copyright (rodapé, certificado e cabeçalhos de código), nunca como patrocinador, apoiador ou cota comercial.

---

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861.
