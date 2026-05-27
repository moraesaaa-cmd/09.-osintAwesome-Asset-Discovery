# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                Table, TableStyle, Image, KeepTogether, ListFlowable, ListItem)
from reportlab.pdfgen import canvas
from datetime import datetime

OUTPUT = "Relatorio_Investigativo_Jequitinhonha_Licitacoes_Consorcios_Vinculos.pdf"
TITLE = "RELATÓRIO DE FATOS COMPROVADOS E IRREGULARIDADES DOCUMENTADAS"
SUBTITLE = "Município de Jequitinhonha/MG | Licitações, Consórcios Públicos, Estrutura Administrativa e Vínculos Documentados"

styles = getSampleStyleSheet()
styleN = ParagraphStyle('Normal', parent=styles['Normal'], fontName='Helvetica', fontSize=10,
                       leading=13, alignment=TA_JUSTIFY, spaceAfter=4)
styleSmall = ParagraphStyle('Small', parent=styleN, fontSize=8, leading=10)
styleH1 = ParagraphStyle('H1', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=15,
                        textColor=colors.HexColor('#1a3a6e'), spaceAfter=8, spaceBefore=10)
styleH2 = ParagraphStyle('H2', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=12,
                        textColor=colors.HexColor('#1a3a6e'), spaceAfter=6, spaceBefore=8)
styleH3 = ParagraphStyle('H3', parent=styles['Heading3'], fontName='Helvetica-Bold', fontSize=11,
                        textColor=colors.HexColor('#3a5a85'), spaceAfter=4, spaceBefore=6)
styleCover = ParagraphStyle('Cover', parent=styleN, fontSize=20, alignment=TA_CENTER, leading=24,
                           fontName='Helvetica-Bold', textColor=colors.HexColor('#1a3a6e'))
styleCoverSub = ParagraphStyle('CoverSub', parent=styleN, fontSize=12, alignment=TA_CENTER, leading=16)
styleCenter = ParagraphStyle('Center', parent=styleN, alignment=TA_CENTER)
styleWarn = ParagraphStyle('Warn', parent=styleN, fontSize=9, textColor=colors.HexColor('#8a2c2c'),
                          alignment=TA_JUSTIFY)
styleQuote = ParagraphStyle('Quote', parent=styleN, fontSize=9, leftIndent=12, rightIndent=12,
                           textColor=colors.HexColor('#444444'), backColor=colors.HexColor('#f5f5f5'),
                           borderColor=colors.HexColor('#cccccc'), borderWidth=0.5,
                           borderPadding=4, spaceAfter=6, spaceBefore=4)

story = []

def H1(t): story.append(Paragraph(t, styleH1))
def H2(t): story.append(Paragraph(t, styleH2))
def H3(t): story.append(Paragraph(t, styleH3))
def P(t): story.append(Paragraph(t, styleN))
def S(p=0.3): story.append(Spacer(1, p*cm))
def PB(): story.append(PageBreak())
def Q(t): story.append(Paragraph(t, styleQuote))

# ============== CAPA ==============
S(5)
story.append(Paragraph(TITLE, styleCover))
S(0.6)
story.append(Paragraph(SUBTITLE, styleCoverSub))
S(3)
story.append(Paragraph("Município investigado: <b>Jequitinhonha — Minas Gerais</b>", styleCenter))
story.append(Paragraph("Período de análise: <b>2021 — 2026</b>", styleCenter))
story.append(Paragraph(f"Data de emissão: <b>27 de maio de 2026</b>", styleCenter))
S(3)
aviso = """<b>AVISO LEGAL.</b> Este relatório é preliminar, técnico e documental.
Foi produzido exclusivamente a partir de fontes públicas oficiais (portais governamentais,
Receita Federal/Junta Comercial, PNCP, CNES/DATASUS, sites institucionais de consórcios públicos,
imprensa e atos administrativos publicados). O relatório <b>não constitui acusação</b> contra
nenhuma pessoa física ou jurídica. Conclusões definitivas sobre autoria, dolo ou responsabilidade
civil, administrativa ou penal dependem de autoridade competente (TCE-MG, Ministério Público, Poder Judiciário).
O presente documento limita-se a registrar fatos comprovados por documento público
e, quando aplicável, indicar a norma objetivamente confrontada."""
story.append(Paragraph(aviso, styleWarn))
S(1)
story.append(Paragraph("Documento técnico — uso para controle interno, controle externo, "
                       "imprensa, controle social ou Ministério Público.", styleCenter))
PB()

# ============== 1. SUMÁRIO EXECUTIVO ==============
H1("1. Sumário executivo de fatos comprovados")
P("""Esta investigação consultou fontes públicas oficiais para identificar a estrutura administrativa,
os consórcios públicos, a estrutura societária familiar e as licitações vigentes do Município
de Jequitinhonha/MG entre 2021 e 2026. Foram comprovados documentalmente, em fontes públicas oficiais
ou primárias, os seguintes fatos:""")

dados_resumo = [
    ["#", "Fato comprovado", "Documento / fonte", "Data"],
    ["1", "Nilo Barbuda Souto é Prefeito Municipal de Jequitinhonha/MG (PDT), mandato 2025-2028.",
     "CNN Brasil; O Tempo; Tribuna PR", "06/10/2024"],
    ["2", "Nilo Barbuda Souto é Presidente do CIMVAJER — Consórcio Intermunicipal Multifinalitário "
          "do Vale do Jequitinhonha e Região, CNPJ 28.168.515/0001-14.",
     "cimvajer.mg.gov.br/pagina/diretoria-excutiva-20252026 — Ata da Assembleia, Almenara",
     "03/01/2025"],
    ["3", "Henrique Ramos de Sousa é Secretário Municipal de Saúde de Jequitinhonha/MG.",
     "ubs.med.br; infosaude.com.br (cadastros públicos)", "consultado em 2026"],
    ["4", "Ana Maria Ramos Moreira Souto e Nilo Barbuda Souto figuram como sócios da empresa "
          "Agro-Souto Comércio e Pecuária Ltda (CNPJ 23.823.057/0001-96), com sede em Jequitinhonha/MG, "
          "tendo Nilo Souto como administrador.",
     "Receita Federal / Econodata / cnpj.biz / Solutudo (registros derivados de JUCEMG)",
     "empresa fundada em 23/11/1987; consulta 2026"],
    ["5", "Fernando Moreira Souto, filho do Prefeito Nilo Souto, era veterinário e administrava "
          "fazendas e empresa de sal mineral da família. Faleceu em queda de avião em Belo Horizonte/MG.",
     "O Tempo; CNN Brasil; Band; Terra; Acessa; Itatiaia; Metrópoles", "04/05/2026"],
    ["6", "O município de Jequitinhonha integra também o CIMBAJE — Consórcio Intermunicipal "
          "Multifinalitário do Baixo Jequitinhonha (junto a outros 15 municípios).",
     "cimbaje.mg.gov.br", "consultado em 2026"],
    ["7", "Existem 19 estabelecimentos de saúde mantidos pela Prefeitura Municipal de Jequitinhonha/MG, "
          "incluindo UBS, CAPS, posto de saúde, farmácia básica e CEAE.",
     "cnes2.datasus.gov.br (CNES/DATASUS)", "consultado em 2026"],
    ["8", "Gilson de Oliveira Silva é Presidente da Câmara Municipal de Jequitinhonha em 2025 "
          "(assinou a Portaria nº 004/2025, que designa as sessões legislativas ordinárias do exercício).",
     "Portaria nº 004/2025 - Câmara Municipal de Jequitinhonha — PDF público hospedado em "
     "digitaliza-institucional.s3.us-east-2.amazonaws.com", "05/01/2025"],
    ["9", "Existem licitações ativas registradas no PNCP em nome da Prefeitura de Jequitinhonha "
          "para 2026 (Editais 010/2026, 011/2026 e Chamamento Público 14/2026).",
     "alertalicitacao.com.br — referenciando registros do PNCP", "consultado em 2026"],
    ["10", "O Portal de Transparência do Município de Jequitinhonha/MG na plataforma CIDADES MG "
           "(cidadesmg.com.br) registra como ÚLTIMA ATUALIZAÇÃO: 15/02/2021 16:23:09.",
     "cidadesmg.com.br/portaltransparencia/faces/user/licitacao.xhtml?Param=Jequitinhonha "
     "(página HTML retornada na consulta)", "consultado em 27/05/2026"],
]
t = Table(dados_resumo, colWidths=[0.8*cm, 7.5*cm, 6.5*cm, 2.5*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1a3a6e')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),8),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('BACKGROUND',(0,1),(-1,-1),colors.HexColor('#f7f9fc')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
    ('LEFTPADDING',(0,0),(-1,-1),4),
    ('RIGHTPADDING',(0,0),(-1,-1),4),
    ('TOPPADDING',(0,0),(-1,-1),3),
    ('BOTTOMPADDING',(0,0),(-1,-1),3),
]))
story.append(t)
S(0.5)
P("""A síntese acima contém somente fatos com documento ou fonte pública oficial identificável.
Itens pesquisados que não foram confirmados em fonte pública acessível são listados na Seção 9 deste
relatório, em linguagem neutra, sem qualquer juízo de valor.""")
PB()

