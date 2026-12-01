"""Gera as versões em PDF do regulamento e do mídia kit do VIS SPHURA.

Uso:
    python tools/gerar_pdfs.py

Requer: reportlab (pip install reportlab).
As versões editáveis em HTML são regulamento.html e midia-kit.html.
Se alterar o texto dos HTMLs, rode este script para atualizar os PDFs.
"""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parent.parent
LOGO = ROOT / "assets" / "logo-vis-sphura.png"
CREDITO = "Criação e Copyright © Uracan Marketing Multimídia — Fone: 11 98002-7861"

PURPLE = colors.HexColor("#6D28D9")
LILAC = colors.HexColor("#7E22CE")
DARK = colors.HexColor("#1D1630")
MUTED = colors.HexColor("#6B5B86")
BORDER = colors.HexColor("#D8CBE9")
BG = colors.HexColor("#EDE4FB")


def estilos():
    base = getSampleStyleSheet()
    return {
        "titulo": ParagraphStyle("titulo", parent=base["Title"], fontName="Helvetica-Bold",
                                 fontSize=20, textColor=PURPLE, spaceAfter=4, leading=24),
        "subtitulo": ParagraphStyle("subtitulo", parent=base["Normal"], fontName="Helvetica",
                                    fontSize=10, textColor=MUTED, spaceAfter=10),
        "h2": ParagraphStyle("h2", parent=base["Heading2"], fontName="Helvetica-Bold",
                             fontSize=12.5, textColor=LILAC, spaceBefore=14, spaceAfter=6),
        "corpo": ParagraphStyle("corpo", parent=base["Normal"], fontName="Helvetica",
                                fontSize=9.5, leading=14, textColor=DARK, alignment=TA_LEFT,
                                spaceAfter=5),
        "nota": ParagraphStyle("nota", parent=base["Normal"], fontName="Helvetica",
                               fontSize=9.5, leading=14, textColor=DARK),
        "credito": ParagraphStyle("credito", parent=base["Normal"], fontName="Helvetica",
                                  fontSize=8, leading=11, textColor=MUTED, alignment=TA_CENTER),
        "celula": ParagraphStyle("celula", parent=base["Normal"], fontName="Helvetica",
                                 fontSize=8.5, leading=12, textColor=DARK),
        "celula_topo": ParagraphStyle("celula_topo", parent=base["Normal"], fontName="Helvetica-Bold",
                                      fontSize=8.5, leading=12, textColor=PURPLE),
    }


