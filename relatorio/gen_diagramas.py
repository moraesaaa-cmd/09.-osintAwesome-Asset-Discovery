import graphviz

# Grafo 1: Estrutura institucional comprovada
dot1 = graphviz.Digraph('estrutura_institucional', comment='Estrutura Institucional Jequitinhonha-MG',
                       format='png', graph_attr={'rankdir':'TB','bgcolor':'white','fontname':'Helvetica',
                                                  'label':'Estrutura institucional comprovada - Jequitinhonha/MG\\n(fontes: portais oficiais)',
                                                  'labelloc':'t','fontsize':'14'})
dot1.attr('node', fontname='Helvetica', fontsize='10')

# Nodes principais
dot1.node('PMJ', 'Prefeitura Municipal\\nde Jequitinhonha/MG\\nCNPJ 18.083.659/0001-14', shape='box', style='filled', fillcolor='#cce5ff')
dot1.node('NILO', 'Nilo Barbuda Souto\\nPrefeito (PDT)\\nMandato 2025-2028', shape='box', style='filled', fillcolor='#fff2cc')
dot1.node('CMJ', 'Câmara Municipal de\\nJequitinhonha/MG', shape='box', style='filled', fillcolor='#cce5ff')
dot1.node('GILSON', 'Gilson de Oliveira Silva\\nPresidente da Câmara\\n(Portaria 004/2025)', shape='box', style='filled', fillcolor='#fff2cc')
dot1.node('SMS', 'Secretaria Municipal\\nde Saúde', shape='box', style='filled', fillcolor='#e1d5e7')
dot1.node('HEN', 'Henrique Ramos de Sousa\\nSecretário Municipal\\nde Saúde', shape='box', style='filled', fillcolor='#fff2cc')
dot1.node('CIMVAJER', 'CIMVAJER\\nCNPJ 28.168.515/0001-14\\n(Almenara/MG)', shape='box', style='filled', fillcolor='#d5e8d4')
dot1.node('CIMBAJE', 'CIMBAJE\\n(Baixo Jequitinhonha)', shape='box', style='filled', fillcolor='#d5e8d4')

# Edges
dot1.edge('NILO', 'PMJ', label='dirige')
dot1.edge('PMJ', 'SMS', label='subordina')
dot1.edge('HEN', 'SMS', label='dirige')
dot1.edge('GILSON', 'CMJ', label='preside (2025)')
dot1.edge('NILO', 'CIMVAJER', label='preside (2025/2026)', color='red', fontcolor='red')
dot1.edge('PMJ', 'CIMVAJER', label='município consorciado')
dot1.edge('PMJ', 'CIMBAJE', label='município consorciado')

dot1.render('diagramas/diagrama1_estrutura_institucional', cleanup=True)

# Grafo 2: Família e empresa familiar
dot2 = graphviz.Digraph('familia_empresa', comment='Família Souto e Agro-Souto',
                       format='png', graph_attr={'rankdir':'LR','bgcolor':'white',
                                                  'label':'Núcleo familiar e empresa Agro-Souto\\n(fontes: Receita Federal/Econodata/notícias)',
                                                  'labelloc':'t','fontsize':'14'})
dot2.attr('node', fontname='Helvetica', fontsize='10')

dot2.node('NILO2', 'Nilo Barbuda Souto\\nPrefeito\\n(sócio administrador)', shape='box', style='filled', fillcolor='#fff2cc')
dot2.node('ANA', 'Ana Maria Ramos\\nMoreira Souto\\nEsposa (sócia)', shape='box', style='filled', fillcolor='#fff2cc')
dot2.node('FER', 'Fernando Moreira Souto\\nFilho (veterinário)\\nFalecido em 04/05/2026', shape='box', style='filled', fillcolor='#f8cecc')
dot2.node('AGRO', 'Agro-Souto Comércio\\ne Pecuária Ltda\\nCNPJ 23.823.057/0001-96\\nFundada 23/11/1987', shape='box', style='filled', fillcolor='#dae8fc')
dot2.node('PMJ2', 'Prefeitura Municipal\\nde Jequitinhonha/MG', shape='box', style='filled', fillcolor='#cce5ff')