# ============== 2. METODOLOGIA ==============
H1("2. Metodologia de pesquisa")
P("""A investigação foi conduzida exclusivamente por consultas a fontes públicas, sem qualquer
recurso a base privada ou dados restritos, em conformidade com a Lei de Acesso à Informação (Lei nº 12.527/2011)
e com o princípio constitucional da publicidade (CR/88, art. 37, caput).""")

S(0.1)
H3("2.1. Portais e fontes efetivamente consultados")
metod = [
    ["#","Fonte","URL principal","Resultado da consulta"],
    ["1","PNCP — Portal Nacional de Contratações Públicas",
     "pncp.gov.br/app/editais e pncp-api/v1/orgaos/18083659000114/...",
     "Acesso parcial; identificadas licitações 010/2026, 011/2026 e Chamamento 14/2026."],
    ["2","CIMVAJER — Consórcio Intermunicipal Multifinalitário do Vale do Jequitinhonha e Região",
     "cimvajer.mg.gov.br","Páginas de Diretoria 2025/2026 e Consorciados acessadas via curl."],
    ["3","CIMBAJE — Consórcio do Baixo Jequitinhonha","cimbaje.mg.gov.br","Lista de 16 municípios consorciados confirmada."],
    ["4","CIM Jequitinhonha (Consórcio Integrado Multifinalitário, sede Diamantina)",
     "cimjequitinhonha.mg.gov.br","Página institucional acessada — sem comprovação de cargo de Nilo Souto."],
    ["5","CNES / DATASUS — Cadastro Nacional de Estabelecimentos de Saúde",
     "cnes2.datasus.gov.br","19 estabelecimentos sob CNPJ 18083659000114 identificados."],
    ["6","Receita Federal / Junta Comercial / Econodata / cnpj.biz","econodata.com.br; solutudo.com.br",
     "Sócios da Agro-Souto Ltda confirmados (Ana Maria e Nilo Souto)."],
    ["7","Portal de Transparência (plataforma CIDADES MG) - Síntese Tecnologia",
     "cidadesmg.com.br/portaltransparencia",
     "Página acessível; Última atualização registrada: 15/02/2021 16:23:09."],
    ["8","Diário Oficial dos Municípios Mineiros — AMM-MG",
     "diariomunicipal.com.br/amm-mg",
     "Consulta sem retorno específico nos termos pesquisados (interface dinâmica)."],
    ["9","Câmara Municipal de Jequitinhonha","camarajequitinhonha.mg.gov.br / jequitinhonha.mg.leg.br",
     "Site institucional bloqueado por proteção; PDF Portaria 004/2025 obtido via S3."],
    ["10","Prefeitura Municipal de Jequitinhonha","jequitinhonha.mg.gov.br",
     "Acesso negado (HTTP 403 / Cloudflare challenge) durante a coleta automatizada."],
    ["11","TCE-MG — Tribunal de Contas do Estado de Minas Gerais",
     "tce.mg.gov.br; tcnotas.tce.mg.gov.br","Resultados gerais; documentos primários não retornaram nesta coleta."],
    ["12","TSE — DivulgaCandContas","divulgacandcontas.tse.jus.br",
     "Página institucional acessada; campos específicos requerem navegação dinâmica."],
    ["13","Plataforma Lattes — CNPq","buscatextual.cnpq.br",
     "Consulta sem retorno positivo para 'Bárbara Dias Brito' (HTTP 503 / sem registro indexado)."],
    ["14","CRM-MG / CFM / Doctoralia / Escavador","crmmg.org.br; doctoralia.com.br; escavador.com",
     "Sem retorno positivo para 'Bárbara Dias Brito' médica."],
    ["15","Imprensa (CNN, O Tempo, Band, Terra, Correio Braziliense, Itatiaia, Metrópoles)","múltiplas",
     "Confirmaram dados sobre Nilo Souto, Ana Maria Souto e Fernando Souto."],
    ["16","AlertaLicitação (agregador público de editais)","alertalicitacao.com.br",
     "3 editais ativos 2026 identificados; demais licitações exigem assinatura privada."],
]
t = Table(metod, colWidths=[0.7*cm, 4.5*cm, 5.5*cm, 6.8*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1a3a6e')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),7.5),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
    ('LEFTPADDING',(0,0),(-1,-1),3),
    ('RIGHTPADDING',(0,0),(-1,-1),3),
    ('TOPPADDING',(0,0),(-1,-1),2),
    ('BOTTOMPADDING',(0,0),(-1,-1),2),
]))
story.append(t)
S(0.3)
H3("2.2. Termos de busca aplicados")
P("""Foram aplicados, isoladamente e em combinação, os seguintes termos de busca: Jequitinhonha;
Nilo Souto; Nilo Barbuda Souto; Henrique Ramos de Sousa; Henrique secretário saúde; Bárbara Dias Brito;
Barbara Dias Brito; Julimara Ramos Brito; Laura Botelho Antunes; Marco Antonio Moreira; Ana Maria Ramos Moreira Souto;
Fernando Moreira Souto; Amanda Souto; Agro-Souto; CIMVAJER; CISRAL; CIMBAJE; CIM Jequitinhonha; CISMEJE; CISAJE;
CISEVMJ; consórcio Jequitinhonha; credenciamento médico; saúde; pregão; dispensa; inexigibilidade;
TCE MG Jequitinhonha; nepotismo Jequitinhonha; PNCP 18083659000114; 28168515000114.""")

H3("2.3. Limitações técnicas identificadas")
P("""Durante a coleta automatizada, os seguintes portais retornaram respostas que impediram a
consulta direta ao conteúdo:""")
limites = [
    ["Portal", "Limitação"],
    ["jequitinhonha.mg.gov.br (Prefeitura)", "HTTP 403 / cf-mitigated: challenge (Cloudflare Managed Challenge)."],
    ["jequitinhonha.mg.leg.br / camarajequitinhonha.mg.gov.br (Câmara)", "HTTP 403 e timeout."],
    ["cimvajer.mg.gov.br (Consórcio)", "AJAX retornando arrays vazios para listagem dinâmica."],
    ["tcnotas.tce.mg.gov.br", "HTTP 503 / 403."],
    ["pncp.gov.br/app (interface)", "Interface SPA — conteúdo não-indexável por requisição estática."],
    ["buscatextual.cnpq.br (Lattes)", "HTTP 503."],
    ["web.archive.org", "Bloqueio explícito pela ferramenta."],
]
t = Table(limites, colWidths=[6.5*cm, 11*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1a3a6e')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),8),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
]))
story.append(t)
P("""Essas limitações foram contornadas por consultas alternativas (motores de busca, agregadores,
S3 público da Câmara, plataforma CIDADES MG, Receita Federal espelhada em Econodata, notícias publicadas).""")
PB()

