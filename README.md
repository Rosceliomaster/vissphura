# VIS SPHURA — Força & Forja Diária

Site institucional estático do piloto de 30 dias: gratuito para o participante, acompanhamento por WhatsApp com vídeos diários, premiações reais, certificado de 1 mês, medalha eletrônica gratuita, medalha física opcional, página de patrocinadores e rodapé fixo com patrocínios especiais.

**Criação, autoria e copyright do projeto e do site:** Uracan Marketing Multimídia — Fone: 11 98002-7861. A Uracan não é patrocinadora, apoiadora ou cota comercial — a área de patrocínios é exclusiva de parceiros.

---

## Estrutura

```
.
├── CHECKLIST_PUBLICACAO.md     # Roteiro de validação após publicar
├── deploy.py                  # Atalho: python deploy.py
├── deploy_config.example.json # Modelo do arquivo local de configuração
├── vercel.json                # Configuração do deploy estático no Vercel
├── index.html                 # Home
├── como-funciona.html         # Regulamento, progressão semanal, FAQ
├── premiacoes.html            # Trilha de conquistas + prévia do certificado
├── cadastro.html              # Formulário com aceite obrigatório
├── patrocinadores.html        # Página dedicada + cotas + mídia kit
├── regulamento.html           # Regulamento completo (editável, imprime em PDF)
├── midia-kit.html             # Mídia kit comercial de 1 página
├── regulamento.pdf            # Versão em PDF (3 páginas)
├── midia-kit.pdf              # Versão em PDF (1 página)
├── css/style.css              # Sistema visual (roxo/lilás, responsivo)
├── css/documentos.css         # Layout dos documentos + regras de impressão
├── js/main.js                 # Menu, validação, integração, certificado
├── assets/favicon.svg         # Favicon
├── assets/logo-vis-sphura.png # Logotipo oficial (Força e Forja Neon)
├── google-apps-script/
│   └── Codigo.gs              # Script para a Planilha Google
├── tools/gerar_pdfs.py        # Regera os PDFs a partir do conteúdo
├── tools/publicar_github.py   # Publica no GitHub Pages (gh CLI)
├── tools/deploy.py            # Commit + push + Pages para Rosceliomaster/vissphura
├── tools/deploy_vercel.py     # Commit + push para deploy automático no Vercel
├── tools/gerar_pacote_deploy.py # Gera vis_sphura_deploy_pack.zip compatível
├── tools/validar_publicacao.py # Valida o site já publicado
└── README.md
```

## Rodar localmente

É um site estático: abra `index.html` no navegador ou sirva a pasta com qualquer servidor local, por exemplo:

```powershell
python -m http.server 8000
```

Depois acesse `http://localhost:8000`.

## Configurações obrigatórias antes de publicar

Edite o topo de `js/main.js`:

1. **`GOOGLE_SCRIPT_URL`** — cole a URL do App da Web do Apps Script (termina em `/exec`).
2. **`WHATSAPP_GROUP_URL`** — cole o link real do grupo/comunidade.

Enquanto esses valores estiverem com o texto `COLE_AQUI...`, o site funciona em **modo demonstração**: o formulário valida e confirma localmente, e o botão de confirmação direciona para a organização via `wa.me`.

### Google Apps Script

1. Crie uma Planilha Google.
2. Em **Extensões > Apps Script**, cole o conteúdo de `google-apps-script/Codigo.gs`.
3. **Implantar > Nova implantação > App da Web**
   - Executar como: **Eu**
   - Quem pode acessar: **Qualquer pessoa**
4. Copie a URL `/exec` e cole em `GOOGLE_SCRIPT_URL`.
5. (Opcional) Execute `inicializarAbas()` no editor para criar `Controle_30_Dias` e `Premiacao_Certificados`.

A aba `Cadastros_Aceite` é criada automaticamente pelo script no primeiro envio.

### Segurança

- Mantenha a planilha restrita à sua conta Google — nunca publique leitura aberta.
- O `fetch` usa `mode: 'no-cors'`; por isso a confirmação é exibida localmente e o registro é feito no servidor do Apps Script.
- Troque os links de exemplo de WhatsApp/patrocinadores pelos URLs reais.

## Personalização de conteúdo

- **Patrocinadores:** substitua os cards de exemplo em `patrocinadores.html` e os textos dos slots em `.sponsor-bar__slots` (presente em todas as páginas) por marcas reais.
- **Certificado:** a prévia é gerada em canvas em `js/main.js`; o certificado oficial continua sendo emitido pela organização após a conferência do ciclo.
- **Logotipo:** `assets/logo-vis-sphura.png` (arquivo original *Força e Forja Neon.png*) é usado no cabeçalho das páginas, na vitrine inicial, na página de premiações e como selo no certificado em canvas. Troque o arquivo mantendo esse nome para atualizar em todo o site.
- **Paleta e tipografia:** variáveis no topo de `css/style.css`.

