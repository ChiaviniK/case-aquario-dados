# 🐠 Aquário Municipal de São Paulo — Case de Análise de Dados com Python & IA

> **Ambiente didático de simulação analítica para ensino de Python, Pandas Básico, Estatística Descritiva e Inteligência Artificial Copilot.**

![Status](https://img.shields.io/badge/Status-Ativo-success)
![Linguagem](https://img.shields.io/badge/Python-3.10%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-read__csv%20%7C%20read__json-orange)
![Estatística](https://img.shields.io/badge/Estat%C3%ADstica-describe%20%7C%20cov%20%7C%20corr-green)
![IA](https://img.shields.io/badge/IA-ChatGPT%20%7C%20Claude%20%7C%20Gemini-purple)

---

## 📖 Sobre o Projeto

Este repositório foi desenvolvido para aulas práticas de **Ciência de Dados e Análise de Sistemas**, proporcionando aos estudantes um cenário realista de **Aprendizagem Baseada em Casos (PBL - Problem-Based Learning)**.

O case simula o ambiente de monitoramento biológico, físico-químico e operacional do **Aquário Municipal de São Paulo**, desafiando os alunos a diagnosticar a causa de ocorrências clínicas em espécies marinhas sensíveis durante dias de calor intenso e grande fluxo de visitantes.

---

## 🎯 Objetivos de Aprendizagem

* **Leitura de Dados Heterogêneos:** Utilizar `pd.read_csv()` para bases tabulares e `pd.read_json()` para cadastros e dados semiestruturados.
* **Estatística Descritiva com Pandas:** Extrair médias, medianas, dispersão e quartis com `.describe()`.
* **Covariância vs. Correlação:** Compreender a diferença prática entre `.cov()` (sensível à escala das grandezas) e `.corr()` (coeficiente linear de Pearson normalizado entre -1 e +1).
* **Inteligência Artificial como Copiloto:** Extrair os resumos estatísticos no Pandas e levar para a IA (ChatGPT, Claude ou Gemini) para gerar o código visual em `seaborn` e `matplotlib`.
* **Relatório Técnico Executivo:** Estruturar conclusões analíticas e recomendações para a diretoria da instituição.

---

## 📂 Estrutura de Arquivos

```text
case-aquario-dados/
├── index.html                         # Landing Page Institucional pública do Aquário (Carrossel, Recintos, Ingressos)
├── login.html                         # Portal de Acesso Corporativo do AquaSys 2.0
├── intranet.html                      # Aplicação Principal da Intranet (Telemetria ao vivo, Ocorrências, Data Lake)
├── intranet.js                        # Lógica interativa do sistema interno e cópia de snippets
├── style.css                          # Estilização completa e responsiva com tema marinho profundo
│
├── dados/
│   ├── qualidade_agua.csv             # 1.440 medições físico-químicas de 4 recintos (Temp, O2, pH, Amônia, Turbidez)
│   ├── visitacao_diaria.csv           # 180 dias de histórico (Público, Ruído em dB, Bilheteria, Ração)
│   ├── tanques_recintos.json          # Metadados cadastrais dos recintos e limites biológicos seguros
│   └── ocorrencias_veterinarias.json  # 208 registros clínicos de estresse, letargia e intervenções
│
├── documentos/
│   ├── Case_Aquario_Sao_Paulo.pdf         # Documento oficial do case em PDF com rubrica e instruções
│   ├── Template_Relatorio_Executivo.docx  # Template profissional do relatório para os alunos preencherem
│   └── CASE_BRIEFING.md                   # Enunciado completo em Markdown para consulta direta
│
├── scripts/
│   ├── gerar_dados.py                 # Script gerador dos dados com as correlações calibradas
│   └── gerar_pdf_case.py              # Script ReportLab que compila o PDF oficial
│
└── README.md                          # Este documento
```

---

## 🌐 Plataforma Web Interativa (Simulação Realista)

Assim como no projeto GenPaper, este repositório traz uma aplicação web integrada para criar uma experiência imersiva para os alunos em sala de aula:

* **Landing Page Pública (`index.html`):** Apresenta o Aquário Municipal de São Paulo, fotos dos 4 habitats (Tubarões, Recife de Corais, Pinguinário e Floresta Amazônica), horários de visitação e botão para a Intranet.
* **Portal de Acesso (`login.html`):** Tela de autenticação com credenciais didáticas para diferentes departamentos (Auditoria de Dados, Biologia Marinha, Veterinária e Manutenção).
* **Intranet AquaSys 2.0 (`intranet.html`):** Dashboard corporativo com telemetria dos tanques piscando alertas de hipóxia nos recintos críticos, boletim de ocorrências clínicas, dados de ruído acústico em decibéis, mensagens vazadas da diretoria e área de Data Lake com botão de cópia de código para o Colab.

---

## 🚀 Como Executar a Atividade (Desenvolvimento pelos Alunos)

Os alunos devem abrir um notebook em branco no **[Google Colab](https://colab.research.google.com/)** ou **Jupyter Notebook** e desenvolver a solução do zero.

Para carregar as 4 bases de dados diretamente no Pandas sem precisar baixar arquivos para o computador:

```python
import pandas as pd

# Carregamento das bases diretamente do repositório GitHub
df_qualidade = pd.read_csv('https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/qualidade_agua.csv')
df_visitacao = pd.read_csv('https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/visitacao_diaria.csv')
df_tanques = pd.read_json('https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/tanques_recintos.json')
df_ocorrencias = pd.read_json('https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/ocorrencias_veterinarias.json')
```

---

## 📊 Gráficos Obrigatórios no Relatório

Os alunos devem utilizar IA para gerar o código dos 4 gráficos fundamentais:
1. **Heatmap da Matriz de Correlação:** Relação das variáveis da água no Tanque dos Tubarões.
2. **Scatter Plot (Dispersão) com Linha de Tendência:** Queda de Oxigênio ($O_2$) em função da Temperatura (°C), evidenciando a hipóxia.
3. **Gráfico de Barras com Linha (Dois Eixos Y):** Total de Visitantes vs. Nível Médio de Ruído (dB) por dia da semana.
4. **Boxplot Comparativo por Tanque:** Distribuição de Oxigênio e identificação de outliers abaixo da faixa de 6.0 mg/L.

---

## 👨‍🏫 Dicas para o Professor

* **O Momento Didático da Covariância:** Peça para os alunos compararem `df_visitacao[['total_visitantes', 'receita_total_brl']].cov()` com `df_tubarao[['temperatura_c', 'oxigenio_dissolvido_mg_l']].cov()`. Destaque que a primeira resulta em centenas de milhões e a segunda em números decimais, demonstrando por que a correlação de Pearson é indispensável na vida real.
* **Interpretação vs. Automação:** Incentive os alunos a não apenas copiarem o gráfico da IA, mas explicarem a biologia e a física por trás dos dados (ex: por que água quente retém menos oxigênio gasoso dissolvido).
* **Avaliação:** Um PDF oficial com a rubrica detalhada de avaliação (notas de 0 a 10) está disponível em [`documentos/Case_Aquario_Sao_Paulo.pdf`](documentos/Case_Aquario_Sao_Paulo.pdf).

---

## 🤝 Créditos

Desenvolvido para fins educacionais.

* **Autor:** Luyz Chiavini
* **LinkedIn:** [linkedin.com/in/luizchiavini](https://www.linkedin.com/in/luizchiavini/)
* **GitHub:** [github.com/ChiaviniK](https://github.com/ChiaviniK)