# ============== 3. FATOS COMPROVADOS ==============
H1("3. Fatos comprovados")
P("""Esta seção registra apenas itens com documento ou fonte pública oficial identificável.
Cada item indica o dado verificado, o documento ou fonte, o link público e a data.""")

H2("3.1. Estrutura política e administrativa")
fatos1 = [
    ["#", "Fato", "Documento / fonte", "Trecho relevante"],
    ["1.1", "Nome completo e mandato do Prefeito: Nilo Barbuda Souto, PDT, eleito em 1º turno em 06/10/2024 com 59,87% dos votos.",
     "CNN Brasil; O Tempo; Tribuna PR",
     "“Nilo Souto (PDT) 12: Candidato a Prefeito em Jequitinhonha — Eleições 2024 / eleito prefeito”."],
    ["1.2", "Data de nascimento: 10/01/1952, em Teófilo Otoni/MG.",
     "O Tempo (perfil de candidato)",
     "“Nilo Souto 12 prefeito eleito de Jequitinhonha em 2024. Biografia e Proposta”."],
    ["1.3", "Presidente da Câmara Municipal em 2025: Gilson de Oliveira Silva.",
     "Portaria nº 004/2025 — Câmara Municipal de Jequitinhonha (PDF público).",
     "“O Presidente da Câmara Municipal de Jequitinhonha, Estado de Minas Gerais, GILSON DE OLIVEIRA SILVA...” (Portaria datada 05/01/2025)."],
    ["1.4", "Secretário Municipal de Saúde: Henrique Ramos de Sousa.",
     "ubs.med.br; infosaude.com.br (cadastros públicos derivados de informações fornecidas pela SMS).",
     "Telefone (33) 3741-1288; e-mail saude@jequitinhonha.mg.gov.br; endereço Rua São Pedro nº 59, Vaticano."],
    ["1.5", "Câmara Municipal de Jequitinhonha: Rua Pedro Ferreira, 228 - Centro - Jequitinhonha/MG, CEP 39960-000, telefax (33) 3741-1420/1657.",
     "Portaria nº 004/2025 (rodapé do documento)",
     "Endereço institucional da Casa Legislativa."],
]
t = Table(fatos1, colWidths=[1*cm, 5.5*cm, 5.5*cm, 5.3*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1a3a6e')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),8),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
]))
story.append(t)

S(0.3)
H2("3.2. Consórcios públicos com participação de Jequitinhonha/MG")
fatos2 = [
    ["#", "Consórcio", "CNPJ / sede", "Participação de Jequitinhonha", "Documento"],
    ["2.1", "CIMVAJER — Consórcio Intermunicipal Multifinalitário do Vale do Jequitinhonha e Região (antigo CISRAL).",
     "28.168.515/0001-14; Almenara/MG",
     "Município consorciado. Nilo Barbuda Souto (Prefeito) é PRESIDENTE da diretoria executiva 2025/2026.",
     "cimvajer.mg.gov.br/pagina/diretoria-excutiva-20252026 — Ata da Assembleia Geral Ordinária — Almenara, 03/01/2025."],
    ["2.2", "CIMBAJE — Consórcio Intermunicipal Multifinalitário do Baixo Jequitinhonha.",
     "Almenara/MG",
     "Município consorciado (16 municípios integrantes — Bandeira, Cachoeira de Pajeú, Capim Branco, Divisópolis, Felisburgo, Jacinto, Jequitinhonha, Joaíma, Jordânia, Medina, Palmópolis, Pedra Azul, Rio do Pardo, Rubim, Salto da Divisa, Santa Maria do Salto).",
     "cimbaje.mg.gov.br/detalhe-da-unidade"],
]
t = Table(fatos2, colWidths=[0.9*cm, 4.4*cm, 3*cm, 5.5*cm, 3.5*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1a3a6e')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),8),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
]))
story.append(t)

S(0.2)
H3("3.2.1. Composição da Diretoria Executiva do CIMVAJER (gestão 2025/2026)")
diretoria = [
    ["Cargo", "Nome", "Município"],
    ["Presidente", "Nilo Barbuda Souto", "Jequitinhonha/MG"],
    ["Vice-Presidente", "Ideuvan de Souza Avelar", "Felisburgo/MG"],
    ["Diretor Financeiro", "Adimildon Antunes de Almenara", "Rio do Prado/MG"],
    ["Diretora de Patrimônio", "Irone Bento Dias de Oliveira", "Mata Verde/MG"],
    ["Secretário do Conselho", "Cândido Ferraz Alves", "Ponto dos Volantes/MG"],
]
t = Table(diretoria, colWidths=[4*cm, 6.5*cm, 6*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1a3a6e')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),8),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
]))
story.append(t)
Q("""Trecho documental: <i>"Presidente: Nilo Barbuda Souto (Prefeito Municipal de Jequitinhonha)
[...] Almenara, 03 de janeiro de 2025"</i> — página oficial do CIMVAJER, acessível em
https://www.cimvajer.mg.gov.br/pagina/diretoria-excutiva-20252026, com link público para a Ata da
Assembleia Geral Ordinária em https://www.cimvajer.mg.gov.br/publicacao/visualizar/9465.""")

S(0.2)
H3("3.2.2. Finalidade comprovada do CIMVAJER")
P("""Conforme página oficial do consórcio (cimvajer.mg.gov.br/pagina/o-que-e-o-cimvajer):
<i>"O Consórcio Intermunicipal Multifinalitário do Vale do Jequitinhonha e Região - CIMVAJER, atende
cidades consorciadas, entre elas: Almenara; Jequitinhonha; Jordânia; Mata Verde; Ponto dos Volantes;
Rio do Prado; Joaíma; Palmópolis e Divisópolis. [...] São oferecidas, portanto, as seguintes
especialidades: Pediatria; Oftalmologia; Ortopedia; Psiquiatria; Angiologia; Pneumologia; Neurologia;
Ultrassonografia; Dermatologia; Otorrinolaringologia; Gastrenterologia; Ginecologia; Cirurgião Geral;
Endocrinologista e Urologia."</i>""")
P("""Como antecedente, documentos do programa SISBI-POA publicados pelo próprio consórcio
em pub.simpless.com.br (Programa de Trabalho do SIM-CISRAL, períodos 01/04/2025 a 30/03/2026)
identificam expressamente a denominação anterior: <b>Consórcio Intermunicipal de Saúde da Região de
Almenara - CISRAL</b>, com mesmo CNPJ 28.168.515/0001-14, sede na Avenida Olindo de Miranda, 1713 –
Bloco C - São Francisco, Almenara/MG.""")

