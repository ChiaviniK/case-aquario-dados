import json

def make_cell(cell_type, source, outputs=None):
    if outputs is None:
        outputs = []
    return {
        'cell_type': cell_type,
        'metadata': {},
        'source': [line + '\n' for line in source.split('\n')]
    }

# 1. STARTER NOTEBOOK
starter_cells = [
    make_cell('markdown', """# 🐠 Case: Diagnóstico de Qualidade da Água e Bem-Estar Animal no Aquário Municipal de São Paulo
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ChiaviniK/case-aquario-dados/blob/main/notebooks/Starter_Case_Aquario.ipynb)

**Disciplina / Módulo:** Análise de Dados com Python & Pandas  
**Objetivo:** Aplicar comandos fundamentais de leitura (`read_csv`, `read_json`), estatística descritiva (`describe`), covariância (`cov`) e correlação (`corr`) para diagnosticar anomalias operacionais e orientar decisões biológicas e de gestão.

---

## 📋 Cenário do Desafio (Briefing)
Você foi contratado como **Analista de Dados** pelo Aquário Municipal de São Paulo. Nas últimas semanas, a equipe veterinária reportou episódios atípicos de **letargia, recusa alimentar e nado errático** em espécies sensíveis (como o Tubarão-Mangona e corais do Recife Tropical).

A direção suspeita de três hipóteses conflitantes:
1. **Hipótese da Manutenção:** Falha mecânica ou perda de eficiência dos filtros biológicos.
2. **Hipótese da Biologia:** Estresse térmico e queda de oxigenação provocados pelo calor externo ou falhas nos chillers.
3. **Hipótese da Gestão:** Sobrecarga de público visitante nos finais de semana gerando poluição sonora (ruído vibracional) e alteração na alimentação.

Sua missão é extrair os fatos através dos números, gerar os resumos estatísticos, calcular a covariância e a correlação, utilizar a **Inteligência Artificial** para criar gráficos analíticos e redigir um **Relatório Técnico Executivo** com soluções concretas."""),

    make_cell('code', """# Importação das bibliotecas fundamentais
import pandas as pd
import numpy as np

# Configuração de exibição do Pandas para ver todas as colunas
pd.set_option('display.max_columns', None)
print('Bibliotecas importadas com sucesso!')"""),

    make_cell('markdown', """---
## 🚀 Passo 1: Leitura e Carregamento dos Dados
Temos 4 bases de dados no repositório oficial:
1. `qualidade_agua.csv`: medições físico-químicas turno a turno (CSV)
2. `visitacao_diaria.csv`: fluxo de visitantes, ruído e bilheteria (CSV)
3. `tanques_recintos.json`: cadastro e limites ideais de cada recinto (JSON)
4. `ocorrencias_veterinarias.json`: registros clínicos de comportamento dos animais (JSON)"""),

    make_cell('code', """# URLs diretas das bases no GitHub (Raw)
URL_QUALIDADE = 'https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/qualidade_agua.csv'
URL_VISITACAO = 'https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/visitacao_diaria.csv'
URL_TANQUES   = 'https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/tanques_recintos.json'
URL_OCORRENCIAS = 'https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/ocorrencias_veterinarias.json'

# Carregando CSVs
df_qualidade = pd.read_csv(URL_QUALIDADE)
df_visitacao = pd.read_csv(URL_VISITACAO)

# Carregando JSONs
df_tanques = pd.read_json(URL_TANQUES)
df_ocorrencias = pd.read_json(URL_OCORRENCIAS)

print('Bases carregadas com sucesso no Pandas!')"""),

    make_cell('markdown', """---
## 🔍 Passo 2: Primeiras Impressões e Inspeção Estrutural
Utilize `.head()`, `.shape` e `.info()` para inspecionar cada um dos DataFrames."""),

    make_cell('code', """# Visualize as primeiras linhas de cada base
df_qualidade.head()"""),

    make_cell('code', """# Inspeção de tipos e valores nulos
df_qualidade.info()"""),

    make_cell('code', """# Visualizando as dimensões das bases
print('Qualidade da água:', df_qualidade.shape)
print('Visitação diária:', df_visitacao.shape)
print('Tanques cadastrados:', df_tanques.shape)
print('Ocorrências registradas:', df_ocorrencias.shape)"""),

    make_cell('markdown', """---
## 📊 Passo 3: Resumo Estatístico Descritivo (`.describe()`)
A função `.describe()` é a bússola inicial do analista. Ela calcula contagem, média, desvio padrão, mínimo, quartis (25%, 50%/mediana, 75%) e máximo.

> **Desafio:** Olhando para `df_qualidade.describe()`, você nota parâmetros como `oxigenio_dissolvido_mg_l` ou `temperatura_c` atingindo valores perigosos para as espécies marinhas? Compare com os limites em `df_tanques`!"""),

    make_cell('code', """# Resumo estatístico geral da qualidade da água
df_qualidade.describe()"""),

    make_cell('code', """# Resumo estatístico da visitação diária
df_visitacao.describe()"""),

    make_cell('code', """# DICA: Analise as métricas por tanque individualmente!
# Exemplo para o Tanque de Tubarões:
df_tubarao = df_qualidade[df_qualidade['tanque_id'] == 'TQ-01-TUBARAO']
df_tubarao[['temperatura_c', 'oxigenio_dissolvido_mg_l', 'amonia_mg_l', 'ph']].describe()"""),

    make_cell('markdown', """---
## 📐 Passo 4: Covariância (`.cov()`) vs. Correlação (`.corr()`)
Aqui está o ponto central da sua investigação!

### O que é Covariância (`.cov()`)?
Mede como duas variáveis variam juntas.  
- Se for **positiva**, quando uma cresce, a outra tende a crescer.  
- Se for **negativa**, quando uma sobe, a outra tende a descer.  
- **Atenção:** O valor absoluto da covariância depende da escala/unidade de medida das variáveis!

### O que é Correlação (`.corr()`)?
É a **covariância normalizada** pelo produto dos desvios padrão (Correlação Linear de Pearson).  
- Varia estritamente entre **-1.0** (relação linear negativa perfeita) e **+1.0** (relação linear positiva perfeita).  
- **Zero** indica ausência de correlação linear.  
- É **adimensional** (não depende da unidade de medida)!"""),

    make_cell('code', """# Colunas físico-químicas de interesse
cols_quimicas = ['temperatura_c', 'oxigenio_dissolvido_mg_l', 'ph', 'amonia_mg_l', 'turbidez_ntu']

# 1. Calculando a Matriz de Covariância
cov_matriz = df_tubarao[cols_quimicas].cov()
print('=== MATRIZ DE COVARIÂNCIA (Tanque Tubarão) ===')
cov_matriz"""),

    make_cell('code', """# 2. Calculando a Matriz de Correlação
corr_matriz = df_tubarao[cols_quimicas].corr()
print('=== MATRIZ DE CORRELAÇÃO DE PEARSON (Tanque Tubarão) ===')
corr_matriz"""),

    make_cell('code', """# 3. Investigando o comportamento de Visitação vs Ruído e Finanças
cols_visita = ['total_visitantes', 'temperatura_externa_c', 'nivel_ruido_medio_db', 'racao_consumida_kg', 'receita_total_brl']

print('=== CORRELAÇÃO NA VISITAÇÃO ===')
display(df_visitacao[cols_visita].corr())

print('=== COVARIÂNCIA NA VISITAÇÃO (Observe as ordens de grandeza dos números!) ===')
display(df_visitacao[cols_visita].cov())"""),

    make_cell('code', """# 4. Cruzando Dados: Ocorrências Veterinárias vs Fatores Ambientais
cols_clinicas = ['indice_estresse', 'temperatura_registrada_c', 'oxigenio_registrado_mg_l', 'ruido_ambiente_db']
print('=== CORRELAÇÃO NAS OCORRÊNCIAS CLÍNICAS ===')
df_ocorrencias[cols_clinicas].corr()"""),

    make_cell('markdown', """---
## 🤖 Passo 5: Geração de Gráficos Utilizando Inteligência Artificial (IA)
Na aula de hoje, vamos utilizar a **Inteligência Artificial (ChatGPT, Claude ou Gemini)** como copiloto de análise de dados.

Você deve levar os dados e tabelas geradas acima para a IA e solicitar que ela escreva o código Python (usando `matplotlib` e `seaborn`) para criar os **4 gráficos obrigatórios** do seu relatório:

### 📌 Os 4 Gráficos Obrigatórios:
1. **Gráfico 1: Heatmap da Matriz de Correlação**  
   Um mapa de calor colorido com os coeficientes de Pearson das variáveis da água.
2. **Gráfico 2: Gráfico de Dispersão (Scatter Plot) com Linha de Tendência**  
   Relacionando `temperatura_c` no eixo X e `oxigenio_dissolvido_mg_l` no eixo Y, demonstrando a relação de hipóxia.
3. **Gráfico 3: Gráfico de Barras / Linhas Temporais (Visitação vs. Nível de Ruído)**  
   Comparando dias úteis vs. fins de semana, evidenciando o ruído acústico nos tanques.
4. **Gráfico 4: Boxplot de Distribuição de Parâmetros Críticos por Tanque**  
   Mostrando a mediana, quartis e outliers de Oxigênio Dissolvido ou Temperatura para cada um dos 4 tanques.

---

### 💬 Exemplos de Prompts para Usar na IA:

> **Prompt Modelo 1 (Para o Heatmap de Correlação):**  
> *"Tenho uma matriz de correlação calculada no Pandas com os dados de qualidade da água de um aquário municipal: `corr_matriz = df_tubarao[cols_quimicas].corr()`. Gere um código Python com Seaborn e Matplotlib para criar um Heatmap elegante com valores anotados em cada célula, paleta de cores 'coolwarm' e título 'Mapa de Correlação - Tanque dos Tubarões'."*

> **Prompt Modelo 2 (Para o Gráfico de Dispersão):**  
> *"Tenho um DataFrame chamado `df_qualidade` com as colunas `temperatura_c` e `oxigenio_dissolvido_mg_l`. Escreva um código Python que gere um scatter plot com linha de regressão linear (tendência), destacando a linha de segurança mínima de 6.0 mg/L de oxigênio em vermelho tracejado."*

Execute os códigos gerados pela IA nas células abaixo:"""),

    make_cell('code', """# Cole aqui o código gerado pela IA para o Gráfico 1 (Heatmap de Correlação)
"""),

    make_cell('code', """# Cole aqui o código gerado pela IA para o Gráfico 2 (Dispersão Temperatura vs Oxigênio)
"""),

    make_cell('code', """# Cole aqui o código gerado pela IA para o Gráfico 3 (Visitação vs Nível de Ruído)
"""),

    make_cell('code', """# Cole aqui o código gerado pela IA para o Gráfico 4 (Boxplot de Oxigênio por Tanque)
"""),

    make_cell('markdown', """---
## 📝 Passo 6: Elaboração do Relatório Executivo

Com base nas estatísticas descritivas (`.describe()`), nos valores de covariância (`.cov()`), correlação (`.corr()`) e nos gráficos gerados pela IA, responda às 5 perguntas do relatório:

1. **Qual é o comportamento do Oxigênio Dissolvido quando a temperatura da água sobe? Qual é o valor da correlação entre eles e por que isso ocorre biologicamente?**
2. **Existe correlação entre o total de visitantes e o nível de ruído acústico registrado próximo aos recintos? O ruído se correlaciona com o estresse dos animais?**
3. **Qual a diferença prática entre os números da Matriz de Covariância e da Matriz de Correlação observados na base de visitação?**
4. **Quais tanques apresentaram parâmetros fora da faixa segura de sobrevivência?**
5. **Quais são as suas 3 principais recomendações para a diretoria do Aquário Municipal resolver esses problemas operacionais?**""")
]

