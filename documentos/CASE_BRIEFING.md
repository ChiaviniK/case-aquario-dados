# 🐠 Aquário Municipal de São Paulo — Desafio Prático de Análise de Dados

> **Módulo:** Fundamentos de Ciência de Dados com Python & Pandas  
> **Tema:** Biomonitoramento, Qualidade da Água e Bem-Estar Animal  
> **Metodologia:** Aprendizagem Baseada em Casos (PBL) + Copiloto de Inteligência Artificial

---

## 📌 1. Cenário e Lore do Desafio

O **Aquário Municipal de São Paulo** é uma das principais instituições de conservação marinha e educação ambiental do país, abrigando centenas de espécies em recintos de grande porte.

Recentemente, a equipe de biólogos e veterinários registrou uma sequência preocupante de ocorrências clínicas: aos sábados, domingos e feriados de calor intenso, animais sensíveis (em especial tubarões de grande porte no tanque oceânico e corais no recife tropical) manifestaram sintomas graves de **letargia, perda de apetite, descoloração e nado ofegante próximo à superfície**.

O clima interno na instituição tornou-se tenso devido a acusações cruzadas entre departamentos:
* **Engenharia e Manutenção:** Defende que o maquinário de filtragem biológica e ozonização funciona perfeitamente, sugerindo erro na dosagem de alimentação ou ração estragada.
* **Corpo Veterinário:** Aponta para asfixia funcional (hipóxia) por aquecimento repentino da água e deficiência na dissolução de oxigênio gasoso.
* **Diretoria de Operações:** Argumenta que o estresse decorre do comportamento dos milhares de visitantes diários (ruído alto nos corredores e batidas nos vidros acrílicos dos recintos).

Como **Analista de Dados** recém-contratado, você recebeu a missão de auditar os dados operacionais, confrontar as hipóteses com evidências estatísticas, utilizar a **Inteligência Artificial** para gerar gráficos analíticos e redigir um **Relatório Técnico Executivo** com soluções definitivas.

---

## 🎯 2. Objetivos de Aprendizagem

1. **Importação Multiformato:** Manipular arquivos heterogêneos (`.csv` e `.json`) utilizando `pd.read_csv()` e `pd.read_json()`.
2. **Estatística Descritiva:** Aplicar `.describe()`, identificar médias, medianas, dispersão e comparar com os limites biológicos seguros.
3. **Covariância vs. Correlação:** Compreender a diferença fundamental entre covariância (`.cov()`) e a correlação linear de Pearson (`.corr()`).
4. **Inteligência Artificial como Ferramenta de Visualização:** Elaborar prompts assertivos para que ferramentas de IA (ChatGPT, Claude ou Gemini) gerem o código de gráficos em Python (`matplotlib` e `seaborn`).
5. **Tomada de Decisão Baseada em Dados:** Formular recomendações práticas para a direção geral da instituição.

---

## 📂 3. Dicionário de Dados

### 3.1. `qualidade_agua.csv` (CSV - 1.440 linhas)
Medições de sensores turno a turno (manhã e tarde) ao longo de 180 dias em 4 recintos:
* `registro_id`: Identificador único da medição (`REG-10001` em diante).
* `data`: Data da leitura (`AAAA-MM-DD`).
* `turno`: Turno da coleta (`manha` ou `tarde`).
* `tanque_id`: Identificador do recinto (`TQ-01-TUBARAO`, `TQ-02-RECIFE`, `TQ-03-PINGUIM`, `TQ-04-AMAZONIA`).
* `temperatura_c`: Temperatura da água em graus Celsius.
* `oxigenio_dissolvido_mg_l`: Concentração de $O_2$ dissolvido em miligramas por litro.
* `ph`: Potencial hidrogeniônico da água.
* `salinidade_ppt`: Salinidade em partes por mil.
* `amonia_mg_l`: Concentração de amônia livre ($NH_3$) em mg/L.
* `turbidez_ntu`: Turbidez da água em unidades nefelométricas.
* `status_filtragem`: Diagnóstico automático (`Normal`, `Alerta` ou `Manutenção Preventiva`).

### 3.2. `visitacao_diaria.csv` (CSV - 180 linhas)
Histórico diário de público e métricas do complexo:
* `data`: Data de referência.
* `dia_semana`: Dia por extenso (`Segunda` a `Domingo`).
* `tipo_dia`: Categoria (`Dia Útil`, `Fim de Semana` ou `Feriado`).
* `total_visitantes`: Número total de pessoas que acessaram o aquário no dia.
* `temperatura_externa_c`: Temperatura ambiente máxima em São Paulo.
* `nivel_ruido_medio_db`: Nível sonoro médio registrado nos corredores em decibéis (dB).
* `racao_consumida_kg`: Peso total de alimentos fornecidos no dia em quilos.
* `receita_total_brl`: Arrecadação total somando bilheteria, loja e praça de alimentação em reais (R$).

### 3.3. `tanques_recintos.json` (JSON - 4 recintos)
Cadastro cadastral e faixas de segurança biológica de cada bioma:
* `tanque_id`: Código de referência.
* `nome_recinto`: Nome oficial para os visitantes.
* `bioma`: Classificação ecológica.
* `volume_milhares_litros`: Volume em milhares de litros (ex: 2.000 = 2 milhões de litros).
* `faixa_segura_temperatura`: Objeto com valores `min` e `max` recomendados.
* `faixa_segura_oxigenio_mg_l`: Objeto com valor `min` aceitável de oxigênio.
* `faixa_segura_ph`: Limites aceitáveis de pH.
* `limite_amonia_mg_l`: Concentração máxima de amônia tolerada pelas espécies.
* `especies_principais`: Lista de animais emblemáticos residentes no tanque.