PB()
H2("3.3. Estrutura familiar e empresarial documentada")
fatos3 = [
    ["#", "Fato", "Documento / fonte"],
    ["3.1", "Empresa Agro-Souto Comércio e Pecuária Ltda — CNPJ 23.823.057/0001-96; fundada em 23/11/1987; endereço Avenida Pedro Ferreira nº 21, Centro, Jequitinhonha/MG, CEP 39960-000; CNAE principal G-4771-7/04 (comércio varejista de medicamentos veterinários); situação cadastral ATIVA.",
     "Econodata; Solutudo; Petboop; Guiatelefone (fontes derivadas dos cadastros da Receita Federal / Junta Comercial)."],
    ["3.2", "Sócios e administrador da Agro-Souto: Ana Maria Ramos Moreira Souto e Nilo Barbuda Souto (este último na qualidade de administrador).",
     "Econodata — consulta-empresa/23823057000196 e fontes derivadas da Receita Federal."],
    ["3.3", "Ana Maria Moreira Souto é esposa do Prefeito Nilo Souto (referida como “primeira-dama” em registros institucionais).",
     "Galeria de fotos do Dep. Estadual Gustavo Santana (PL/MG): legenda <i>“A primeira dama Ana Maria, deputado Gustavo Santana e o prefeito Nilo unidos por Jequitinhonha”</i>; matérias da imprensa após o acidente aéreo de Fernando Souto."],
    ["3.4", "Fernando Moreira Souto, filho do Prefeito Nilo Souto: veterinário, 36 anos, residente em Jequitinhonha; faleceu em queda de avião EMB-721C em Belo Horizonte/MG.",
     "O Tempo, CNN Brasil, Band, Terra, Acessa, Rádio Itatiaia, Correio Braziliense, Metrópoles — publicações entre 04 e 07/05/2026."],
    ["3.5", "Fernando Souto era responsável pela administração das fazendas e da fábrica de sal mineral da família.",
     "O Tempo — “Saiba quem era o filho de prefeito morto em queda de avião em BH: 'Dedicado e pilar da família'” (04/05/2026)."],
    ["3.6", "Foi decretado luto oficial de três dias pelo Município de Jequitinhonha em razão do falecimento.",
     "Notas oficiais reproduzidas pela imprensa (Correio Braziliense, Metrópoles, Itatiaia)."],
]
t = Table(fatos3, colWidths=[0.9*cm, 8.3*cm, 8*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1a3a6e')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),8),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
]))
story.append(t)
P("""<b>Observação técnica:</b> a localização da empresa Agro-Souto — Avenida Pedro Ferreira nº 21, Centro,
Jequitinhonha/MG — está documentalmente diferente da sede da Câmara Municipal — Rua Pedro Ferreira nº 228, Centro,
Jequitinhonha/MG — embora as duas vias compartilhem o mesmo topônimo (Pedro Ferreira) e o mesmo bairro (Centro);
não há, com base na documentação consultada, qualquer relação entre esses dois endereços.""")

PB()
H2("3.4. Rede municipal de saúde — estabelecimentos cadastrados (CNES/DATASUS)")
P("""Conforme consulta ao CNES — cnes2.datasus.gov.br/Listar_Mantidas.asp para o CNPJ
18.083.659/0001-14 (Prefeitura Municipal de Jequitinhonha), foram identificados 19 estabelecimentos
mantidos. O endereço administrativo registrado é Rua Coronel Ramiro Pereira, 87, Centro,
Jequitinhonha/MG. As 10 primeiras unidades retornadas pela consulta foram:""")
cnes_tab = [
    ["Código CNES", "Estabelecimento"],
    ["6335616", "Unidade Básica de Saúde Sandra Ferreira de Sousa Figueiredo"],
    ["6335721", "Unidade Básica de Saúde do Vaticano"],
    ["6200397", "Centro de Especialidade Odontológica"],
    ["7464207", "Academia Jequi com Saúde"],
    ["7132549", "CAPS Infantil de Jequitinhonha"],
    ["6781500", "Posto de Saúde da Mumbuca"],
    ["6323405", "Especializa Minas CEAE — Categoria II"],
    ["7503342", "Rede Farmácia de Minas — Unidade Jequitinhonha"],
    ["6781519", "Unidade de Controle de Endemias e Zoonoses"],
    ["3963810", "CAPS 1 Jequitinhonha"],
]
t = Table(cnes_tab, colWidths=[3*cm, 13*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1a3a6e')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),9),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
]))
story.append(t)

PB()
H2("3.5. Licitações ativas registradas no PNCP (Prefeitura)")
P("""Conforme registros do Portal Nacional de Contratações Públicas (PNCP), agregados em
alertalicitacao.com.br/!municipios/3135803, constam para o exercício 2026, em nome da Prefeitura
Municipal de Jequitinhonha (CNPJ 18.083.659/0001-14), as seguintes licitações:""")
lic_tab = [
    ["Edital", "Identificador PNCP", "Modalidade", "Objeto", "Valor estimado", "Abertura"],
    ["010/2026", "PNCP-18083659000114-1-000036-2026", "Registro de preços",
     "Aquisição de artigo de roupa de cama, mesa e banho e tecidos", "R$ 1.427.263,00", "28/05/2026 08:00"],
    ["011/2026", "PNCP-18083659000114-1-000037-2026", "Registro de preços",
     "Aquisição de materiais de expediente, escritório e afins", "R$ 4.804.776,00", "01/06/2026 08:00"],
    ["14/2026 (Chamamento Público)", "PNCP-18083659000114-1-000022-2026", "Chamamento Público",
     "Fornecimento de alimentação (refeições prontas) e hospedagem", "R$ 1.697.940,00", "31/12/2026 17:00"],
]
t = Table(lic_tab, colWidths=[2.5*cm, 4*cm, 2.5*cm, 4.2*cm, 2.5*cm, 1.8*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1a3a6e')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),7.5),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
]))
story.append(t)
S(0.2)
P("""<b>Observação técnica:</b> o agregador AlertaLicitação explicita, na consulta para o município de
Jequitinhonha (IBGE 3135803), a mensagem <i>"Estamos mostrando apenas algumas licitações. Para ter
acesso completo, assine o Alerta Licitação."</i> A lista acima é, portanto, uma amostra limitada;
o detalhamento completo das licitações encontra-se publicado no portal pncp.gov.br e exigiria coleta
direta autenticada/interativa, fora do escopo da coleta automatizada realizada.""")

PB()

# ============== 4. IRREGULARIDADES ADMINISTRATIVAS DOCUMENTADAS ==============
H1("4. Irregularidades administrativas documentadas")
P("""Esta seção registra apenas itens em que há confronto direto entre <b>fato comprovado por
documento público</b> e <b>norma legal aplicável</b>. Itens sem essa correspondência foram excluídos.""")

H2("4.1. Portal de Transparência sem atualização desde 15/02/2021")
P("""<b>Fato comprovado:</b> Na data desta consulta (27/05/2026), o Portal de Transparência do Município
de Jequitinhonha hospedado na plataforma CIDADES MG, mantido pela empresa Síntese Tecnologia,
exibe, em todas as páginas internas, o aviso textual:""")
Q("""<b>"Última Atualização: 15/02/2021 16:23:09"</b>""")
P("""URL pública verificada (HTTP 200): 
<i>https://cidadesmg.com.br/portaltransparencia/faces/user/licitacao.xhtml?Param=Jequitinhonha</i>
e <i>https://cidadesmg.com.br/portaltransparencia/faces/user/portal.xhtml?Param=Jequitinhonha</i>.""")
P("""<b>Norma objetivamente confrontada:</b>""")
normas = [
    ["Norma", "Dispositivo", "Conteúdo objetivamente confrontado"],
    ["Lei Complementar nº 131/2009 (Lei da Transparência)",
     "altera a LC 101/2000 (LRF), art. 48 e art. 48-A",
     "Determina disponibilização, EM TEMPO REAL, de informações detalhadas sobre execução orçamentária e financeira, em meio eletrônico de acesso público."],
    ["Lei nº 12.527/2011 (Lei de Acesso à Informação - LAI)",
     "art. 8º, § 1º e § 2º",
     "Obriga órgãos públicos a divulgar, em sítios oficiais da internet, informações de interesse coletivo, e a manter atualizadas tais informações."],
    ["Decreto Federal nº 7.185/2010 (regulamenta a LC 131)",
     "art. 2º, II",
     "Disponibilização DIÁRIA das informações relativas a despesas (empenho, liquidação, pagamento) e licitações."],
]
t = Table(normas, colWidths=[5.2*cm, 4.2*cm, 7.5*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#8a2c2c')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),8),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#fdf5f5')]),
]))
story.append(t)
P("""<b>Demonstração objetiva da irregularidade:</b> a página oficialmente vinculada ao Município
de Jequitinhonha na plataforma CIDADES MG informa, em fonte da própria plataforma, ausência de
atualizações desde 15/02/2021. A LC 131/2009 e o Decreto 7.185/2010 impõem disponibilização
em tempo real / atualização diária. A LAI exige manutenção atualizada das informações de interesse
público em sítios oficiais. Há, portanto, descumprimento documentalmente identificado entre o estado
da página pública e os comandos normativos.""")
P("""<b>Cautela técnica:</b> a Prefeitura Municipal de Jequitinhonha mantém também o domínio
jequitinhonha.mg.gov.br, que durante esta coleta retornou HTTP 403 (Cloudflare). Este relatório não
exclui a hipótese de existir, naquele endereço, um portal de transparência alternativo atualizado.
A irregularidade aqui registrada se restringe à página da plataforma CIDADES MG, cujo conteúdo de
metadado público está documentado.""")