def rodape(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(BORDER)
    canvas.line(40, 42, A4[0] - 40, 42)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(40, 28, CREDITO)
    canvas.drawRightString(A4[0] - 40, 28, "Página %d" % doc.page)
    canvas.restoreState()


def cabecalho_documento(est, titulo, subtitulo):
    story = []
    if LOGO.exists():
        story.append(Image(str(LOGO), width=64, height=64))
        story.append(Spacer(1, 6))
    story.append(Paragraph(titulo, est["titulo"]))
    story.append(Paragraph(subtitulo, est["subtitulo"]))
    return story


def tabela(dados, larguras, est):
    dados_formatados = [
        [Paragraph(cel, est["celula_topo"]) for cel in dados[0]]
    ] + [
        [Paragraph(cel, est["celula"]) for cel in linha] for linha in dados[1:]
    ]
    t = Table(dados_formatados, colWidths=larguras, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BG),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return t


def gerar_regulamento():
    est = estilos()
    destino = ROOT / "regulamento.pdf"
    doc = SimpleDocTemplate(
        str(destino), pagesize=A4,
        leftMargin=40, rightMargin=40, topMargin=42, bottomMargin=56,
        title="VIS SPHURA — Regulamento do Piloto de 30 Dias",
        author="Uracan Marketing Multimídia",
    )
    story = cabecalho_documento(
        est,
        "Regulamento do Piloto de 30 Dias",
        "VIS SPHURA — Força &amp; Forja Diária · Versão 1.0 · Documento oficial",
    )

    secoes = [
        ("1. Do projeto e da gratuidade", [
            "1.1. O VIS SPHURA — Força &amp; Forja Diária é um programa <b>gratuito</b> de treino com acompanhamento real por grupo de WhatsApp, no qual os participantes enviam vídeos curtos diários e são reconhecidos ao longo de uma trilha de marcos.",
            "1.2. São gratuitos: o cadastro, os treinos, o acesso ao grupo, o acompanhamento, a medalha eletrônica, o Certificado de Participação e Vitória e a participação nas premiações previstas.",
            "1.3. A medalha física é <b>opcional</b>: quem opta por ela paga apenas custo de produção, envio e taxa operacional. Nenhum valor é exigido para participar.",
            "1.4. O projeto não se vincula a empresas como marca principal. Parceiros entram apenas como apoio ou patrocínio, em espaço próprio.",
        ]),
        ("2. Da inscrição e do aceite obrigatório", [
            "2.1. O cadastro exige <b>nome completo, WhatsApp, cidade/UF e nível atual</b>.",
            "2.2. O checkbox de aceite não vem marcado por padrão. Ao marcá-lo, o participante declara que leu e aceitou este regulamento, assume a responsabilidade física pela prática dos exercícios e autoriza o uso dos vídeos enviados para acompanhamento e divulgações do projeto.",
            "2.3. Sem o aceite marcado, a inscrição não é enviada e o link do grupo não é liberado.",
            "2.4. Data, hora, dados informados e confirmação do aceite são gravados na aba <b>Cadastros_Aceite</b> da planilha do projeto.",
        ]),
        ("3. Da validação diária por vídeo", [
            "3.1. Para que o dia seja computado, o participante envia <b>um vídeo de 15 a 45 segundos</b> no grupo dentro do prazo diário estabelecido nos avisos oficiais.",
            "3.2. O vídeo mostra o desafio proposto, com adaptação ao nível do participante, e usa a legenda padrão: <b>Dia XX - Nome Completo</b> (ex.: Dia 01 - Ana Maria da Silva).",
            "3.3. Google Fit ou aplicativo semelhante serve como comprovação complementar de tempo e distância, nunca substitui o vídeo. O prazo termina às 23h59; se o dia for perdido, ele não entra na contagem e a consistência recomeça no dia seguinte.",
            "3.4. A conferência é feita pela organização a partir do envio no prazo, com registro na aba de controle do ciclo.",
        ]),
        ("4. Da escada de marcos do piloto", [
            "4.1. <b>1 Dia:</b> meta do dia cumprida e vídeo enviado no prazo.",
            "4.2. <b>1 Semana:</b> consistência semanal conforme a meta definida (ex.: 5 de 7 dias).",
            "4.3. <b>15 Dias:</b> rotina consolidada nas duas primeiras semanas, com evolução de carga e volume.",
            "4.4. <b>1 Mês:</b> ciclo de 30 dias concluído nos critérios — Certificado de Participação e Vitória, medalha eletrônica e elegibilidade às premiações.",
            "4.5. Depois do piloto: <b>Bimestre, Trimestre, Semestre e Ano</b>, com destaque visual superior e reconhecimento próprio.",
        ]),
        ("5. Da progressão das semanas", [
            "Os números são exemplos; cada participante adapta ao seu nível.",
        ]),
    ]
    for titulo, paragrafos in secoes:
        story.append(Paragraph(titulo, est["h2"]))
        for texto in paragrafos:
            story.append(Paragraph(texto, est["corpo"]))

    story.append(tabela([
        ["Semana", "Foco", "Exemplo de desafio"],
        ["1ª", "Base e controle", "10 abdominais + 10 flexões com ou sem apoio"],
        ["2ª", "Volume e membros inferiores", "15 abdominais + 10 agachamentos"],
        ["3ª", "Aumento gradual", "Mais repetições e estímulos conforme o nível"],
        ["4ª", "Fechamento do ciclo", "Consolidação da rotina e preparação para o Dia 30"],
    ], [55, 150, 265], est))

    secoes_restantes = [
        ("6. Do grupo de WhatsApp e da conduta", [
            "6.1. O grupo preferencialmente é uma <b>Comunidade</b>, com avisos oficiais separados dos vídeos da turma.",
            "6.2. Respeito mútuo, zero spam e zero correntes. Foco nos treinos e no incentivo entre participantes.",
            "6.3. A organização pode advertir ou remover quem descumprir as regras de convivência.",
        ]),
        ("7. Do uso de imagem", [
            "7.1. O aceite no cadastro autoriza o uso dos vídeos para acompanhamento, conferência, divulgações e compilações do projeto.",
            "7.2. Quem não desejar aparecer em compilações deve comunicar a organização, sem prejuízo do acompanhamento individual.",
        ]),
        ("8. Da segurança física e da responsabilidade", [
            "8.1. Cada participante respeita seus limites, adapta movimentos e interrompe o exercício diante de desconforto.",
            "8.2. Recomenda-se avaliação médica antes de iniciar ou intensificar treinos, especialmente com condições pré-existentes.",
            "8.3. O VIS SPHURA não substitui orientação médica, fisioterapêutica ou de profissional de educação física presencial.",
        ]),
        ("9. Das premiações", [
            "9.1. A vitrine inclui livros, suplementos e itens cedidos por parceiros e apoiadores.",
            "9.2. A participação é gratuita e depende do cumprimento dos critérios do ciclo e da conferência na planilha de controle.",
            "9.3. Quantidade, distribuição e logística dos prêmios são definidas pela organização e comunicadas nos avisos oficiais.",
        ]),
        ("10. Do certificado e das medalhas", [
            "10.1. Ao concluir os 30 dias, o participante recebe o <b>Certificado de Participação e Vitória</b> e a <b>medalha eletrônica</b>, gratuitos.",
            "10.2. A medalha física é opcional e custeada à parte (produção, envio e taxa operacional).",
            "10.3. A emissão oficial é feita após conferência na aba <b>Premiacao_Certificados</b>; a prévia do site é ilustrativa.",
        ]),
        ("11. Do controle e do longo prazo", [
            "11.1. O acompanhamento usa as abas <b>Cadastros_Aceite</b>, <b>Controle_30_Dias</b> (D01 a D30) e <b>Premiacao_Certificados</b>.",
            "11.2. Os marcos de Bimestre, Trimestre, Semestre e Ano são reconhecidos com destaque próprio.",
        ]),
        ("12. Disposições finais", [
            "12.1. Este regulamento pode ser ajustado para melhorar a experiência da turma; alterações são comunicadas nos avisos oficiais.",
            "12.2. Em caso de dúvida, fale com a organização pelo WhatsApp informado no site.",
        ]),
    ]
    for titulo, paragrafos in secoes_restantes:
        story.append(Paragraph(titulo, est["h2"]))
        for texto in paragrafos:
            story.append(Paragraph(texto, est["corpo"]))

    story.append(Spacer(1, 10))
    story.append(Paragraph(CREDITO + " — Uracan é creditada como autora do projeto e do site, não como patrocinadora.", est["credito"]))
    doc.build(story, onFirstPage=rodape, onLaterPages=rodape)
    return destino


def gerar_midia_kit():
    est = estilos()
    destino = ROOT / "midia-kit.pdf"
    doc = SimpleDocTemplate(
        str(destino), pagesize=A4,
        leftMargin=40, rightMargin=40, topMargin=42, bottomMargin=56,
        title="VIS SPHURA — Mídia Kit Comercial",
        author="Uracan Marketing Multimídia",
    )
    story = cabecalho_documento(
        est,
        "Mídia Kit — Patrocine a forja diária",
        "VIS SPHURA — Força &amp; Forja Diária · Apresentação comercial de 1 página",
    )
    story.append(Paragraph(
        "Projeto <b>gratuito</b> de treino com acompanhamento por WhatsApp, vídeos diários e premiações reais. "
        "O participante conquista 1 dia, 1 semana, 15 dias e 1 mês — com reconhecimento maior em Bimestre, "
        "Trimestre, Semestre e Ano.", est["corpo"]))

    story.append(Paragraph("Por que apoiar", est["h2"]))
    story.append(Table([
        [Paragraph("<b>Apoio direto</b><br/>Rotina saudável com presença constante da marca junto a uma comunidade engajada.", est["celula"]),
         Paragraph("<b>Diferencial</b><br/>Validação humana por vídeo e prêmios que chegam às mãos de quem conclui o ciclo.", est["celula"])],
        [Paragraph("<b>Visibilidade</b><br/>Página de patrocinadores, faixa fixa no site, avisos do grupo e materiais do ciclo.", est["celula"]),
         Paragraph("<b>Benefício real</b><br/>Livros, suplementos, brindes e cupons com o nome do parceiro divulgado.", est["celula"])],
    ], colWidths=[245, 245], hAlign="LEFT", style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8F6FC")),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ])))

    story.append(Paragraph("Cotas de apoio", est["h2"]))
    story.append(tabela([
        ["Cota", "Contrapartidas", "Valores"],
        ["Apoio pontual", "Doação de prêmios; nome citado no site e no grupo.", "A combinar"],
        ["Prata", "Card na página, benefício para a turma e espaço na faixa fixa.", "A combinar"],
        ["Ouro", "Card em destaque, cupom/benefício, faixa fixa e menção nos avisos.", "A combinar"],
        ["Especial", "Posição principal, destaque máximo na faixa e associação aos marcos.", "A combinar"],
    ], [95, 320, 75], est))

    story.append(Paragraph("Entregáveis", est["h2"]))
    story.append(Paragraph("Logo na página · Faixa fixa · Cupom/benefício · Menção no grupo · Relatório do ciclo", est["corpo"]))

    story.append(Paragraph("Contato comercial", est["h2"]))
    story.append(Paragraph(
        "Fale com a <b>organização do VIS SPHURA</b> pelo WhatsApp <b>11 98002-7861</b> para receber a "
        "apresentação, negociar cota ou doar prêmios. Valores e benefícios são definidos de comum acordo.", est["corpo"]))
    story.append(Paragraph(
        "A Uracan Marketing Multimídia é creditada como autora do projeto e do site — não como patrocinadora ou cota comercial.", est["corpo"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph(CREDITO, est["credito"]))

    doc.build(story, onFirstPage=rodape, onLaterPages=rodape)
    return destino


def main():
    for caminho in (gerar_regulamento(), gerar_midia_kit()):
        print(f"Gerado: {caminho} ({caminho.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
