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

- [ ] os 15 arquivos publicados (HTML, CSS, JS, PDFs, logo, Apps Script);
- [ ] `js/main.js` sem os placeholders `COLE_AQUI...` (site fora do modo demonstração);
- [ ] crédito de autoria, faixa de patrocínios e logotipo presentes;
- [ ] títulos das páginas e carregamento do logotipo;
- [ ] bloqueio do cadastro sem o aceite — **sem gravar nada na planilha**.

Para testar um envio real (grava uma linha!), use apenas se quiser:

```powershell
python tools/validar_publicacao.py --url "..." --browser --enviar-teste
```

## Validação manual no ar

1. **Home**
   - [ ] Carrega em poucos segundos, logotipo nítido no cabeçalho.
   - [ ] Botões **Quero participar grátis** e **Entenda como funciona** levam às páginas certas.
   - [ ] Faixa fixa de patrocínios aparece sem o nome da Uracan como apoiadora.

2. **Cadastro**
   - [ ] Checkbox de aceite vem desmarcado.
   - [ ] Tentar enviar sem aceitar mostra: *"É preciso aceitar as regras para se inscrever."*
   - [ ] WhatsApp aceita `(00) 00000-0000`.
   - [ ] Preenchimento válido abre o modal de confirmação.
   - [ ] Botão do modal abre o convite da Comunidade/grupo correto.

3. **Planilha Google**
   - [ ] Cadastro de teste apareceu em `Cadastros_Aceite` com `Aceite_Regras = SIM`.
   - [ ] Data/hora e origem do projeto gravadas.
   - [ ] **Apagar a linha de teste** (`TESTE PUBLICACAO VIS SPHURA` ou similar).

4. **Premiações e documentos**
   - [ ] Prévia do certificado gera o PDF e traz o selo do logotipo e o crédito de autoria.
   - [ ] `regulamento.pdf` abre com 3 páginas.
   - [ ] `midia-kit.pdf` abre com 1 página.
   - [ ] Links do rodapé para regulamento e mídia kit funcionam.

5. **Patrocinadores**
   - [ ] Cards de exemplo substituídos ou identificados claramente como espaços disponíveis.
   - [ ] Faixa fixa mostra apenas `VIS SPHURA · Força & Forja Diária` e os slots de cota.

6. **Abertura da turma**
   - [ ] Regulamento e regras de uso de imagem publicados.
   - [ ] Link do site fixado no grupo/Comunidade.
   - [ ] Aviso de abertura com prazo do Dia 01 e legenda padrão `Dia XX - Nome Completo`.

## Se algo falhar

| Sintoma | O que checar |
|---|---|
| Página 404 | Repo público, branch `main`, Pages em `(root)`, arquivo `index.html` na raiz |
| CSS/JS sem carregar | Paths relativos, `.nojekyll` presente, aguardar 1–2 min após o push |
| Modal não aparece | Console do navegador; `js/main.js` atualizado e sem cache |
| Cadastro não grava | Implantação do Apps Script com **Qualquer pessoa** e **Executar como: Eu** |
| Resposta HTML de login no lugar do JSON | Permissão da implantação do Apps Script |
| Link do grupo errado | Constante `WHATSAPP_GROUP_URL` em `js/main.js` |

---

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861.