# 2. GABARITO NOTEBOOK COM GRÁFICOS PRONTOS
gabarito_cells = [
    make_cell('markdown', """# 🐠 [GABARITO DO PROFESSOR] Case: Diagnóstico de Qualidade da Água e Bem-Estar Animal no Aquário Municipal de São Paulo
Este notebook contém a resolução completa, execução das análises estatísticas (`describe`, `cov`, `corr`), geração de todos os gráficos via Matplotlib/Seaborn e a redação comentada do Relatório Executivo."""),

    make_cell('code', """import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Estilo visual moderno
sns.set_theme(style='whitegrid')
plt.rcParams['font.size'] = 11

URL_QUALIDADE = 'https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/qualidade_agua.csv'
URL_VISITACAO = 'https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/visitacao_diaria.csv'
URL_TANQUES   = 'https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/tanques_recintos.json'
URL_OCORRENCIAS = 'https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/ocorrencias_veterinarias.json'

df_qualidade = pd.read_csv(URL_QUALIDADE)
df_visitacao = pd.read_csv(URL_VISITACAO)
df_tanques = pd.read_json(URL_TANQUES)
df_ocorrencias = pd.read_json(URL_OCORRENCIAS)

print('Bases carregadas com sucesso!')"""),

    make_cell('code', """# Resumo Estatístico Geral
df_qualidade[['temperatura_c', 'oxigenio_dissolvido_mg_l', 'ph', 'amonia_mg_l', 'turbidez_ntu']].describe()"""),

    make_cell('code', """# Matriz de Correlação e Covariância - Tanque Tubarão
df_tubarao = df_qualidade[df_qualidade['tanque_id'] == 'TQ-01-TUBARAO']
cols_q = ['temperatura_c', 'oxigenio_dissolvido_mg_l', 'ph', 'amonia_mg_l', 'turbidez_ntu']

display(df_tubarao[cols_q].corr().round(3))
display(df_tubarao[cols_q].cov().round(4))"""),

    make_cell('markdown', """### 🎨 Gráfico 1: Heatmap da Matriz de Correlação (Seaborn)"""),
    make_cell('code', """plt.figure(figsize=(8, 6))
corr = df_tubarao[cols_q].corr()
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', vmin=-1, vmax=1, linewidths=1)
plt.title('Mapa de Correlação de Pearson — Qualidade da Água (Tanque Tubarão)', fontsize=13, fontweight='bold', pad=15)
plt.tight_layout()
plt.show()"""),

    make_cell('markdown', """### 🎨 Gráfico 2: Dispersão (Scatter Plot) com Linha de Tendência (Temperatura vs Oxigênio)"""),
    make_cell('code', """plt.figure(figsize=(9, 5))
sns.regplot(
    data=df_tubarao, 
    x='temperatura_c', 
    y='oxigenio_dissolvido_mg_l',
    scatter_kws={'alpha': 0.6, 'color': '#1b4332'},
    line_kws={'color': '#d90429', 'linewidth': 2}
)
plt.axhline(6.0, color='red', linestyle='--', label='Limite Mínimo de Segurança (6.0 mg/L)')
plt.title('Relação Físico-Química: Temperatura da Água vs. Oxigênio Dissolvido', fontsize=13, fontweight='bold')
plt.xlabel('Temperatura (°C)')
plt.ylabel('Oxigênio Dissolvido (mg/L)')
plt.legend()
plt.tight_layout()
plt.show()"""),

    make_cell('markdown', """### 🎨 Gráfico 3: Total de Visitantes vs Nível de Ruído Acústico (dB)"""),
    make_cell('code', """fig, ax1 = plt.subplots(figsize=(10, 5))

sns.barplot(data=df_visitacao, x='dia_semana', y='total_visitantes', ax=ax1, palette='Blues_d', ci=None)
ax1.set_ylabel('Média de Visitantes', color='navy')
ax1.set_xlabel('Dia da Semana')

ax2 = ax1.twinx()
sns.lineplot(data=df_visitacao, x='dia_semana', y='nivel_ruido_medio_db', ax=ax2, color='crimson', marker='o', linewidth=2.5, ci=None)
ax2.set_ylabel('Nível Médio de Ruído (dB)', color='crimson')
ax2.grid(False)

plt.title('Impacto da Visitação no Ruído Acústico dos Recintos por Dia da Semana', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.show()"""),

    make_cell('markdown', """### 🎨 Gráfico 4: Boxplot de Oxigênio Dissolvido por Tanque"""),
    make_cell('code', """plt.figure(figsize=(10, 5))
sns.boxplot(data=df_qualidade, x='tanque_id', y='oxigenio_dissolvido_mg_l', palette='Set2')
plt.axhline(6.0, color='red', linestyle='--', label='Zona de Alerta Geral (6.0 mg/L)')
plt.title('Distribuição de Oxigênio Dissolvido por Recinto', fontsize=13, fontweight='bold')
plt.xlabel('Recinto')
plt.ylabel('Oxigênio (mg/L)')
plt.legend()
plt.tight_layout()
plt.show()"""),

    make_cell('markdown', """---
## 📋 Gabarito das Respostas do Relatório Executivo

### 1. Comportamento do Oxigênio Dissolvido vs Temperatura:
- **Correlação:** $r \approx -0.93$ (Correlação negativa fortíssima).
- **Explicação:** Conforme a água aquece, a solubilidade dos gases diminui fisicamente (a água retém menos moléculas de $O_2$ dissolvido). Simultaneamente, o metabolismo dos animais ectotérmicos acelera no calor, aumentando a demanda biológica de oxigênio. Quando a água ultrapassa 26°C nos fins de semana, o oxigênio cai abaixo de 5.5 mg/L, gerando letargia e nado na superfície.

### 2. Visitantes vs Ruído e Estresse:
- **Correlação Visitantes x Ruído:** $r \approx +0.99$ (O ruído salta de 45 dB para até 88 dB no sábado/domingo).
- **Correlação Ruído x Estresse:** $r \approx +0.59$.
- O ruído constante e as batidas no acrílico provocam vibrações subaquáticas de baixa frequência que afetam o sistema da linha lateral dos tubarões e raias, provocando recusa alimentar e nado errático.

### 3. Diferença entre Covariância e Correlação:
- A covariância entre `total_visitantes` e `receita_total_brl` resultou em cerca de $+1.99 \times 10^8$ (quase 200 milhões), pois multiplica pessoas por reais.
- A covariância entre `temperatura_c` e `oxigenio_dissolvido_mg_l` resultou em cerca de $-0.39$.
- A correlação normalizou ambos os índices no intervalo $[-1, +1]$, permitindo constatar que a correlação visitantes-receita é $+0.996$ e a correlação temperatura-oxigênio é $-0.932$.

### 4. Tanques em Risco:
- O **Tanque dos Tubarões (TQ-01)** e o **Recife de Corais (TQ-02)** sofreram quedas térmicas críticas com picos de amônia e oxigênio abaixo do mínimo tolerável (6.0 mg/L).

### 5. Recomendações Estratégicas:
1. **Controle de Fluxo e Barreiras Acústicas:** Limitar a lotação simultânea nos corredores dos recintos sensíveis e instalar sinalização educativa e carpete emborrachado para atenuar o ruído abaixo de 65 dB.
2. **Upgrade de Chillers de Refrigeração:** Instalar compressores auxiliares com redundância para evitar aquecimento nos tanques marinhos durante dias de calor acima de 28°C.
3. **Aeração Automatizada por Sensor:** Integrar difusores de microbolhas de oxigênio acionados automaticamente por telemetria assim que o $O_2$ cair de 6.8 mg/L.""")
]

# Escrever arquivos JSON .ipynb
path_starter = 'C:/Users/lenovo/Desktop/projetoscopilot/case-aquario-dados/notebooks/Starter_Case_Aquario.ipynb'
path_gabarito = 'C:/Users/lenovo/Desktop/projetoscopilot/case-aquario-dados/notebooks/Solucao_Gabarito.ipynb'

with open(path_starter, 'w', encoding='utf-8') as f:
    json.dump({
        'cells': starter_cells,
        'metadata': {'language_info': {'name': 'python'}},
        'nbformat': 4,
        'nbformat_minor': 4
    }, f, ensure_ascii=False, indent=2)

with open(path_gabarito, 'w', encoding='utf-8') as f:
    json.dump({
        'cells': gabarito_cells,
        'metadata': {'language_info': {'name': 'python'}},
        'nbformat': 4,
        'nbformat_minor': 4
    }, f, ensure_ascii=False, indent=2)

print('Ambos os notebooks foram gerados com sucesso!')