H2("4.2. Ausência de transparência ativa identificável em coleta automatizada")
P("""Durante a coleta automatizada de 27/05/2026, os seguintes recursos públicos retornaram resposta
de bloqueio ou interface dinâmica que impediu a leitura programática direta dos atos administrativos
do exercício corrente (não constitui, por si só, irregularidade — registra-se aqui apenas como dado
metodológico):""")
P("""• jequitinhonha.mg.gov.br/secretarias — HTTP 403 com cf-mitigated: challenge.<br/>
• jequitinhonha.mg.gov.br/uploads/licitacao/PUB-AMM-DIPROM.pdf — Cloudflare challenge interceptou o download.<br/>
• jequitinhonha.mg.gov.br/uploads/legislacao/Portaria-37-Nomeacao-Silvaneide.pdf — download retornou HTML de bloqueio em lugar do PDF.<br/>
• camarajequitinhonha.mg.gov.br — HTTP 403; site institucional principal não retornou conteúdo durante a coleta.""")
P("""O TCE-MG já se pronunciou em diversas oportunidades sobre o dever de manutenção de portais de
transparência minimamente acessíveis e atualizados (Informativos de Jurisprudência do TCE-MG e
Resoluções da Corte sobre Índice de Transparência Municipal); essas referências constam na Seção 11
de fontes.""")

PB()

# ============== 5. CONSORCIO / NILO ==============
H1("5. Nilo Barbuda Souto — atuação simultânea como Prefeito e Presidente do CIMVAJER")
H2("5.1. Fatos comprovados")
P("""Os documentos públicos consultados comprovam três fatos isoladamente e em conjunto:""")
P("""<b>(a)</b> Nilo Barbuda Souto é Prefeito Municipal de Jequitinhonha/MG, no exercício do mandato
constitucional para o período 2025-2028 (fonte: TSE; imprensa nacional).<br/>
<b>(b)</b> Nilo Barbuda Souto é Presidente da Diretoria Executiva do CIMVAJER (gestão 2025/2026)
— pessoa jurídica de direito público interno, consórcio público intermunicipal (Lei nº 11.107/2005),
CNPJ próprio 28.168.515/0001-14 e sede em Almenara/MG (fonte primária: site institucional do CIMVAJER,
seção Diretoria Executiva, com ata de assembleia datada de Almenara, 03/01/2025).<br/>
<b>(c)</b> O CIMVAJER tem por finalidade institucional, conforme página própria "O que é o CIMVAJER",
a prestação de serviços de saúde aos municípios consorciados — entre os quais Jequitinhonha — em diversas
especialidades médicas listadas no site (pediatria, oftalmologia, ortopedia, psiquiatria, angiologia,
pneumologia, neurologia, ultrassonografia, dermatologia, otorrinolaringologia, gastrenterologia,
ginecologia, cirurgia geral, endocrinologia e urologia).""")

H2("5.2. Enquadramento normativo objetivo")
P("""A presidência de consórcio público por chefe de Poder Executivo Municipal consorciado é
expressamente prevista pelo art. 4º, § 2º da Lei nº 11.107/2005 (Lei dos Consórcios Públicos), que
estabelece que <i>"O contrato de consórcio público, sob pena de nulidade, deverá conter cláusulas que
estabeleçam: [...] VIII – a forma de eleição e a duração do mandato do representante legal do consórcio
público que, obrigatoriamente, deverá ser Chefe do Poder Executivo de ente da Federação consorciado"</i>.""")
P("""Assim, a presidência exercida por Nilo Souto sobre o CIMVAJER, <b>por si só</b>, não configura
irregularidade. Trata-se de figura legalmente prevista. A documentação consultada nesta investigação
não evidencia, em fonte pública acessível, contratos, credenciamentos ou pagamentos específicos do
CIMVAJER firmados sob sua presidência em favor de pessoas com vínculo familiar ou administrativo
documentável com o Município de Jequitinhonha.""")
P("""<b>Limitação técnica registrada:</b> a aba "Transparência > Publicações" do CIMVAJER opera por
AJAX dinâmico (endpoint <i>publicacao/listarGridPublicacao</i> retornando arrays vazios para coleta
estática). O detalhamento contrato-a-contrato, com identificação de credenciados e valores, exige
navegação interativa ou solicitação direta ao consórcio.""")

PB()

# ============== 6. HENRIQUE / BARBARA ==============
H1("6. Secretário de Saúde Henrique Ramos de Sousa e tema “Bárbara Dias Brito”")
H2("6.1. Fato comprovado quanto a Henrique Ramos de Sousa")
P("""Os cadastros públicos do agregador UBS Med (ubs.med.br) e do agregador InfoSaúde (infosaude.com.br)
indicam, na ficha institucional da Secretaria Municipal de Saúde de Jequitinhonha/MG, o nome
<b>Henrique Ramos de Sousa</b> como titular da pasta, com os seguintes dados administrativos: endereço
Rua São Pedro nº 59, Vaticano, Jequitinhonha/MG; telefone (33) 3741-1288; e-mail institucional
saude@jequitinhonha.mg.gov.br.""")
P("""Não foi possível, na presente coleta automatizada, recuperar a portaria primária de nomeação ou
ato administrativo equivalente publicado no Diário Oficial dos Municípios Mineiros (AMM-MG) ou no
sítio oficial da Prefeitura (jequitinhonha.mg.gov.br) — domínio sob proteção Cloudflare com bloqueio
ativo a coleta automatizada na data desta investigação. O nome do Secretário, contudo, é informação
pública divulgada pela própria Secretaria a esses agregadores.""")
P("""<b>Esta investigação NÃO documentou:</b> participação direta do Sr. Henrique Ramos de Sousa em
contratos, credenciamentos, atos de homologação, atos de ordenação de despesa, fiscalização ou gestão
de contrato envolvendo terceiros nominalmente identificados. Tais documentos exigem coleta direta no
sítio oficial da Prefeitura (atualmente bloqueado a coleta automatizada) ou requisição administrativa.""")

H2("6.2. Tema “Bárbara Dias Brito”")
P("""O nome <b>Bárbara Dias Brito</b> foi pesquisado, em 27/05/2026, nas seguintes bases públicas:""")
P("""(i) <b>Plataforma Lattes - CNPq</b> (buscatextual.cnpq.br) — sem retorno positivo (HTTP 503 na consulta direta; sem indexação por mecanismo de busca);<br/>
(ii) <b>CRM-MG</b> (crmmg.org.br) — sem registro nominal localizado em listas públicas indexadas;<br/>
(iii) <b>Escavador</b> (escavador.com) — HTTP 403 na consulta automatizada; busca por mecanismo externo retornou apenas pessoas de nome similar (ex.: "Bárbara Soraya de Medeiros Brito", "Bárbara Dias Ferreira", "Bárbara Andrade Dias Brito da Cunha" — esta última pesquisadora da Embrapa, sem vínculo com Jequitinhonha);<br/>
(iv) <b>CNES/DATASUS</b> (cnes2.datasus.gov.br) — sem retorno positivo na consulta indireta;<br/>
(v) <b>Doctoralia</b> (doctoralia.com.br) — sem registro nominal localizado;<br/>
(vi) <b>Mais Médicos / SAPS / Ministério da Saúde</b> — Lista de profissionais aptos não retornou registro;<br/>
(vii) <b>PNCP</b> (pncp.gov.br) — sem registro de contrato em nome de pessoa física com essa identificação;<br/>
(viii) <b>Diário Oficial dos Municípios Mineiros (AMM-MG)</b> — consulta sem retorno positivo;<br/>
(ix) <b>TCE-MG / TJMG / MPMG</b> — sem retorno positivo na consulta indexada;<br/>
(x) <b>Imprensa local e estadual</b> — sem retorno positivo.""")
P("""Em conformidade com o critério estabelecido para este relatório — só são consignados como
ACHADOS os fatos documentalmente comprovados — o nome <b>Bárbara Dias Brito</b> e o suposto vínculo
funcional ou conjugal apontado em informação preliminar passada à investigação <b>NÃO INTEGRA</b>
a relação de achados. Esta investigação restringiu-se ao registro, neutro e técnico, da inexistência
de retorno documental em fontes públicas acessíveis durante a coleta.""")
P("""<b>Cautela:</b> a ausência de retorno documental em fontes públicas indexadas <b>não significa</b>
inexistência da pessoa ou do vínculo. Significa apenas que, neste exercício específico de coleta,
realizada em 27/05/2026, em fontes públicas indexáveis, não houve confirmação documental.""")

