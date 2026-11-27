import os
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch, cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#555555"))
        
        # Header (páginas > 1)
        if self._pageNumber > 1:
            self.drawString(54, 800, "Aquário Municipal de São Paulo • Case de Análise de Dados com Python & IA")
            self.setStrokeColor(colors.HexColor("#cccccc"))
            self.setLineWidth(0.5)
            self.line(54, 792, 541, 792)
            
        # Footer
        self.setStrokeColor(colors.HexColor("#006699"))
        self.setLineWidth(1)
        self.line(54, 45, 541, 45)
        
        self.drawString(54, 32, "Programa de Capacitação em Dados • Material Didático com Inteligência Artificial")
        page_text = f"Página {self._pageNumber} de {page_count}"
        self.drawRightString(541, 32, page_text)
        self.restoreState()

def build_pdf(filename="Case_Aquario_Sao_Paulo.pdf"):
    pdf_path = os.path.join("C:/Users/lenovo/Desktop/projetoscopilot/case-aquario-dados/documentos", filename)
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()
    
    # Cores
    c_primary = colors.HexColor("#0a2540")      # Azul profundo
    c_secondary = colors.HexColor("#006699")    # Azul oceano
    c_accent = colors.HexColor("#00a896")       # Verde água / turquesa
    c_dark = colors.HexColor("#222222")
    c_light_bg = colors.HexColor("#f0f7fa")
    
    # Estilos customizados
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=c_primary,
        alignment=0,
        spaceAfter=4
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=c_secondary,
        alignment=0,
        spaceAfter=12
    )

    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=c_primary,
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=c_secondary,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=c_dark,
        spaceAfter=6
    )

    bullet_style = ParagraphStyle(
        'Bullet_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=c_dark,
        leftIndent=15,
        spaceAfter=3
    )

    callout_style = ParagraphStyle(
        'Callout_Text',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#0f3c4c"),
    )

    prompt_style = ParagraphStyle(
        'Prompt_Text',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#1e293b"),
    )

    table_header = ParagraphStyle(
        'TH',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=colors.white,
        alignment=1
    )

    table_cell = ParagraphStyle(
        'TD',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=c_dark
    )

    elements = []

    # BANNER DE CABEÇALHO
    header_data = [
        [
            Paragraph("<b>AQUÁRIO MUNICIPAL DE SÃO PAULO</b><br/><font size='8' color='#a8dadc'>DIVISÃO DE BIOMONITORAMENTO & INTELIGÊNCIA DE DADOS</font>", ParagraphStyle('H1', fontName='Helvetica-Bold', fontSize=12, textColor=colors.white, leading=15)),
            Paragraph("<font size='8' color='#ffffff'><b>Módulo:</b> Python & Pandas Básico<br/><b>Metodologia:</b> Case-Based + IA Copilot<br/><b>Nível:</b> Prático / Aplicado</font>", ParagraphStyle('H2', fontName='Helvetica', fontSize=8, textColor=colors.white, leading=11, alignment=2))
        ]
    ]
    t_header = Table(header_data, colWidths=[310, 177])
    t_header.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_primary),
        ('PADDING', (0,0), (-1,-1), 10),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ]))
    elements.append(t_header)
    elements.append(Spacer(1, 14))

    # TÍTULO PRINCIPAL
    elements.append(Paragraph("Desafio Prático: Investigação de Qualidade da Água e Estresse Animal", title_style))
    elements.append(Paragraph("Diagnóstico Estatístico com Pandas (<code>.describe()</code>, <code>.cov()</code>, <code>.corr()</code>) e Visualização com IA", subtitle_style))
    elements.append(HRFlowable(width="100%", thickness=1.5, color=c_accent, spaceBefore=2, spaceAfter=10))

    # 1. CENÁRIO & PROBLEMA
    elements.append(Paragraph("1. O Cenário & O Mistério Operacional", h1_style))
    p_lore = (
        "Nas últimas semanas, a equipe técnica e veterinária do <b>Aquário Municipal de São Paulo</b> "
        "emitiu alertas críticos: durante os finais de semana e feriados de calor intenso na capital paulista, "
        "espécies emblemáticas (incluindo o Tubarão-Mangona no tanque principal e cardumes no Recife Tropical) "
        "apresentaram comportamentos anômalos de <b>letargia profunda, recusa alimentar e nado ofegante próximo à superfície</b>. "
        "Três setores da instituição culpam-se mutuamente:"
    )
    elements.append(Paragraph(p_lore, body_style))
    elements.append(Paragraph("• <b>Setor de Manutenção:</b> Afirma que os filtros mecânicos e skimmers estão operando dentro do normal e que o problema é erro na quantidade de alimento fornecido.", bullet_style))
    elements.append(Paragraph("• <b>Setor Veterinário:</b> Suspeita de asfixia funcional (hipóxia) provocada por picos de calor e sobrecarga do sistema de aeração.", bullet_style))
    elements.append(Paragraph("• <b>Diretoria Operacional:</b> Argumenta que a superlotação de público gera ruído acústico e vibrações que desorientam os animais.", bullet_style))
    elements.append(Paragraph("<b>Sua Função:</b> Como Analista de Dados, você deve auditar as bases em CSV e JSON, calcular resumos estatísticos, medir a covariância e correlação dos parâmetros e produzir um relatório conclusivo com gráficos gerados com auxílio de Inteligência Artificial.", body_style))

    # BOX DE OBJETIVOS PEDAGÓGICOS
    obj_data = [[
        Paragraph(
            "<b>🎯 Objetivos de Aprendizagem da Atividade:</b><br/>"
            "1. Importar dados estruturados usando <code>pd.read_csv()</code> e <code>pd.read_json()</code>.<br/>"
            "2. Extrair métricas de tendência central, dispersão e anomalias com <code>.describe()</code>.<br/>"
            "3. Compreender a diferença prática entre <b>Covariância</b> (<code>.cov()</code> - dependente da unidade) e <b>Correlação</b> (<code>.corr()</code> - padronizada de -1 a +1).<br/>"
            "4. Utilizar ferramentas de <b>IA (ChatGPT, Claude ou Gemini)</b> para gerar o código dos gráficos de dados.<br/>"
            "5. Redigir um relatório executivo técnico com embasamento estatístico para tomada de decisão.",
            callout_style
        )
    ]]
    t_obj = Table(obj_data, colWidths=[487])
    t_obj.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_light_bg),
        ('BOX', (0,0), (-1,-1), 1, c_secondary),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(Spacer(1, 4))
    elements.append(t_obj)
    elements.append(Spacer(1, 10))

    # 2. ESTRUTURA DAS BASES DE DADOS
    elements.append(Paragraph("2. Dicionário das Bases de Dados Disponíveis", h1_style))
    elements.append(Paragraph("O repositório disponibiliza 4 arquivos (2 CSVs e 2 JSONs) para carregamento direto no Google Colab:", body_style))

    # Tabela 1: Arquivos
    files_data = [
        [Paragraph("Arquivo", table_header), Paragraph("Formato", table_header), Paragraph("Comando Pandas", table_header), Paragraph("Conteúdo Principal", table_header)],
        [Paragraph("<code>qualidade_agua.csv</code>", table_cell), Paragraph("CSV", table_cell), Paragraph("<code>pd.read_csv(...)</code>", table_cell), Paragraph("1.440 medições físico-químicas de 4 tanques (Temp, O2, pH, Amônia, Turbidez).", table_cell)],
        [Paragraph("<code>visitacao_diaria.csv</code>", table_cell), Paragraph("CSV", table_cell), Paragraph("<code>pd.read_csv(...)</code>", table_cell), Paragraph("180 dias de histórico de público diário, ruído em dB, receita e ração gasta.", table_cell)],
        [Paragraph("<code>tanques_recintos.json</code>", table_cell), Paragraph("JSON", table_cell), Paragraph("<code>pd.read_json(...)</code>", table_cell), Paragraph("Cadastro técnico dos 4 recintos, biomas, capacidade e limites biológicos seguros.", table_cell)],
        [Paragraph("<code>ocorrencias_veterinarias.json</code>", table_cell), Paragraph("JSON", table_cell), Paragraph("<code>pd.read_json(...)</code>", table_cell), Paragraph("208 registros clínicos de estresse, letargia e intervenções veterinárias.", table_cell)],
    ]
    t_files = Table(files_data, colWidths=[115, 45, 110, 217])
    t_files.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_secondary),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#dddddd")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
        ('PADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    elements.append(t_files)
    elements.append(Spacer(1, 10))

    # QUEBRA PARA A PÁGINA 2
    elements.append(PageBreak())

    # 3. DIRETRIZES DE ESTATÍSTICA: COVARIÂNCIA VS CORRELAÇÃO
    elements.append(Paragraph("3. O Ponto Didático Central: Covariância vs. Correlação", h1_style))
    elements.append(Paragraph(
        "Um dos erros mais comuns de analistas novatos é confundir covariância com correlação. No Colab, você executará ambos os comandos nas mesmas colunas numéricas para registrar a diferença:",
        body_style
    ))
    
    stat_box = [[
        Paragraph(
            "<b>📐 Guia de Consulta Rápida:</b><br/>"
            "• <b>Covariância (<code>df.cov()</code>):</b> Informa se duas grandezas variam no mesmo sentido (+) ou em sentidos opostos (-). <i>Desvantagem:</i> Se você correlacionar <code>total_visitantes</code> com <code>receita_total_brl</code>, a covariância resultará em ~199.000.000 (número gigantesco pois multiplica pessoas por reais).<br/>"
            "• <b>Correlação de Pearson (<code>df.corr()</code>):</b> Divide a covariância pelo desvio padrão de cada variável. O resultado sempre fica confinado entre <b>-1.0 e +1.0</b>, permitindo comparar grandezas de naturezas completamente distintas.<br/>"
            "• <b>Atenção especial no case:</b> Verifique o sinal e a intensidade de <code>temperatura_c</code> vs <code>oxigenio_dissolvido_mg_l</code> e de <code>total_visitantes</code> vs <code>nivel_ruido_medio_db</code>.",
            callout_style
        )
    ]]
    t_stat = Table(stat_box, colWidths=[487])
    t_stat.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#fef9e7")),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#f39c12")),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(t_stat)
    elements.append(Spacer(1, 10))

    # 4. GERAÇÃO DE GRÁFICOS COM AUXÍLIO DE IA
    elements.append(Paragraph("4. Geração dos Gráficos Obrigatórios com Inteligência Artificial", h1_style))
    elements.append(Paragraph(
        "Nesta etapa, você atuará como Engenheiro de Prompt de Dados. Copie os resumos estatísticos obtidos no Pandas e submeta à sua IA de preferência (ChatGPT, Claude ou Gemini) para gerar o código visual em <b>Seaborn / Matplotlib</b>.",
        body_style
    ))
    elements.append(Paragraph("Seu relatório final <b>deve conter obrigatoriamente os 4 gráficos a seguir</b>:", body_style))

    # Lista de 4 Gráficos
    g_data = [
        [Paragraph("Gráfico", table_header), Paragraph("Tipo / Visual", table_header), Paragraph("Prompt Sugerido para a IA", table_header)],
        [
            Paragraph("<b>Gráfico 1:</b><br/>Matriz de Correlação", table_cell),
            Paragraph("Heatmap (Mapa de Calor Seaborn)", table_cell),
            Paragraph("<i>'Tenho uma matriz de correlação calculada no Pandas com as colunas físico-químicas de um aquário: temperatura, oxigênio, amônia, pH e turbidez. Escreva um código Python com Seaborn para criar um Heatmap elegante, valores anotados, paleta coolwarm e título expressivo.'</i>", prompt_style)
        ],
        [
            Paragraph("<b>Gráfico 2:</b><br/>Relação Físico-Química", table_cell),
            Paragraph("Scatter Plot com Linha de Tendência", table_cell),
            Paragraph("<i>'Crie um gráfico de dispersão relacionando temperatura_c (eixo X) e oxigenio_dissolvido_mg_l (eixo Y) do Tanque de Tubarões. Adicione a linha de regressão linear em vermelho e uma linha horizontal tracejada no limite de 6.0 mg/L.'</i>", prompt_style)
        ],
        [
            Paragraph("<b>Gráfico 3:</b><br/>Sobrecarga de Visitação", table_cell),
            Paragraph("Barras + Linha (Dois Eixos Y)", table_cell),
            Paragraph("<i>'Gere um gráfico com dias da semana no eixo X, barras azuis para a média de total_visitantes e uma linha vermelha com marcadores no eixo Y secundário para o nível_ruido_medio_db.'</i>", prompt_style)
        ],
        [
            Paragraph("<b>Gráfico 4:</b><br/>Dispersão por Recinto", table_cell),
            Paragraph("Boxplot Comparativo por Tanque", table_cell),
            Paragraph("<i>'Gere um boxplot em Seaborn comparando a distribuição do oxigênio dissolvido entre os 4 tanques do aquário, marcando claramente a zona de segurança biológica.'</i>", prompt_style)
        ],
    ]
    t_g = Table(g_data, colWidths=[95, 110, 282])
    t_g.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_primary),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#dddddd")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
        ('PADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    elements.append(t_g)
    elements.append(Spacer(1, 12))

    # 5. O RELATÓRIO EXECUTIVO (PERGUNTAS A RESPONDER)
    elements.append(Paragraph("5. Estrutura do Relatório Executivo a Entregar", h1_style))
    elements.append(Paragraph("Insira os 4 gráficos gerados e responda objetivamente às seguintes perguntas de negócio:", body_style))
    
    perguntas = [
        "<b>Pergunta 1 (Bioquímica da Água):</b> Qual é o valor da correlação entre Temperatura e Oxigênio Dissolvido? O que acontece com a capacidade da água de reter gases dissolvidos quando a temperatura sobe?",
        "<b>Pergunta 2 (Fator Humano / Acústico):</b> O número de visitantes correlaciona-se com o nível de ruído em decibéis? Como as vibrações sonoras nos vidros se relacionam com os índices de estresse e recusa alimentar dos peixes?",
        "<b>Pergunta 3 (Análise Técnica):</b> Ao comparar a covariância e a correlação das variáveis de visitação e receita, por que a covariância gerou números na casa de centenas de milhões e a correlação resultou em 0.99?",
        "<b>Pergunta 4 (Diagnóstico de Risco):</b> Quais recintos ultrapassaram os limites seguros estabelecidos no cadastro técnico (`tanques_recintos.json`) e em quais períodos (dias da semana e turnos)?",
        "<b>Pergunta 5 (Recomendações Práticas):</b> Apresente 3 medidas operacionais imediatas que a diretoria do Aquário deve tomar para erradicar as ocorrências sem fechar a bilheteria ao público."
    ]
    for p in perguntas:
        elements.append(Paragraph(p, bullet_style))

    elements.append(Spacer(1, 8))

    # 6. CRITÉRIOS DE AVALIAÇÃO
    elements.append(Paragraph("6. Rubrica de Avaliação (Pontuação Máxima: 10,0)", h1_style))
    rubrica_data = [
        [Paragraph("Critério", table_header), Paragraph("Peso", table_header), Paragraph("Descrição da Entrega", table_header)],
        [Paragraph("Leitura e Tratamento Inicial", table_cell), Paragraph("1,5", table_cell), Paragraph("Importação correta dos 4 arquivos com <code>read_csv</code> e <code>read_json</code> sem erros no Colab.", table_cell)],
        [Paragraph("Estatística Descritiva (.describe)", table_cell), Paragraph("1,5", table_cell), Paragraph("Cálculo das métricas de dispersão e identificação de valores fora da zona segura.", table_cell)],
        [Paragraph("Covariância e Correlação (.cov/.corr)", table_cell), Paragraph("2,5", table_cell), Paragraph("Aplicação correta das matrizes e interpretação da diferença conceitual entre cov e corr.", table_cell)],
        [Paragraph("Gráficos Gerados via IA", table_cell), Paragraph("2,5", table_cell), Paragraph("Inserção dos 4 gráficos estilizados com títulos, legendas e linhas de corte adequadas.", table_cell)],
        [Paragraph("Relatório & Recomendações", table_cell), Paragraph("2,0", table_cell), Paragraph("Clareza técnica, respostas completas às 5 perguntas e propostas práticas para o Aquário.", table_cell)],
    ]
    t_rub = Table(rubrica_data, colWidths=[140, 40, 307])
    t_rub.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_secondary),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#dddddd")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#f8fafc")]),
        ('PADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,1), (1,-1), 'CENTER')
    ]))
    elements.append(t_rub)

    doc.build(elements, canvasmaker=NumberedCanvas)
    print(f"PDF construído com sucesso em: {pdf_path}")

if __name__ == '__main__':
    build_pdf()
