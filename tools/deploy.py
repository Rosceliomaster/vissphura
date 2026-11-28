"""Deploy do VIS SPHURA para o repositório Rosceliomaster/vissphura.

Faz, em um único comando:
  1. verifica/autentica o GitHub CLI e configura o git para usar essas credenciais;
  2. atualiza o link do Google Forms e da Comunidade em js/main.js;
  3. faz git add + commit das alterações pendentes;
  4. faz push da branch main para origin;
  5. ativa o GitHub Pages (main / raiz);
  6. mostra a URL final.

Uso (depois de gh auth login):
    1) preencha deploy_config.json com as duas URLs
    2) python deploy.py

Também aceita URLs direto na linha de comando:
    python tools/deploy.py ^
      --forms-url "https://forms.gle/SEU_FORMULARIO" ^
      --whatsapp-url "https://chat.whatsapp.com/SEU_CONVITE"

Sem confirmação: adicione --yes. O arquivo deploy_config.json é local e
está no .gitignore — nunca é enviado ao repositório público.

Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN_JS = ROOT / "js" / "main.js"

OWNER = "Rosceliomaster"
REPO = "vissphura"
BRANCH = "main"
REMOTE_URL = f"https://github.com/{OWNER}/{REPO}.git"
URL_FINAL = f"https://{OWNER.lower()}.github.io/{REPO}/"


def executar(comando, *, entrada=None, verificar=True, silencioso=False):
    proc = subprocess.run(comando, cwd=str(ROOT), input=entrada, text=True, capture_output=True)
    if proc.stdout and not silencioso:
        print(proc.stdout.rstrip())
    if proc.stderr and not silencioso:
        print(proc.stderr.rstrip(), file=sys.stderr)
    if verificar and proc.returncode != 0:
        raise SystemExit(f"ERRO ao executar: {' '.join(comando)}")
    return proc


def atualizar_urls(urls):
    """urls: dicionário constante -> valor. Substitui apenas as constantes."""
    texto = MAIN_JS.read_text(encoding="utf-8")
    original = texto
    for constante, valor in urls.items():
        if not valor:
            continue
        if "FORMS" in constante and not (
            valor.startswith("https://forms.gle/") or
            valor.startswith("https://docs.google.com/forms/")
        ):
            raise SystemExit(f"ERRO: {constante} deve ser um link do Google Forms.")
        if "WHATSAPP" in constante and not valor.startswith("https://"):
            raise SystemExit(f"ERRO: {constante} deve começar com https://")
        texto, n = re.subn(
            rf"const {constante} = '[^']*';",
            f"const {constante} = '{valor}';",
            texto,
            count=1,
        )
        if n != 1:
            raise SystemExit(f"ERRO: constante {constante} não encontrada em js/main.js.")

    if texto == original:
        print("[2] URLs já estavam configuradas.")
        return False

    MAIN_JS.write_text(texto, encoding="utf-8")
    print("[2] js/main.js atualizado com as URLs reais.")
    return True


def fazer_commit(mensagem):
    executar(["git", "add", "-A"], silencioso=True)
    status = executar(["git", "status", "--porcelain"], silencioso=True).stdout.strip()
    if not status:
        print("[3] Nada para commitar — árvore limpa.")
        return
    arquivos = status.count("\n") + 1
    print(f"[3] {arquivos} arquivo(s) alterado(s). Criando commit...")
    executar(["git", "commit", "-m", mensagem], silencioso=True)
    print(f"[3] Commit criado: {mensagem}")


def garantir_remote():
    remotos = executar(["git", "remote"], silencioso=True).stdout.split()
    if "origin" in remotos:
        executar(["git", "remote", "set-url", "origin", REMOTE_URL], silencioso=True)
    else:
        executar(["git", "remote", "add", "origin", REMOTE_URL], silencioso=True)
    executar(["git", "branch", "-M", BRANCH], silencioso=True)
    print(f"[4] Remote origin -> {REMOTE_URL} (branch {BRANCH})")


def ativar_pages():
    atual = executar(["gh", "api", f"/repos/{OWNER}/{REPO}/pages"], verificar=False, silencioso=True)
    if atual.returncode == 0:
        print("[6] GitHub Pages já estava ativado.")
        return
    payload = json.dumps({"source": {"branch": BRANCH, "path": "/"}})
    res = executar(
        ["gh", "api", "--method", "POST", f"/repos/{OWNER}/{REPO}/pages", "--input", "-"],
        entrada=payload, verificar=False, silencioso=True,
    )
    if res.returncode == 0:
        print("[6] GitHub Pages ativado via API.")
    else:
        print("[6] Ative manualmente em:")
        print(f"    https://github.com/{OWNER}/{REPO}/settings/pages")
        print("    Source: Deploy from a branch -> main -> /(root) -> Save")


def validar_estrutura_local():
    """Impede deploy se alguém extrair um pacote de outra versão do site."""
    main_js = (ROOT / "js" / "main.js").read_text(encoding="utf-8")
    cadastro = (ROOT / "cadastro.html").read_text(encoding="utf-8")
    if "const GOOGLE_FORMS_URL" not in main_js or "const WHATSAPP_GROUP_URL" not in main_js:
        raise SystemExit(
            "ERRO: js/main.js não parece ser a versão deste projeto.\n"
            "Se você extraiu um pacote externo, restaure o js/main.js original antes de continuar."
        )
    if "viewform?embedded=true" not in cadastro or "data-grupo-link" not in cadastro:
        raise SystemExit(
            "ERRO: cadastro.html não contém o formulário Google Forms embutido.\n"
            "O pacote aplicado é incompatível com este site."
        )
    print("[0] Estrutura local conferida (Google Forms embutido + constantes de configuração).")


def carregar_config(caminho):
    """Lê deploy_config.json (local, ignorado pelo Git)."""
    arquivo = ROOT / caminho
    if not arquivo.is_file():
        return {}
    try:
        return json.loads(arquivo.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"ERRO: {caminho} não é um JSON válido: {exc}")


def main():
    parser = argparse.ArgumentParser(description="Commit + deploy do VIS SPHURA no GitHub Pages.")
    parser.add_argument("--forms-url", default="", help="Link do Google Forms oficial")
    parser.add_argument("--forms-corrida-url", default="", help="Link do Forms da frente de corrida")
    parser.add_argument("--whatsapp-url", default="", help="Link da Comunidade de treino")
    parser.add_argument("--whatsapp-corrida-url", default="", help="Link do grupo Vis a Vis Corrida")
    parser.add_argument("--config", default="deploy_config.json", help="Arquivo local de configuração")
    parser.add_argument("--yes", action="store_true", help="Não pede confirmação antes do push")
    parser.add_argument("--no-pages", action="store_true", help="Não mexe nas configurações do Pages")
    args = parser.parse_args()

    validar_estrutura_local()
    config = carregar_config(args.config)
    urls_config = {
        "GOOGLE_FORMS_URL": args.forms_url or str(config.get("forms_url", "")).strip(),
        "GOOGLE_FORMS_CORRIDA_URL": args.forms_corrida_url or str(config.get("forms_corrida_url", "")).strip(),
        "WHATSAPP_GROUP_URL": args.whatsapp_url or str(config.get("whatsapp_url", "")).strip(),
        "WHATSAPP_CORRIDA_URL": args.whatsapp_corrida_url or str(config.get("whatsapp_corrida_url", "")).strip(),
    }
    if not any(urls_config.values()):
        print("AVISO: URLs não preenchidas em deploy_config.json — mantendo as atuais.")

    if shutil.which("gh") is None:
        raise SystemExit("ERRO: GitHub CLI não encontrado. Instale e rode: gh auth login")

    print("[1] Verificando autenticação no GitHub...")
    auth = executar(["gh", "auth", "status"], verificar=False, silencioso=True)
    if auth.returncode != 0:
        raise SystemExit("ERRO: rode 'gh auth login' antes de fazer o deploy.")
    executar(["gh", "auth", "setup-git"], verificar=False, silencioso=True)
    print("[1] Autenticado. Git configurado para usar as credenciais do gh.")

    alterou_urls = atualizar_urls(urls_config)
    mensagem = ("VIS SPHURA: configura URLs de producao" if alterou_urls
                else "VIS SPHURA: atualizacoes antes do deploy")
    fazer_commit(mensagem)
    garantir_remote()

    print("\nResume do deploy:")
    print(f"  Repo:    {OWNER}/{REPO}")
    print(f"  Branch:  {BRANCH}")
    print(f"  Site:    {URL_FINAL}")
    print("")
    if not args.yes:
        resposta = input("Confirmar push e deploy? [s/N] ").strip().lower()
        if resposta not in ("s", "sim", "y", "yes"):
            print("Deploy cancelado.")
            return

    print("[5] Enviando para o GitHub...")
    executar(["git", "push", "-u", "origin", BRANCH])

    if not args.no_pages:
        ativar_pages()

    print("\n====================================================")
    print(f"Deploy concluido: {URL_FINAL}")
    print("====================================================")
    print("Aguarde 1-2 minutos e rode:")
    print(f'  python tools/validar_publicacao.py --url "{URL_FINAL}" --browser')


if __name__ == "__main__":
    main()
