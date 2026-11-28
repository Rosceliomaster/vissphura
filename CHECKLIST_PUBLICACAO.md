# Checklist pós-deploy — VIS SPHURA

Use depois que `tools/publicar_github.py` mostrar o endereço final:
`https://SEU_USUARIO.github.io/vis-sphura/`

## Validação automática

```powershell
python tools/validar_publicacao.py --url "https://SEU_USUARIO.github.io/vis-sphura/"
```

Com navegador (Playwright instalado):

```powershell
python tools/validar_publicacao.py --url "https://SEU_USUARIO.github.io/vis-sphura/" --browser
```

O script verifica:

- [ ] os 15 arquivos publicados (HTML, CSS, JS, PDFs, logo, Apps Script de referência);
- [ ] `js/main.js` com as URLs oficiais do Google Forms e da Comunidade;
- [ ] crédito de autoria, faixa de patrocínios e logotipo presentes;
- [ ] títulos das páginas e carregamento do logotipo;
- [ ] formulário do Google Forms embutido em `cadastro.html`;
- [ ] botões de inscrição apontando para o Forms e botão da Comunidade configurado.

O script nunca grava dados. Para testar uma inscrição, preencha o Forms manualmente no navegador.

## Validação manual no ar

1. **Home**
   - [ ] Carrega em poucos segundos, logotipo nítido no cabeçalho.
   - [ ] Botões **Quero participar grátis** e **Entenda como funciona** levam às páginas certas.
   - [ ] Faixa fixa de patrocínios aparece sem o nome da Uracan como apoiadora.

2. **Cadastro / Google Forms**
   - [ ] O formulário aparece embutido na página e também abre em nova aba.
   - [ ] Campo de aceite obrigatório está marcado como obrigatório no Forms.
   - [ ] Nome, WhatsApp, e-mail, cidade/UF, nível e restrição médica presentes.
   - [ ] Envio de teste gera uma resposta e confirmação do Google Forms.
   - [ ] Botão **Já me inscrevi — entrar na Comunidade** abre o convite correto.
   - [ ] **Apagar a resposta de teste** nas respostas do formulário.

3. **Premiações e documentos**
   - [ ] Prévia do certificado gera o PDF e traz o selo do logotipo e o crédito de autoria.
   - [ ] `regulamento.pdf` abre com 3 páginas.
   - [ ] `midia-kit.pdf` abre com 1 página.
   - [ ] Links do rodapé para regulamento e mídia kit funcionam.

4. **Patrocinadores**
   - [ ] Cards de exemplo substituídos ou identificados claramente como espaços disponíveis.
   - [ ] Faixa fixa mostra apenas `VIS SPHURA · Força & Forja Diária` e os slots de cota.

5. **Abertura da turma**
   - [ ] Regulamento e regras de uso de imagem publicados.
   - [ ] Link do site fixado no grupo/Comunidade.
   - [ ] Aviso de abertura com prazo do Dia 01 e legenda padrão `Dia XX - Nome Completo`.

## Se algo falhar

| Sintoma | O que checar |
|---|---|
| Página 404 | Repo público, branch `main`, Pages em `(root)`, arquivo `index.html` na raiz |
| CSS/JS sem carregar | Paths relativos, `.nojekyll` presente, aguardar 1–2 min após o push |
| Formulário não aparece | Permissão de incorporação do Google Forms; link `viewform?embedded=true` em `cadastro.html` |
| Inscrição não registra | Configurações do Google Forms (aceite obrigatório e recebimento de respostas) |
| Link do Forms errado | Constante `GOOGLE_FORMS_URL` em `js/main.js` |
| Link do grupo errado | Constante `WHATSAPP_GROUP_URL` em `js/main.js` |

---

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861.