dot2.edge('NILO2', 'ANA', label='cônjuge', dir='both')
dot2.edge('NILO2', 'FER', label='pai')
dot2.edge('ANA', 'FER', label='mãe')
dot2.edge('NILO2', 'AGRO', label='sócio adm.')
dot2.edge('ANA', 'AGRO', label='sócia')
dot2.edge('FER', 'AGRO', label='administrava\\n(conforme notícias)', style='dashed')
dot2.edge('NILO2', 'PMJ2', label='prefeito')

dot2.render('diagramas/diagrama2_familia_empresa', cleanup=True)

# Grafo 3: Consórcios e municípios
dot3 = graphviz.Digraph('consorcios', comment='Consórcios públicos de Jequitinhonha',
                       format='png', graph_attr={'rankdir':'TB','bgcolor':'white',
                                                  'label':'Consórcios públicos com participação de Jequitinhonha/MG\\n(fontes: cimvajer.mg.gov.br, cimbaje.mg.gov.br)',
                                                  'labelloc':'t','fontsize':'14'})
dot3.attr('node', fontname='Helvetica', fontsize='9')

dot3.node('JQ', 'Jequitinhonha/MG', shape='box', style='filled', fillcolor='#cce5ff')

dot3.node('CIMV', 'CIMVAJER\\n(ex-CISRAL)\\nCNPJ 28.168.515/0001-14\\nSede: Almenara/MG\\nPresidente: Nilo Souto\\n(Prefeito de Jequitinhonha)', shape='box', style='filled', fillcolor='#d5e8d4')
dot3.node('CIMB', 'CIMBAJE\\nBaixo Jequitinhonha\\n(16 municípios)', shape='box', style='filled', fillcolor='#d5e8d4')

# Municípios CIMVAJER
for muni in ['Almenara','Felisburgo','Rio do Prado','Mata Verde','Ponto dos Volantes','Jordânia','Joaíma','Palmópolis','Divisópolis']:
    nid = 'M_' + muni.replace(' ','_').replace('í','i').replace('á','a').replace('ó','o').replace('ê','e').replace('ç','c').replace('ã','a').replace('é','e').replace('ú','u')
    dot3.node(nid, muni, shape='ellipse')
    dot3.edge(nid, 'CIMV', style='dotted', dir='none')

dot3.edge('JQ', 'CIMV', label='município consorciado', penwidth='2', color='red')
dot3.edge('JQ', 'CIMB', label='município consorciado', penwidth='2', color='red')

dot3.render('diagramas/diagrama3_consorcios', cleanup=True)

# Grafo 4: Estabelecimentos de saúde
dot4 = graphviz.Digraph('cnes', comment='Estabelecimentos CNES',
                       format='png', graph_attr={'rankdir':'LR','bgcolor':'white',
                                                  'label':'Estabelecimentos de saúde mantidos pela Prefeitura\\n(fonte: CNES/DATASUS - 19 unidades)',
                                                  'labelloc':'t','fontsize':'14'})
dot4.attr('node', fontname='Helvetica', fontsize='9')

dot4.node('SMS2', 'Secretaria Municipal\\nde Saúde\\n(Henrique Ramos de Sousa)', shape='box', style='filled', fillcolor='#e1d5e7')

unidades = [
    ('UBS_SAN','UBS Sandra Ferreira de\\nSousa Figueiredo (6335616)'),
    ('UBS_VAT','UBS do Vaticano (6335721)'),
    ('CEO','Centro de Especialidade\\nOdontológica (6200397)'),
    ('ACAD','Academia Jequi\\ncom Saúde (7464207)'),
    ('CAPS_I','CAPS Infantil de\\nJequitinhonha (7132549)'),
    ('PS_MUM','Posto de Saúde da\\nMumbuca (6781500)'),
    ('CEAE','Especializa Minas CEAE\\nCategoria II (6323405)'),
    ('FARM','Rede Farmácia de Minas -\\nUnidade Jequitinhonha (7503342)'),
    ('END','Unidade Controle de\\nEndemias e Zoonoses (6781519)'),
    ('CAPS_1','CAPS 1 Jequitinhonha\\n(3963810)'),
]
for nid, label in unidades:
    dot4.node(nid, label, shape='box', style='filled', fillcolor='#dae8fc')
    dot4.edge('SMS2', nid)

dot4.render('diagramas/diagrama4_cnes_unidades', cleanup=True)

print("Diagramas gerados:")
import os
for f in sorted(os.listdir('diagramas')):
    print(" -", f)