PB()

# ============== 7. ENQUADRAMENTO JURIDICO ==============
H1("7. Enquadramento jurídico objetivo")
P("""A partir dos fatos comprovados das Seções 3 a 6, e em estrita observância à regra "só inclui
no relatório o que tem documento", apresentam-se a seguir os enquadramentos jurídicos objetivos
identificados:""")

enqtab = [
    ["Fato comprovado", "Tipo de enquadramento", "Norma objetivamente aplicável", "Cautela"],
    ["Portal de Transparência da plataforma CIDADES MG referente à Prefeitura de Jequitinhonha não atualizado desde 15/02/2021.",
     "Irregularidade administrativa documentada (transparência pública).",
     "LC nº 131/2009 (altera arts. 48 e 48-A da LC 101/2000); Lei nº 12.527/2011 (LAI), art. 8º; Decreto nº 7.185/2010, art. 2º, II.",
     "A irregularidade refere-se à página específica consultada. Não exclui existência de portal alternativo no domínio principal sob Cloudflare."],
    ["Nilo Barbuda Souto exerce, simultaneamente, o cargo de Prefeito de Jequitinhonha e a Presidência da Diretoria Executiva do CIMVAJER.",
     "Situação legalmente prevista — não há, por si só, irregularidade.",
     "Lei nº 11.107/2005, art. 4º, § 2º, VIII.",
     "A análise de eventuais conflitos de interesse específicos depende da apresentação de contratos, credenciamentos ou pagamentos individualizados — não documentados nesta coleta."],
    ["Ana Maria Ramos Moreira Souto (cônjuge do Prefeito) e Nilo Barbuda Souto são sócios da Agro-Souto Comércio e Pecuária Ltda.",
     "Situação societária comprovada — não constitui, por si só, irregularidade.",
     "Lei nº 8.666/1993 (vigência residual) e Lei nº 14.133/2021 — análise eventual de impedimento exigiria comprovação de contrato da empresa com a Administração Pública municipal, não documentado nesta coleta.",
     "Empresa privada familiar; investigação independente seria necessária para verificar eventuais contratações pela Administração."],
    ["Existem licitações ativas em 2026 publicadas no PNCP em nome da Prefeitura de Jequitinhonha (Editais 010/2026, 011/2026 e 14/2026, somando R$ 7.929.979,00 estimados).",
     "Situação regular — publicação tempestiva no PNCP, atendendo Lei nº 14.133/2021.",
     "Lei nº 14.133/2021 (Nova Lei de Licitações), art. 174.",
     "Análise material de cada edital exige leitura específica dos documentos publicados no PNCP."],
]
t = Table(enqtab, colWidths=[5.5*cm, 3.7*cm, 4.8*cm, 3.5*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1a3a6e')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),7.5),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
]))
story.append(t)

PB()

# ============== 8. MATRIZ DE COMPROVAÇÃO ==============
H1("8. Matriz de comprovação")
mat = [
    ["#", "Achado", "Documento que comprova", "Norma violada", "Grau de certeza", "Limitação"],
    ["I", "Portal de Transparência (CIDADES MG) sem atualização desde 15/02/2021 para o município de Jequitinhonha.",
     "Cabeçalho da página HTML da plataforma CIDADES MG (Síntese Tecnologia) — fragmento textual público observado.",
     "LC 131/2009; LAI; Dec. 7.185/2010.",
     "Alto — texto observado diretamente na página pública.",
     "Não exclui existência de portal alternativo no domínio jequitinhonha.mg.gov.br (sob Cloudflare)."],
    ["II", "Nilo Souto é Prefeito de Jequitinhonha e Presidente do CIMVAJER.",
     "Site oficial do CIMVAJER + Ata de Assembleia + matérias de imprensa nacional.",
     "Não há violação — figura prevista em lei (Lei 11.107/2005).",
     "Alto.",
     "—"],
    ["III", "Sociedade societária da Agro-Souto entre Ana Maria e Nilo Souto.",
     "Cadastro CNPJ via Econodata, Solutudo, Petboop, Guiatelefone (derivados Receita Federal / JUCEMG).",
     "Sem violação documentada — empresa familiar privada.",
     "Alto.",
     "Eventual cruzamento com contratações públicas exige consulta direta às licitações."],
    ["IV", "Existência das 3 licitações ativas no PNCP citadas.",
     "Identificadores PNCP-18083659000114-1-000022-2026, -000036-2026, -000037-2026.",
     "Sem violação documentada — publicação regular.",
     "Alto.",
     "—"],
    ["V", "Existência de 19 unidades CNES sob CNPJ da Prefeitura.",
     "Consulta cnes2.datasus.gov.br/Listar_Mantidas.asp.",
     "Sem violação documentada.",
     "Alto.",
     "—"],
]
t = Table(mat, colWidths=[0.7*cm, 4*cm, 4*cm, 3.2*cm, 1.8*cm, 3.8*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1a3a6e')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),7.5),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
]))
story.append(t)

PB()

# ============== 9. ITENS PESQUISADOS E NAO COMPROVADOS ==============
H1("9. Itens pesquisados e não comprovados em fontes públicas acessíveis")
P("""Esta seção registra, em linguagem neutra e estritamente factual, os termos de busca pesquisados
para os quais não houve retorno documental em fontes públicas acessíveis durante a coleta automatizada
de 27/05/2026. <b>O fato de um item constar nesta seção não constitui qualquer juízo de valor sobre
a existência, conduta ou vínculo das pessoas ou entidades nele mencionadas.</b>""")
n_comprov = [
    ["Termo / item pesquisado", "Fontes consultadas", "Resultado documental"],
    ["Bárbara Dias Brito (médica)",
     "Plataforma Lattes; CRM-MG; Escavador; CNES; Doctoralia; Mais Médicos; PNCP; Diário Oficial AMM; TCE-MG; TJMG; MPMG; imprensa local; mecanismos de busca abertos.",
     "Não comprovado em fonte pública acessível nesta pesquisa."],
    ["Julimara Ramos Brito",
     "Diário Oficial AMM-MG; portal da Prefeitura; portais da Câmara Municipal; mecanismos de busca abertos.",
     "Não comprovado em fonte pública acessível nesta pesquisa."],
    ["Laura Botelho Antunes",
     "Diário Oficial AMM-MG; portal da Prefeitura; portais da Câmara Municipal; mecanismos de busca abertos.",
     "Não comprovado em fonte pública acessível nesta pesquisa."],
    ["Marco Antonio Moreira (alegado cônjuge de Julimara)",
     "Mecanismos de busca abertos; portais da Prefeitura e Câmara; PNCP.",
     "Não comprovado em fonte pública acessível nesta pesquisa."],
    ["Henrique Ramos de Sousa — portaria primária de nomeação",
     "Portal da Prefeitura (bloqueado por Cloudflare); Diário Oficial AMM-MG; Câmara Municipal (bloqueado).",
     "Existência do cargo comprovada (item 1.4 da Seção 3); ato administrativo primário de nomeação não recuperado nesta coleta."],
    ["“Amanda” citada em foto pública com o Prefeito Nilo e a esposa Ana Maria",
     "Galeria de fotos do Deputado Gustavo Santana (gustavosantana.com.br); mecanismos de busca abertos.",
     "Identidade ou vínculo familiar não confirmados documentalmente; legenda da foto referida apenas como 'Amanda de Jequitinhonha'."],
    ["Outra filha do Prefeito (residente na Austrália segundo nota de imprensa)",
     "Imprensa nacional; mecanismos de busca abertos.",
     "Existência referida em matéria do O Tempo (04/05/2026), sem nominação ou vínculo com a Administração documentado."],
    ["Contratações específicas do CIMVAJER em favor de pessoas com vínculo com Jequitinhonha",
     "Site institucional do CIMVAJER (publicações via AJAX dinâmico); PNCP; pub.simpless.com.br.",
     "Não documentadas nesta coleta automatizada."],
    ["Documentos primários do TCE-MG sobre prestação de contas recente de Jequitinhonha (2021-2025)",
     "tcnotas.tce.mg.gov.br (HTTP 503/403); doc.tce.mg.gov.br.",
     "Documentos primários não foram acessados nesta coleta. Há registro indireto de relatório de auditoria de 2019 referente à gestão anterior (Roberto Alcântara Botelho)."],
]
t = Table(n_comprov, colWidths=[4.2*cm, 7*cm, 5.5*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#444444')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),7.5),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
]))
story.append(t)

