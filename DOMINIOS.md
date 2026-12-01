# Domínios oficiais — VIS SPHURA

| Domínio | Papel |
|---|---|
| **https://vissphura.com.br** | Endereço principal (canonical) |
| https://vissphura.com | Redireciona para o principal (301) |
| https://vissphura.vercel.app | Endereço técnico da Vercel (mantido como fallback) |

Os dois domínios foram registrados no UOL e devem ser adicionados ao **mesmo projeto** da Vercel — não é preciso criar outro projeto.

## 1. Adicionar na Vercel

1. Vercel → seu projeto → **Settings → Domains → Add**
2. Digite `vissphura.com.br` e confirme
3. Repita para `vissphura.com`
4. Copie os registros DNS que a Vercel mostrar para cada um

## 2. Configurar o DNS no UOL

Para **cada domínio**, adicione no painel DNS do UOL:

| Tipo | Host/Nome | Valor |
|---|---|---|
| A | `@` (ou vazio, conforme o UOL) | `76.76.21.21` |
| CNAME | `www` | `cname.vercel-dns.com` |

Se o UOL exigir, adicione também um registro A para `*` apontando para `76.76.21.21`.

> Não é necessário trocar os nameservers — mantendo o DNS no UOL, os registros de e-mail continuam intactos.

## 3. Verificar e redirecionar

- Aguarde a propagação (até 24–48 h) e clique em **Verify** na Vercel. O SSL é emitido automaticamente para os dois domínios.
- Em **Domains**, abra as opções de `vissphura.com` → **Redirect to another domain** → `https://vissphura.com.br`. Faça o mesmo para `www.vissphura.com` se esse registro existir.

Alternativa (opcional) via `vercel.json`, caso prefira versionar o redirecionamento:

```json
{
  "redirects": [
    {
      "source": "/(.*)",
      "has": [{ "type": "host", "value": "vissphura.com" }],
      "destination": "https://vissphura.com.br/$1",
      "permanent": true
    },
    {
      "source": "/(.*)",
      "has": [{ "type": "host", "value": "www.vissphura.com" }],
      "destination": "https://vissphura.com.br/$1",
      "permanent": true
    }
  ]
}
```

Esse bloco **não foi aplicado** ao `vercel.json` do projeto para não conflitar com o redirecionamento configurado no painel.

## 4. Comando único (orquestrador)

Se você quer um único comando que pede o token com segurança, configura os domínios e valida o site:

```powershell
cd "C:\Users\PC 2\Downloads\Site Projeto fisico saudavel"
python tools\rodar_dominios.py
python tools\rodar_dominios.py --yes --validar
```

O token pode vir de `VERCEL_TOKEN` ou ser digitado quando o script pedir (sem aparecer na tela). Ele nunca é gravado em arquivo.

## 5. Via código Python (API da Vercel)

O script `tools/configurar_dominios_vercel.py` faz as mesmas entradas pela REST API da Vercel: adiciona `vissphura.com.br` e `vissphura.com`, tenta verificar ambos e configura o redirecionamento 301 de `vissphura.com` (e `www.vissphura.com`, se existir) para o domínio principal.

1. Crie um Access Token em **Vercel → Settings → Tokens** com escopo de projetos/domínios.
2. Defina o token no ambiente (nunca escreva no repositório):

```powershell
$env:VERCEL_TOKEN = "seu_token_aqui"
```

3. Simule (não altera nada):

```powershell
python tools/configurar_dominios_vercel.py
```

4. Aplique:

```powershell
python tools/configurar_dominios_vercel.py --yes
```

Se o projeto estiver em um time, use `--team-id ID` ou `--slug SLUG`. O script imprime o estado final de cada domínio (verificado e redirecionamento). Se algum ficar `verificada=False`, aguarde o DNS e rode novamente com `--yes`.

## 6. Verificar redirecionamentos

```powershell
python tools\verificar_redirecionamentos.py
```

O script mostra a cadeia completa (301/302/307/308) e o destino final de cada domínio. Marca como **PENDENTE** tudo que ainda não termina em `https://vissphura.com.br/`.

## 7. Validação

Depois que o DNS propagar:

```powershell
python tools/validar_publicacao.py --url "https://vissphura.com.br" --browser
```

Até lá, continue validando pelo endereço técnico:

```powershell
python tools/validar_publicacao.py --url "https://vissphura.vercel.app" --browser
```

PDFs e materiais já divulgados com `vissphura.vercel.app` continuam funcionando; os gerados a partir de agora usam `vissphura.com.br`.

---

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861.
