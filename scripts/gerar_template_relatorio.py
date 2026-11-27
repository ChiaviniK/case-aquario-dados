import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def set_cell_background(cell, hex_color):
    """Define a cor de fundo de uma célula da tabela."""
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Define margens internas (padding) de uma célula."""
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def add_callout_box(doc, title, text, border_color="006699", bg_color="F0F7FA"):
    """Adiciona uma caixa de destaque/callout com borda esquerda colorida."""
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, bg_color)
    set_cell_margins(cell, top=140, bottom=140, left=200, right=180)
    
    # Borda esquerda grossa
    tcPr = cell._element.get_or_add_tcPr()
    borders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="none"/>
            <w:left w:val="single" w:sz="36" w:space="0" w:color="{border_color}"/>
            <w:bottom w:val="none"/>
            <w:right w:val="none"/>
        </w:tcBorders>
    ''')
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    run_title = p.add_run(title)
    run_title.bold = True
    run_title.font.name = "Segoe UI"
    run_title.font.size = Pt(10.5)
    run_title.font.color.rgb = RGBColor(10, 37, 64)
    
    p_body = cell.add_paragraph()
    p_body.paragraph_format.space_before = Pt(2)
    p_body.paragraph_format.space_after = Pt(0)
    run_text = p_body.add_run(text)
    run_text.font.name = "Segoe UI"
    run_text.font.size = Pt(9.5)
    run_text.font.color.rgb = RGBColor(50, 60, 75)
    
    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(0)
    p_spacer.paragraph_format.space_after = Pt(6)

def add_placeholder_box(doc, label_text, min_height_lines=4):
    """Cria uma caixa com borda pontilhada cinza para o aluno inserir sua resposta."""
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, "FAFCFD")
    set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
    
    # Borda cinza pontilhada
    tcPr = cell._element.get_or_add_tcPr()
    borders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="dashed" w:sz="8" w:space="0" w:color="B0BEC5"/>
            <w:left w:val="dashed" w:sz="8" w:space="0" w:color="B0BEC5"/>
            <w:bottom w:val="dashed" w:sz="8" w:space="0" w:color="B0BEC5"/>
            <w:right w:val="dashed" w:sz="8" w:space="0" w:color="B0BEC5"/>
        </w:tcBorders>
    ''')
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(f"✍️ [ESPAÇO PARA RESPOSTA DO ALUNO — {label_text}]:")
    r.italic = True
    r.font.name = "Segoe UI"
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(120, 140, 160)
    
    for _ in range(min_height_lines):
        p_blank = cell.add_paragraph()
        p_blank.paragraph_format.space_before = Pt(2)
        p_blank.paragraph_format.space_after = Pt(2)
        r_b = p_blank.add_run("")
        
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

def add_chart_placeholder(doc, fig_number, fig_title, prompt_hint):
    """Cria uma moldura visual elegante para colagem do gráfico gerado pela IA."""
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_background(cell, "F4F9FB")
    set_cell_margins(cell, top=160, bottom=160, left=160, right=160)
    
    tcPr = cell._element.get_or_add_tcPr()
    borders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="12" w:space="0" w:color="0077B6"/>
            <w:left w:val="single" w:sz="12" w:space="0" w:color="0077B6"/>
            <w:bottom w:val="single" w:sz="12" w:space="0" w:color="0077B6"/>
            <w:right w:val="single" w:sz="12" w:space="0" w:color="0077B6"/>
        </w:tcBorders>
    ''')
    tcPr.append(borders)
    
    p_header = cell.paragraphs[0]
    p_header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_header.paragraph_format.space_before = Pt(0)
    p_header.paragraph_format.space_after = Pt(4)
    r_h = p_header.add_run(f"📊 {fig_number}: {fig_title}")
    r_h.bold = True
    r_h.font.name = "Segoe UI"
    r_h.font.size = Pt(11)
    r_h.font.color.rgb = RGBColor(0, 119, 182)
    
    p_hint = cell.add_paragraph()
    p_hint.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_hint.paragraph_format.space_after = Pt(14)
    r_hint = p_hint.add_run(f"(Gere este gráfico via IA no Colab e cole a imagem aqui)")
    r_hint.italic = True
    r_hint.font.name = "Segoe UI"
    r_hint.font.size = Pt(8.5)
    r_hint.font.color.rgb = RGBColor(120, 140, 160)
    
    p_area = cell.add_paragraph()
    p_area.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_area.paragraph_format.space_before = Pt(30)
    p_area.paragraph_format.space_after = Pt(30)
    r_box = p_area.add_run("🖼️ [COLE AQUI A IMAGEM DO GRÁFICO GERADA PELO COLAB]")
    r_box.bold = True
    r_box.font.name = "Segoe UI"
    r_box.font.size = Pt(10)
    r_box.font.color.rgb = RGBColor(160, 180, 200)
    
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def gerar_docx():
    doc = Document()
    
    # 1. Configuração de Margens (2,0 cm em toda a página para bom aproveitamento)
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)
        
    # Cores de Referência
    c_navy = RGBColor(10, 37, 64)       # #0a2540
    c_blue = RGBColor(0, 119, 182)      # #0077b6
    c_dark = RGBColor(30, 41, 59)       # #1e293b
    
    # =========================================================================
    # CABEÇALHO INSTITUCIONAL / BANNER SUPERIOR
    # =========================================================================
    header_table = doc.add_table(rows=1, cols=2)
    header_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    header_table.autofit = False
    
    c_left = header_table.cell(0, 0)
    c_right = header_table.cell(0, 1)
    c_left.width = Inches(4.5)
    c_right.width = Inches(2.2)
    
    set_cell_background(c_left, "0A2540")
    set_cell_background(c_right, "0A2540")
    set_cell_margins(c_left, top=140, bottom=140, left=180, right=140)
    set_cell_margins(c_right, top=140, bottom=140, left=100, right=180)
    
    p_h1 = c_left.paragraphs[0]
    p_h1.paragraph_format.space_after = Pt(2)
    r1 = p_h1.add_run("AQUÁRIO MUNICIPAL DE SÃO PAULO")
    r1.bold = True
    r1.font.name = "Segoe UI"
    r1.font.size = Pt(12)
    r1.font.color.rgb = RGBColor(255, 255, 255)
    
    p_h2 = c_left.add_paragraph()
    p_h2.paragraph_format.space_after = Pt(0)
    r2 = p_h2.add_run("Divisão de Biomonitoramento, Telemetria & Auditoria de Dados")
    r2.font.name = "Segoe UI"
    r2.font.size = Pt(8.5)
    r2.font.color.rgb = RGBColor(144, 224, 239)
    
    p_hr = c_right.paragraphs[0]
    p_hr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_hr.paragraph_format.space_after = Pt(0)
    rr = p_hr.add_run("RELATÓRIO TÉCNICO\nAUDITORIA OPERACIONAL")
    rr.bold = True
    rr.font.name = "Segoe UI"
    rr.font.size = Pt(9)
    rr.font.color.rgb = RGBColor(255, 255, 255)
    
    doc.add_paragraph().paragraph_format.space_after = Pt(12)
    
    # =========================================================================
    # TÍTULO PRINCIPAL DO RELATÓRIO
    # =========================================================================
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(4)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("Relatório Executivo: Diagnóstico de Qualidade da Água e Bem-Estar Animal")
    r_title.bold = True
    r_title.font.name = "Segoe UI"
    r_title.font.size = Pt(18)
    r_title.font.color.rgb = c_navy
    
    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(12)
    r_sub = p_sub.add_run("Auditoria Físico-Química e Acústica dos Grandes Recintos através de Python & Estatística")
    r_sub.font.name = "Segoe UI"
    r_sub.font.size = Pt(11)
    r_sub.font.color.rgb = c_blue
    
    # =========================================================================
    # QUADRO DE METADADOS DA EQUIPE
    # =========================================================================
    meta_table = doc.add_table(rows=4, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False
    
    meta_data = [
        ("Equipe de Analistas (Alunos):", "[Nome Completo dos Integrantes do Grupo]"),
        ("Módulo / Disciplina:", "Ciência de Dados com Python, Pandas e Estatística Aplicada"),
        ("Orientador / Docente:", "Prof. Luyz Chiavini"),
        ("Data de Conclusão & Entrega:", "[DD/MM/AAAA] • Versão 1.0 Final")
    ]
    
    for idx, (label, val) in enumerate(meta_data):
        row = meta_table.rows[idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        cell_lbl.width = Inches(2.2)
        cell_val.width = Inches(4.5)
        
        bg_col = "F8FAFC" if idx % 2 == 0 else "FFFFFF"
        set_cell_background(cell_lbl, bg_col)
        set_cell_background(cell_val, bg_col)
        set_cell_margins(cell_lbl, top=70, bottom=70, left=120, right=100)
        set_cell_margins(cell_val, top=70, bottom=70, left=100, right=120)
        
        p_l = cell_lbl.paragraphs[0]
        p_l.paragraph_format.space_after = Pt(0)
        r_l = p_l.add_run(label)
        r_l.bold = True
        r_l.font.name = "Segoe UI"
        r_l.font.size = Pt(9)
        r_l.font.color.rgb = c_navy
        
        p_v = cell_val.paragraphs[0]
        p_v.paragraph_format.space_after = Pt(0)
        r_v = p_v.add_run(val)
        r_v.font.name = "Segoe UI"
        r_v.font.size = Pt(9)
        r_v.font.color.rgb = c_dark
        
    doc.add_paragraph().paragraph_format.space_after = Pt(10)
    
    # =========================================================================
    # A PERGUNTA CENTRAL DO CASE (CALLOUT DESTAQUE)
    # =========================================================================
    add_callout_box(
        doc,
        "🚨 A PERGUNTA CENTRAL QUE ESTE RELATÓRIO DEVE RESPONDER À DIRETORIA:",
        "\"O que está provocando a letargia e o adoecimento dos tubarões e corais nos finais de semana: é erro na alimentação/filtros, asfixia por superaquecimento (chillers) ou estresse causado pelo barulho dos 5.000 visitantes nos vidros?\"",
        border_color="0077B6",
        bg_color="EBF5FB"
    )
    
    # =========================================================================
    # SEÇÃO 1: SUMÁRIO EXECUTIVO & VEREDITO DAS HIPÓTESES
    # =========================================================================
    p_s1 = doc.add_paragraph()
    p_s1.paragraph_format.space_before = Pt(10)
    p_s1.paragraph_format.space_after = Pt(4)
    r_s1 = p_s1.add_run("1. Sumário Executivo: O Tribunal dos Dados")
    r_s1.bold = True
    r_s1.font.name = "Segoe UI"
    r_s1.font.size = Pt(13)
    r_s1.font.color.rgb = c_navy
    
    p_desc_s1 = doc.add_paragraph()
    p_desc_s1.paragraph_format.space_after = Pt(8)
    r_d1 = p_desc_s1.add_run(
        "Apresente abaixo a síntese da sua investigação, confrontando os argumentos de cada departamento "
        "com o veredito comprovado pelos dados de telemetria e visitação:"
    )
    r_d1.font.name = "Segoe UI"
    r_d1.font.size = Pt(9.5)
    r_d1.font.color.rgb = c_dark
    
    # Tabela do Tribunal das Hipóteses
    hip_table = doc.add_table(rows=4, cols=4)
    hip_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hip_table.autofit = False
    
    headers = ["Hipótese Investigada", "Setor que Defendia", "Evidência no Pandas", "Veredito da Auditoria"]
    col_widths = [Inches(1.8), Inches(1.3), Inches(2.1), Inches(1.5)]
    
    for i, h in enumerate(headers):
        cell = hip_table.rows[0].cells[i]
        cell.width = col_widths[i]
        set_cell_background(cell, "0077B6")
        set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Segoe UI"
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)
        
    hip_rows = [
        ("Hipótese A: Erro na Alimentação / Falha de Filtragem", "Manutenção", "Relação Ração x Amônia e Turbidez", "[Rejeitada / Confirmada? Por quê?]"),
        ("Hipótese B: Asfixia Funcional (Hipóxia Térmica por Chiller)", "Veterinária", "Correlação Temperatura x O2 (r = -0.93)", "[Rejeitada / Confirmada? Por quê?]"),
        ("Hipótese C: Poluição Sonora dos 5.000 Visitantes", "Operações", "Correlação Visitantes x Ruído dB (r = +0.99)", "[Causa Raiz ou Agravante? Por quê?]")
    ]
    
    for row_idx, data in enumerate(hip_rows, start=1):
        row = hip_table.rows[row_idx]
        bg = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, text in enumerate(data):
            cell = row.cells[col_idx]
            cell.width = col_widths[col_idx]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.name = "Segoe UI"
            r.font.size = Pt(8)
            if col_idx == 3:
                r.italic = True
                r.font.color.rgb = RGBColor(180, 50, 50)
            else:
                r.font.color.rgb = c_dark
                
    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    add_placeholder_box(doc, "Resumo Executivo do Veredito da Auditoria (1 a 2 parágrafos)", min_height_lines=3)
    
    # =========================================================================
    # SEÇÃO 2: ANÁLISE ESTATÍSTICA (DESCRIBE, COV E CORR)
    # =========================================================================
    p_s2 = doc.add_paragraph()
    p_s2.paragraph_format.space_before = Pt(12)
    p_s2.paragraph_format.space_after = Pt(4)
    r_s2 = p_s2.add_run("2. Diagnóstico Numérico: Estatística Descritiva, Covariância e Correlação")
    r_s2.bold = True
    r_s2.font.name = "Segoe UI"
    r_s2.font.size = Pt(13)
    r_s2.font.color.rgb = c_navy
    
    add_callout_box(
        doc,
        "💡 Momento Didático: Covariância (.cov()) vs. Correlação (.corr())",
        "Ao preencher as tabelas abaixo, observe como a Covariância depende da unidade e resulta em grandezas desiguais (ex: 199.000.000 entre pessoas e reais), enquanto a Correlação de Pearson normaliza todas as variáveis no intervalo fixo de -1.0 a +1.0.",
        border_color="00A896",
        bg_color="F0FAF8"
    )
    
    # Tabela de Valores do Tanque Tubarão
    stat_table = doc.add_table(rows=6, cols=6)
    stat_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    stat_table.autofit = False
    
    s_headers = ["Variável Físico-Química", "Média (.mean)", "Desvio Padrão", "Mínimo", "Máximo", "Status vs. Limite Seguro"]
    s_widths = [Inches(1.8), Inches(0.9), Inches(0.9), Inches(0.9), Inches(0.9), Inches(1.3)]
    
    for i, h in enumerate(s_headers):
        cell = stat_table.rows[0].cells[i]
        cell.width = s_widths[i]
        set_cell_background(cell, "0A2540")
        set_cell_margins(cell, top=80, bottom=80, left=80, right=80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Segoe UI"
        r.font.size = Pt(8)
        r.font.color.rgb = RGBColor(255, 255, 255)
        
    s_rows = [
        ("Temperatura da Água (°C)", "[24.xx]", "[0.xx]", "[23.xx]", "[26.xx]", "[Fora do limite seguro!]"),
        ("Oxigênio Dissolvido (mg/L)", "[6.xx]", "[0.xx]", "[4.xx]", "[8.xx]", "[Crítico! Hipóxia grave]"),
        ("Potencial Hidrogeniônico (pH)", "[8.xx]", "[0.xx]", "[7.xx]", "[8.xx]", "[Normal]"),
        ("Amônia Livre (mg/L)", "[0.0xx]", "[0.0xx]", "[0.0xx]", "[0.0xx]", "[Alerta pontual no pico]"),
        ("Turbidez (NTU)", "[1.xx]", "[0.xx]", "[0.xx]", "[2.xx]", "[Normal / Filtros OK]")
    ]
    
    for row_idx, data in enumerate(s_rows, start=1):
        row = stat_table.rows[row_idx]
        bg = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, text in enumerate(data):
            cell = row.cells[col_idx]
            cell.width = s_widths[col_idx]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.name = "Segoe UI"
            r.font.size = Pt(8)
            r.font.color.rgb = c_dark
            
    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    add_placeholder_box(doc, "Interpretação da Diferença entre Covariância e Correlação observada no Colab", min_height_lines=3)
    
    # =========================================================================
    # SEÇÃO 3: PAINEL VISUAL DE GRÁFICOS (GERADOS VIA IA)
    # =========================================================================
    doc.add_page_break()
    
    p_s3 = doc.add_paragraph()
    p_s3.paragraph_format.space_before = Pt(6)
    p_s3.paragraph_format.space_after = Pt(4)
    r_s3 = p_s3.add_run("3. Painel Visual: Gráficos de Dados Desenvolvidos com Auxílio de IA")
    r_s3.bold = True
    r_s3.font.name = "Segoe UI"
    r_s3.font.size = Pt(13)
    r_s3.font.color.rgb = c_navy
    
    p_desc_s3 = doc.add_paragraph()
    p_desc_s3.paragraph_format.space_after = Pt(10)
    r_d3 = p_desc_s3.add_run(
        "Os 4 gráficos abaixo devem ser gerados através de código Python (Matplotlib/Seaborn) "
        "produzido via prompts na Inteligência Artificial (ChatGPT/Claude/Gemini). "
        "Cole a imagem renderizada de cada gráfico e adicione a sua interpretação analítica logo abaixo:"
    )
    r_d3.font.name = "Segoe UI"
    r_d3.font.size = Pt(9.5)
    r_d3.font.color.rgb = c_dark
    
    # Gráfico 1
    add_chart_placeholder(doc, "Figura 1", "Heatmap da Matriz de Correlação de Pearson (Tanque dos Tubarões)", "Paleta coolwarm, valores anotados de -1 a +1")
    add_placeholder_box(doc, "Análise da Figura 1 (Explique o que a matriz revela sobre as relações entre as variáveis)", min_height_lines=2)
    
    # Gráfico 2
    add_chart_placeholder(doc, "Figura 2", "Dispersão com Linha de Tendência: Temperatura (°C) vs. Oxigênio Dissolvido (mg/L)", "seaborn.regplot com linha de segurança em 6.0 mg/L")
    add_placeholder_box(doc, "Análise da Figura 2 (Explique por que a linha cai e como isso prova o problema do chiller)", min_height_lines=2)
    
    doc.add_page_break()
    
    # Gráfico 3
    add_chart_placeholder(doc, "Figura 3", "Impacto da Visitação no Ruído Acústico (Dois Eixos Y: Pessoas vs. Decibéis)", "Barras para visitantes e linha vermelha para ruído dB")
    add_placeholder_box(doc, "Análise da Figura 3 (Compare os dias úteis com os finais de semana e avalie o estresse sonoro)", min_height_lines=2)
    
    # Gráfico 4
    add_chart_placeholder(doc, "Figura 4", "Boxplot Comparativo de Oxigênio Dissolvido por Recinto", "Boxplots dos 4 tanques com linha vermelha de alerta")
    add_placeholder_box(doc, "Análise da Figura 4 (Aponte quais tanques possuem outliers abaixo da faixa biológica tolerada)", min_height_lines=2)
    
    # =========================================================================
    # SEÇÃO 4: RESPOSTAS ÀS 5 QUESTÕES TÉCNICAS DO CASE
    # =========================================================================
    p_s4 = doc.add_paragraph()
    p_s4.paragraph_format.space_before = Pt(14)
    p_s4.paragraph_format.space_after = Pt(4)
    r_s4 = p_s4.add_run("4. Respostas Técnicas às 5 Questões do Caso")
    r_s4.bold = True
    r_s4.font.name = "Segoe UI"
    r_s4.font.size = Pt(13)
    r_s4.font.color.rgb = c_navy
    
    perguntas_text = [
        ("Questão 1: Bioquímica da Água e Solubilidade Gasosa",
         "Qual o coeficiente de correlação encontrado entre Temperatura da Água e Oxigênio Dissolvido (mg/L)? Explique detalhadamente o mecanismo físico e biológico que justifica a perda de oxigênio quando a água aquece."),
        
        ("Questão 2: Fator Humano, Ruído Acústico e Linha Lateral",
         "Existe correlação entre o total de visitantes e o ruído em decibéis registrado nos corredores? De que forma o ruído e as vibrações nos vidros afetam a linha lateral e o apetite dos peixes?"),
        
        ("Questão 3: Covariância vs. Correlação na Prática",
         "Ao analisar a base de visitação, a covariância entre visitantes e receita atingiu ~199.000.000, enquanto a correlação resultou em 0.99. Por que isso acontece matematicamente e por que a correlação é indispensável?"),
        
        ("Questão 4: Diagnóstico dos Recintos e Turnos Críticos",
         "Quais recintos específicos (tanque_id) ultrapassaram os limites seguros estabelecidos no cadastro técnico? Em quais turnos e dias da semana as anomalias mais graves foram registradas?"),
        
        ("Questão 5: Conclusão Geral e Veredito dos Fatos",
         "Com base no cruzamento das 4 bases de dados, responda objetivamente à Pergunta Central: quem tinha razão na disputa entre Manutenção, Veterinária e Operações?")
    ]
    
    for q_title, q_body in perguntas_text:
        p_q = doc.add_paragraph()
        p_q.paragraph_format.space_before = Pt(6)
        p_q.paragraph_format.space_after = Pt(2)
        rq = p_q.add_run(f"📌 {q_title}")
        rq.bold = True
        rq.font.name = "Segoe UI"
        rq.font.size = Pt(10)
        rq.font.color.rgb = c_navy
        
        p_qb = doc.add_paragraph()
        p_qb.paragraph_format.space_after = Pt(4)
        rqb = p_qb.add_run(q_body)
        rqb.font.name = "Segoe UI"
        rqb.font.size = Pt(9)
        rqb.font.color.rgb = c_dark
        
        add_placeholder_box(doc, f"Resposta da {q_title.split(':')[0]}", min_height_lines=3)
        
    # =========================================================================
    # SEÇÃO 5: PLANO DE AÇÃO & RECOMENDAÇÕES EXECUTIVAS
    # =========================================================================
    p_s5 = doc.add_paragraph()
    p_s5.paragraph_format.space_before = Pt(14)
    p_s5.paragraph_format.space_after = Pt(4)
    r_s5 = p_s5.add_run("5. Plano de Ação Recomendado à Diretoria Geral")
    r_s5.bold = True
    r_s5.font.name = "Segoe UI"
    r_s5.font.size = Pt(13)
    r_s5.font.color.rgb = c_navy
    
    p_desc_s5 = doc.add_paragraph()
    p_desc_s5.paragraph_format.space_after = Pt(8)
    r_d5 = p_desc_s5.add_run(
        "Como analista de dados, seu dever não termina na descoberta do problema. "
        "Apresente 3 intervenções operacionais concretas que solucionem a hipóxia e o ruído sem fechar o aquário ao público:"
    )
    r_d5.font.name = "Segoe UI"
    r_d5.font.size = Pt(9.5)
    r_d5.font.color.rgb = c_dark
    
    # Tabela 5W2H Simplificada
    plan_table = doc.add_table(rows=4, cols=4)
    plan_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    plan_table.autofit = False
    
    p_hdrs = ["Medida Recomendada", "O que fazer? (Ação)", "Qual setor é responsável?", "Impacto Esperado"]
    p_wids = [Inches(1.8), Inches(2.2), Inches(1.3), Inches(1.4)]
    
    for i, h in enumerate(p_hdrs):
        cell = plan_table.rows[0].cells[i]
        cell.width = p_wids[i]
        set_cell_background(cell, "0A2540")
        set_cell_margins(cell, top=80, bottom=80, left=80, right=80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Segoe UI"
        r.font.size = Pt(8)
        r.font.color.rgb = RGBColor(255, 255, 255)
        
    p_defaults = [
        ("1. Termorregulação & Chillers", "[Descreva a intervenção nos compressores e redundância térmica]", "Manutenção & Engenharia", "Garantir água abaixo de 25°C"),
        ("2. Atenuação Acústica", "[Descreva o controle de fluxo, placas educativas e carpete emborrachado]", "Operações & Monitoria", "Reduzir ruído para < 65 dB"),
        ("3. Aeração Automatizada", "[Descreva difusores de microbolhas acionados por sensor de telemetria]", "Biologia & Manutenção", "Impedir O2 abaixo de 6.5 mg/L")
    ]
    
    for row_idx, data in enumerate(p_defaults, start=1):
        row = plan_table.rows[row_idx]
        bg = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx, text in enumerate(data):
            cell = row.cells[col_idx]
            cell.width = p_wids[col_idx]
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.name = "Segoe UI"
            r.font.size = Pt(8)
            r.font.color.rgb = c_dark
            
    doc.add_paragraph().paragraph_format.space_after = Pt(14)
    
    # Assinatura Final
    p_sign = doc.add_paragraph()
    p_sign.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sign.paragraph_format.space_before = Pt(20)
    p_sign.paragraph_format.space_after = Pt(2)
    r_sig = p_sign.add_run("_____________________________________________________\nAssinatura do(a) Líder da Equipe de Auditoria")
    r_sig.font.name = "Segoe UI"
    r_sig.font.size = Pt(9)
    r_sig.font.color.rgb = RGBColor(120, 140, 160)
    
    # Salvar arquivo
    output_path = "C:/Users/lenovo/Desktop/projetoscopilot/case-aquario-dados/documentos/Template_Relatorio_Executivo.docx"
    doc.save(output_path)
    print(f"Template DOCX gerado com sucesso em: {output_path}")

if __name__ == '__main__':
    gerar_docx()