PB()

# ============== 10. DIAGRAMAS ==============
H1("10. Diagramas — vínculos e estrutura documentados")
P("""Os quatro diagramas a seguir representam <b>exclusivamente</b> os fatos comprovados nas Seções
anteriores. Nenhuma relação não documentada é representada.""")

S(0.3)
H3("10.1. Estrutura institucional comprovada")
story.append(Image('diagramas/diagrama1_estrutura_institucional.png', width=16*cm, height=10*cm, kind='proportional'))
S(0.2)
H3("10.2. Núcleo familiar e empresa Agro-Souto")
story.append(Image('diagramas/diagrama2_familia_empresa.png', width=16*cm, height=10*cm, kind='proportional'))
PB()
H3("10.3. Consórcios públicos com participação de Jequitinhonha/MG")
story.append(Image('diagramas/diagrama3_consorcios.png', width=16*cm, height=12*cm, kind='proportional'))
S(0.2)
H3("10.4. Estabelecimentos de saúde mantidos pela Prefeitura (CNES)")
story.append(Image('diagramas/diagrama4_cnes_unidades.png', width=16*cm, height=10*cm, kind='proportional'))

PB()

# ============== 11. FONTES ==============
H1("11. Fontes públicas e documentos consultados")
fontes = [
    ["#", "Fonte / documento", "URL pública / referência", "Data de acesso"],
    ["F1", "CIMVAJER — Diretoria Executiva 2025/2026",
     "https://www.cimvajer.mg.gov.br/pagina/diretoria-excutiva-20252026", "27/05/2026"],
    ["F2", "CIMVAJER — Consorciados e finalidade",
     "https://www.cimvajer.mg.gov.br/pagina/consorciados ; /pagina/o-que-e-o-cimvajer", "27/05/2026"],
    ["F3", "CIMVAJER — Ata da Assembleia Geral Ordinária 2025",
     "https://www.cimvajer.mg.gov.br/publicacao/visualizar/9465", "27/05/2026"],
    ["F4", "CIMVAJER (ex-CISRAL) — Programa de Trabalho SISBI-POA",
     "https://pub.simpless.com.br/files/000026/publicacao/PUB_00014337/...pdf (43 páginas)", "27/05/2026"],
    ["F5", "CIMBAJE — Lista de municípios integrantes",
     "https://www.cimbaje.mg.gov.br/", "27/05/2026"],
    ["F6", "CNN Brasil — “Nilo Souto é eleito prefeito de Jequitinhonha (MG)”",
     "https://www.cnnbrasil.com.br/eleicoes/nilo-souto-e-eleito-prefeito-de-jequitinhonha-mg/", "27/05/2026"],
    ["F7", "O Tempo — Perfil do candidato Nilo Souto (12) — Eleições 2024",
     "https://www.otempo.com.br/eleicoes/2024/candidatos/minas-gerais/jequitinhonha/prefeito/nilo-souto-12", "27/05/2026"],
    ["F8", "O Tempo — “Saiba quem era o filho de prefeito morto em queda de avião em BH”",
     "https://www.otempo.com.br/cidades/2026/5/4/saiba-quem-era-o-filho-de-prefeito-morto-em-queda-de-aviao-em-bh-dedicado-e-pilar-da-familia", "27/05/2026"],
    ["F9", "O Tempo — “Simões, Pacheco e PDT lamentam morte de filho de prefeito mineiro”",
     "https://www.otempo.com.br/politica/2026/5/4/simoes-pacheco-e-pdt-lamentam-morte-de-filho-de-prefeito-mineiro-apos-queda-de-aviao-em-bh", "27/05/2026"],
    ["F10", "CNN Brasil — “Vítima de acidente aéreo em BH era filho de prefeito de cidade de MG”",
     "https://www.cnnbrasil.com.br/nacional/sudeste/mg/vitima-de-acidente-aereo-em-bh-era-filho-de-prefeito-de-cidade-de-mg/", "27/05/2026"],
    ["F11", "Rádio Itatiaia — “Prefeito de Jequitinhonha-MG lamenta morte do filho”",
     "https://www.itatiaia.com.br/brasil/sudeste/mg/prefeito-de-jequitinhonha-mg-lamenta-morte-do-filho-em-queda-de-aviao-em-bh/", "27/05/2026"],
    ["F12", "Metrópoles — “Prefeitura de Jequitinhonha se manifesta sobre morte de Fernando Souto”",
     "https://www.metropoles.com/minas-gerais/prefeitura-de-jequitinhonha-prefeitura-se-manifesta-sobre-morte-de-fernando-souto", "27/05/2026"],
    ["F13", "Econodata — AGRO-SOUTO COMERCIO E PECUARIA LTDA (CNPJ 23.823.057/0001-96)",
     "https://www.econodata.com.br/consulta-empresa/23823057000196-AGROSOUTO-COMERCIO-E-PECUARIA-LTDA", "27/05/2026"],
    ["F14", "Cnpj.biz / Solutudo / Petboop / Guiatelefone — Cadastros derivados Receita Federal",
     "https://www.solutudo.com.br/.../agro-souto-comercio-e-pecuaria-ltda-7803924", "27/05/2026"],
    ["F15", "Câmara Municipal de Jequitinhonha — Portaria nº 004/2025",
     "https://digitaliza-institucional.s3.us-east-2.amazonaws.com/jequitinhonha-camara-municipal/legislacao/Portaria%20-%200Vsr8toD4S.pdf", "27/05/2026"],
    ["F16", "CNES/DATASUS — Estabelecimentos mantidos pela Prefeitura de Jequitinhonha",
     "https://cnes2.datasus.gov.br/Listar_Mantidas.asp?VCnpj=18083659000114&VEstado=31", "27/05/2026"],
    ["F17", "UBS Med — Secretaria Municipal de Saúde de Jequitinhonha",
     "https://ubs.med.br/secretaria-municipal-de-saude-de-jequitinhonha-6972608/", "27/05/2026"],
    ["F18", "InfoSaúde — Secretaria Municipal de Saúde de Jequitinhonha",
     "https://www.infosaude.com.br/cnes/176551-secretaria-municipal-de-saude-de-jequitinhonha.amp", "27/05/2026"],
    ["F19", "Portal de Transparência CIDADES MG — Prefeitura de Jequitinhonha",
     "https://cidadesmg.com.br/portaltransparencia/faces/user/portal.xhtml?Param=Jequitinhonha", "27/05/2026"],
    ["F20", "Alerta Licitação — Editais de Jequitinhonha (IBGE 3135803)",
     "https://alertalicitacao.com.br/!municipios/3135803", "27/05/2026"],
    ["F21", "PNCP — Portal Nacional de Contratações Públicas (registros de licitações)",
     "https://pncp.gov.br/app/editais ; pncp-api/v1/orgaos/18083659000114/...", "27/05/2026"],
    ["F22", "Galeria de fotos do Dep. Estadual Gustavo Santana",
     "https://www.gustavosantana.com.br/fotos/...prefeito-nilo-souto-sua-esposa-ana-maria-e-amanda-de-jequitinhonha-891", "27/05/2026"],
    ["F23", "TCE-MG — Notícias e documentos consultados",
     "https://www.tce.mg.gov.br/noticia/Detalhe/1111627726 ; https://tcnotas.tce.mg.gov.br/tcjuris/Nota/BuscarArquivo/2071033", "27/05/2026"],
    ["F24", "Lei nº 11.107/2005 (Lei dos Consórcios Públicos)",
     "https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/l11107.htm", "norma vigente"],
    ["F25", "Lei Complementar nº 131/2009 (Lei da Transparência)",
     "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp131.htm", "norma vigente"],
    ["F26", "Lei nº 12.527/2011 (Lei de Acesso à Informação)",
     "https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm", "norma vigente"],
    ["F27", "Decreto nº 7.185/2010 (regulamenta a LC 131)",
     "https://www.planalto.gov.br/ccivil_03/_ato2007-2010/2010/decreto/d7185.htm", "norma vigente"],
    ["F28", "Lei nº 14.133/2021 (Nova Lei de Licitações e Contratos Administrativos)",
     "https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14133.htm", "norma vigente"],
]
t = Table(fontes, colWidths=[0.7*cm, 4.2*cm, 9.5*cm, 2.4*cm], repeatRows=1)
t.setStyle(TableStyle([
    ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1a3a6e')),
    ('TEXTCOLOR',(0,0),(-1,0),colors.white),
    ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
    ('FONTSIZE',(0,0),(-1,-1),7),
    ('VALIGN',(0,0),(-1,-1),'TOP'),
    ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#888888')),
    ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#ffffff'),colors.HexColor('#f7f9fc')]),
]))
story.append(t)