### 3.4. `ocorrencias_veterinarias.json` (JSON - 208 ocorrências)
Prontuário clínico de eventos comportamentais atípicos:
* `ocorrencia_id`: Código do boletim veterinário.
* `data`: Data do atendimento.
* `tanque_id`: Recinto da ocorrência.
* `especie_afetada`: Nome vulgar da espécie.
* `tipo_sintoma`: Classificação (`Recusa de Alimentacao`, `Nado Irregular`, `Letargia`, etc.).
* `observacao_clinica`: Detalhes observados pela equipe de biologia.
* `indice_estresse`: Pontuação de 1 a 10 calculada pela equipe clínica.
* `temperatura_registrada_c` e `oxigenio_registrado_mg_l`: Parâmetros da água no momento da crise.
* `ruido_ambiente_db`: Nível sonoro externo no momento do incidente.
* `gravidade`: Nível de urgência (`Leve`, `Moderada`, `Critica`).
* `conduta_adotada`: Medida de intervenção executada.

---

## 🤖 4. Guia de Geração de Gráficos com IA

Cada grupo ou aluno deve utilizar a Inteligência Artificial como assistente para codificar e plotar **4 gráficos obrigatórios**:

### Gráfico 1: Heatmap da Matriz de Correlação de Pearson
* **Objetivo:** Mostrar a correlação entre temperatura, oxigênio, amônia, pH e turbidez no recinto dos tubarões.
* **Dica de Prompt para a IA:**  
  > *"Atue como cientista de dados sênior. Tenho uma matriz de correlação calculada no Pandas: `corr = df_tubarao[['temperatura_c', 'oxigenio_dissolvido_mg_l', 'ph', 'amonia_mg_l', 'turbidez_ntu']].corr()`. Escreva o código Python com Seaborn e Matplotlib para plotar um Heatmap colorido com valores anotados em cada célula, paleta 'coolwarm', vmin=-1, vmax=1 e layout limpo."*

### Gráfico 2: Dispersão (Scatter Plot) com Linha de Regressão Linear
* **Objetivo:** Evidenciar o fenômeno da hipóxia — queda do oxigênio dissolvido em função do aumento da temperatura.
* **Dica de Prompt para a IA:**  
  > *"Escreva um código em Python usando `seaborn.regplot` para correlacionar `temperatura_c` (eixo X) e `oxigenio_dissolvido_mg_l` (eixo Y). Destaque os pontos com transparência e inclua uma linha horizontal vermelha tracejada no limite crítico de segurança biológica (6.0 mg/L)."*

### Gráfico 3: Impacto do Público no Nível de Ruído Acústico (dB)
* **Objetivo:** Demonstrar a disparidade entre dias úteis e finais de semana na perturbação sonora dos animais.
* **Dica de Prompt para a IA:**  
  > *"Gere um gráfico com dois eixos Y (usando `fig, ax1 = plt.subplots()` e `ax2 = ax1.twinx()`). No eixo X coloque os dias da semana. No eixo Y da esquerda exiba barras azuis com a média de `total_visitantes`. No eixo Y da direita exiba uma linha vermelha com marcadores mostrando o `nivel_ruido_medio_db`."*

### Gráfico 4: Boxplot Comparativo de Oxigênio por Tanque
* **Objetivo:** Apontar visualmente a mediana e a presença de outliers que ultrapassam a zona segura nos diferentes recintos.
* **Dica de Prompt para a IA:**  
  > *"Crie um boxplot em Seaborn comparando o `oxigenio_dissolvido_mg_l` entre os 4 recintos (`tanque_id`). Adicione uma linha horizontal indicando a faixa de perigo (< 6.0 mg/L) e títulos formatados."*

---

## 📝 5. Estrutura do Relatório Executivo

O relatório deve conter a inserção das 4 imagens geradas e as respostas detalhadas para as seguintes perguntas:

1. **Comportamento Bioquímico:** Qual o coeficiente de correlação encontrado entre Temperatura da Água e Oxigênio Dissolvido? Explique o mecanismo físico e biológico que justifica esse resultado.
2. **Impacto Acústico e Comportamental:** Existe correlação estatística entre o número de visitantes e o nível de ruído em decibéis? Como esse ruído se correlaciona com o índice de estresse dos animais marinhos?
3. **Covariância vs. Correlação:** Ao analisar a base de visitação, a covariância entre visitantes e receita atingiu números da ordem de $10^8$, enquanto a correlação resultou em 0.99. Por que isso acontece e qual métrica é mais segura para comparar grandezas diferentes?
4. **Diagnóstico dos Recintos:** Quais tanques específicos ultrapassaram os limites biológicos seguros definidos no cadastro técnico? Em quais turnos e dias da semana as ocorrências se concentram?
5. **Recomendações Práticas:** Proponha 3 intervenções operacionais viáveis para solucionar a hipóxia e o estresse acústico sem comprometer a sustentabilidade financeira do aquário.