## Publicar no Vercel (fluxo atual)

O repositório `Rosceliomaster/vissphura` está conectado ao Vercel. Cada push na branch `main` gera um deploy automático — não é preciso ativar o GitHub Pages.

1. Autentique o GitHub uma vez: `gh auth login` (necessário apenas para o `gh`; o push em si usa as credenciais já configuradas do git).
2. Preencha `deploy_config.json` com `apps_script_url` e `whatsapp_url`.
3. Rode na raiz do projeto:

```powershell
python tools/deploy_vercel.py
```

O script atualiza as URLs em `js/main.js`, faz commit e push. Depois valide:

```powershell
python tools/validar_publicacao.py --url "https://SEU_PROJETO.vercel.app" --browser
```

`vercel.json` declara o projeto como estático (`framework: null`, raiz como `outputDirectory`).

## Publicar no GitHub Pages (alternativa)

Pré-requisito: GitHub CLI autenticado (`gh auth login`). O script abaixo atualiza as URLs reais em `js/main.js`, faz o commit, cria o repositório, faz o push e ativa o Pages:

```bash
python tools/publicar_github.py \
  --apps-script-url "https://script.google.com/macros/s/SEU_ID/exec" \
  --whatsapp-url "https://chat.whatsapp.com/SEU_CONVITE"
```

Resultado: `https://SEU_USUARIO.github.io/vis-sphura/`. Para publicar em modo demonstração (sem as URLs), use `python tools/publicar_github.py --yes`. O script pede confirmação antes de publicar; use `--yes` para pular.

### Fluxo pronto para o repositório `Rosceliomaster/vissphura`

1. Autentique uma vez:

```powershell
gh auth login
```

2. Preencha `deploy_config.json` (arquivo local, **ignorado pelo Git**) com as duas URLs:

```json
{
  "apps_script_url": "https://script.google.com/macros/s/SEU_ID/exec",
  "whatsapp_url": "https://chat.whatsapp.com/SEU_CONVITE"
}
```

3. Rode **um único comando** na raiz do projeto:

```powershell
python deploy.py
```

Ele faz commit do que estiver pendente, configura o `origin`, faz push da branch `main`, ativa o GitHub Pages e mostra a URL final `https://rosceliomaster.github.io/vissphura/`. Para pular a confirmação: `python deploy.py --yes`.

Depois do deploy:

```powershell
python tools/validar_publicacao.py --url "https://rosceliomaster.github.io/vissphura/" --browser
```

Siga então o roteiro em `CHECKLIST_PUBLICACAO.md`.

Se precisar de um pacote portátil para outra máquina, gere um a partir dos arquivos reais (nunca use pacotes genéricos com outro `js/main.js`):

```powershell
python tools/gerar_pacote_deploy.py
```

Isso cria `vis_sphura_deploy_pack.zip` com o JavaScript, o Apps Script e o deploy script **deste** projeto.

## Documentos oficiais

- **`regulamento.html` / `regulamento.pdf`:** regulamento completo do piloto de 30 dias (inscrição, aceite, vídeos, marcos, progressão semanal, conduta, uso de imagem, segurança, premiações, certificado e medalhas).
- **`midia-kit.html` / `midia-kit.pdf`:** apresentação comercial de 1 página com cotas, contrapartidas, entregáveis e contato da organização.

Nos HTMLs, o botão **Salvar em PDF / Imprimir** abre a impressão do navegador; as regras em `css/documentos.css` escondem cabeçalho, rodapé e faixa de patrocínios e deixam o documento em branco para PDF. Para atualizar os PDFs após editar o conteúdo:

```bash
python tools/gerar_pdfs.py
```

O contato comercial dos documentos é com a **organização do VIS SPHURA**. A Uracan Marketing Multimídia aparece somente como crédito de criação/copyright.

## Testes automatizados

A suíte Python fica em `tests/` e usa apenas biblioteca padrão:

```bash
python3 -m unittest discover -s tests -v
```

Ela cobre estrutura dos arquivos, separação entre autoria e patrocínio, aceite obrigatório, validação de WhatsApp, marcos do piloto, links internos, navegação em navegador (Playwright/Selenium, com skip gracioso), canvas do certificado e o endpoint do Apps Script (opcional, via `VIS_SPHURA_APPS_SCRIPT_URL`). Detalhes em `tests/README_TESTES.md`.

## Créditos

Todo o conteúdo, código e identidade visual são de criação e copyright de **Uracan Marketing Multimídia — Fone: 11 98002-7861**. Esse crédito aparece apenas na assinatura de autoria do rodapé, no certificado e nos cabeçalhos dos arquivos — nunca nos cards ou na faixa de patrocínios.