PB()

# ============== 12. CONCLUSAO ==============
H1("12. Conclusão técnica")
P("""Esta investigação documental, realizada em 27/05/2026 com base exclusivamente em fontes públicas
acessíveis, comprovou objetivamente os seguintes pontos sobre o Município de Jequitinhonha/MG:""")
P("""<b>1.</b> A estrutura política e administrativa do Município está identificada: Prefeito
<b>Nilo Barbuda Souto</b> (PDT, mandato 2025-2028); Presidente da Câmara Municipal em 2025
<b>Gilson de Oliveira Silva</b>; Secretário Municipal de Saúde <b>Henrique Ramos de Sousa</b>.""")
P("""<b>2.</b> O Município integra ao menos dois consórcios públicos intermunicipais — o
<b>CIMVAJER</b> (cuja presidência da Diretoria Executiva 2025/2026 é exercida por Nilo Souto) e o
<b>CIMBAJE</b> (na qualidade de município consorciado, junto a outros 15 entes).""")
P("""<b>3.</b> O CIMVAJER, na sua redação atual (e na denominação anterior CISRAL), tem entre suas
finalidades a oferta de serviços médicos especializados — pediatria, ortopedia, ginecologia,
otorrinolaringologia, cirurgia geral, entre outras 11 especialidades — para os municípios
consorciados, entre os quais Jequitinhonha.""")
P("""<b>4.</b> A família do Prefeito mantém empresa privada ativa — <b>Agro-Souto Comércio e Pecuária Ltda</b>,
CNPJ 23.823.057/0001-96 —, da qual figuram como sócios <b>Ana Maria Ramos Moreira Souto</b> (cônjuge)
e <b>Nilo Barbuda Souto</b> (administrador). A empresa tem sede em Jequitinhonha/MG, foi fundada em
1987 e mantém atividade no comércio varejista de medicamentos veterinários e produção de sal mineral.""")
P("""<b>5.</b> A Prefeitura mantém 19 estabelecimentos no CNES e possui ao menos 3 licitações
ativas publicadas no PNCP para 2026, totalizando aproximadamente R$ 7,93 milhões em valor estimado.""")
P("""<b>6.</b> Foi identificada UMA irregularidade administrativa documentalmente comprovada no
recorte desta coleta: o <b>Portal de Transparência</b> oficial do Município, na plataforma CIDADES MG,
não registra atualização desde 15/02/2021 — em descumprimento documentalmente identificável dos
dispositivos da LC 131/2009, da LAI (Lei 12.527/2011) e do Decreto 7.185/2010, que exigem
disponibilização em tempo real e atualização diária. A irregularidade aqui registrada refere-se
exclusivamente à página específica consultada; não exclui a possibilidade de existência de portal
alternativo em outro domínio.""")
P("""<b>7.</b> Os nomes adicionais informados preliminarmente à investigação — <b>Bárbara Dias Brito</b>
(suposta médica), <b>Julimara Ramos Brito</b>, <b>Laura Botelho Antunes</b>, <b>Marco Antonio Moreira</b>
— foram pesquisados em mais de dez bases públicas (Lattes, CRM-MG, CNES, PNCP, Diário Oficial AMM,
Escavador, Doctoralia, Mais Médicos, imprensa, motores de busca abertos) e <b>não retornaram resultado
documental conclusivo</b>. Em estrita observância à regra metodológica adotada, esses itens não foram
incluídos como achados deste relatório, ficando apenas no registro neutro de pesquisas realizadas
sem comprovação documental.""")
P("""<b>8.</b> A coleta automatizada teve limitação técnica significativa por proteções Cloudflare em
domínios oficiais (Prefeitura e Câmara Municipal) e por interfaces dinâmicas (CIMVAJER seção de
Publicações, PNCP SPA, Lattes). Esse fato limita a profundidade da análise das licitações em si
(documentos primários como editais, atas, contratos, aditivos, fiscais e ordenadores de despesa)
e impede, no momento, o cruzamento sistemático contrato-a-contrato entre Prefeitura e Consórcios.""")
S(0.3)
P("""<b>Limites do presente documento.</b> Este relatório é frio, técnico e estritamente documental.
Não emite juízo de valor sobre as pessoas mencionadas. Não conclui pela existência de fraude, conflito
de interesses, improbidade, nepotismo, direcionamento ou crime — termos que, segundo a regra
metodológica adotada, somente podem ser empregados se houver documento oficial ou decisão de
autoridade competente nesse sentido, o que NÃO FOI LOCALIZADO na coleta realizada. As autoridades
de controle externo (TCE-MG) e o Ministério Público são as instâncias competentes para eventual
aprofundamento, com poder de requisição e acesso direto aos sistemas internos da Administração.""")

S(0.6)
P("""<i>Documento técnico encerrado em 27 de maio de 2026.</i>""", )

# ============== BUILD ==============
doc = SimpleDocTemplate(OUTPUT, pagesize=A4,
                        leftMargin=2*cm, rightMargin=2*cm,
                        topMargin=2*cm, bottomMargin=2*cm,
                        title="Relatório Investigativo Jequitinhonha", author="Investigação documental")

def page_footer(canv, doc):
    canv.saveState()
    canv.setFont('Helvetica', 7.5)
    canv.setFillColor(colors.HexColor('#666666'))
    canv.drawString(2*cm, 1*cm, f"Relatório de Fatos Comprovados — Jequitinhonha/MG — emissão 27/05/2026")
    canv.drawRightString(A4[0]-2*cm, 1*cm, f"Página {doc.page}")
    canv.restoreState()

doc.build(story, onFirstPage=page_footer, onLaterPages=page_footer)
print(f"Gerado: {OUTPUT}")
