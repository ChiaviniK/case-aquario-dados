import json
import random
from datetime import datetime, timedelta
import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

# 1. Definição dos Tanques (JSON)
tanques_info = [
    {
        "tanque_id": "TQ-01-TUBARAO",
        "nome_recinto": "Oceano Profundo & Tubarões",
        "bioma": "Marinho Tropical",
        "volume_milhares_litros": 2000,
        "capacidade_animais": 45,
        "faixa_segura_temperatura": {"min": 23.0, "max": 25.5},
        "faixa_segura_oxigenio_mg_l": {"min": 6.0, "max": 8.5},
        "faixa_segura_ph": {"min": 8.0, "max": 8.4},
        "limite_amonia_mg_l": 0.05,
        "especies_principais": ["Tubarão-Lixa", "Tubarão-Mangona", "Raia-Chita", "Mero"]
    },
    {
        "tanque_id": "TQ-02-RECIFE",
        "nome_recinto": "Recife de Corais Vivos",
        "bioma": "Recife Tropical",
        "volume_milhares_litros": 450,
        "capacidade_animais": 350,
        "faixa_segura_temperatura": {"min": 24.5, "max": 26.5},
        "faixa_segura_oxigenio_mg_l": {"min": 6.5, "max": 8.5},
        "faixa_segura_ph": {"min": 8.1, "max": 8.5},
        "limite_amonia_mg_l": 0.02,
        "especies_principais": ["Peixe-Palhaço", "Cirurgião-Patela", "Corais Staghorn", "Anêmona-do-Mar"]
    },
    {
        "tanque_id": "TQ-03-PINGUIM",
        "nome_recinto": "Costão Antártico (Pinguinário)",
        "bioma": "Subpolar / Costeiro",
        "volume_milhares_litros": 300,
        "capacidade_animais": 28,
        "faixa_segura_temperatura": {"min": 14.0, "max": 18.0},
        "faixa_segura_oxigenio_mg_l": {"min": 7.0, "max": 9.5},
        "faixa_segura_ph": {"min": 7.8, "max": 8.2},
        "limite_amonia_mg_l": 0.08,
        "especies_principais": ["Pinguim-de-Magalhães"]
    },
    {
        "tanque_id": "TQ-04-AMAZONIA",
        "nome_recinto": "Igarapé & Floresta Inundada",
        "bioma": "Água Doce Amazônica",
        "volume_milhares_litros": 850,
        "capacidade_animais": 120,
        "faixa_segura_temperatura": {"min": 26.0, "max": 29.0},
        "faixa_segura_oxigenio_mg_l": {"min": 5.5, "max": 7.5},
        "faixa_segura_ph": {"min": 6.2, "max": 7.0},
        "limite_amonia_mg_l": 0.05,
        "especies_principais": ["Pirarucu", "Tambaqui", "Aruanã", "Peixe-Boi"]
    }
]

# 2. Geração da Visitação Diária (180 dias)
start_date = datetime(2026, 1, 1)
dias = 180

visitacao_records = []
dias_semana_nomes = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]

# Feriados aproximados no período
feriados_mes_dia = [(1, 1), (1, 25), (2, 17), (4, 3), (4, 21), (5, 1)]

for i in range(dias):
    curr_date = start_date + timedelta(days=i)
    dt_str = curr_date.strftime("%Y-%m-%d")
    w_day = curr_date.weekday()
    nome_dia = dias_semana_nomes[w_day]
    
    eh_feriado = (curr_date.month, curr_date.day) in feriados_mes_dia
    if eh_feriado:
        tipo_dia = "Feriado"
    elif w_day in [5, 6]:
        tipo_dia = "Fim de Semana"
    else:
        tipo_dia = "Dia Útil"
        
    # Temperatura externa de São Paulo (verão/outono: 18C a 34C)
    # Ciclo sazonal com ruído
    sazonal = 26.0 + 4.0 * np.sin(2 * np.pi * i / 365.0)
    temp_ext = round(float(np.random.normal(sazonal, 2.5)), 1)
    
    # Visitantes: dias úteis 600-1400; fins de semana/feriados 3000-5500
    if tipo_dia == "Dia Útil":
        base_vis = np.random.normal(950, 180)
    elif tipo_dia == "Fim de Semana":
        base_vis = np.random.normal(4200, 450)
    else: # Feriado
        base_vis = np.random.normal(5100, 400)
        
    total_visitantes = max(250, int(base_vis))
    
    # Nível de ruído acústico (dB) correlacionado com visitantes (forte correlação r > 0.85)
    # 45 dB (dia calmo) até 85-90 dB (dia lotado)
    ruido_db = round(float(42.0 + (total_visitantes / 5500.0) * 42.0 + np.random.normal(0, 1.8)), 1)
    
    # Receita de bilheteria e loja (ingresso médio ~ R$ 60 + loja/lanche ~ R$ 25)
    gasto_per_capita = np.random.normal(82.0, 5.0)
    receita_brl = round(float(total_visitantes * gasto_per_capita), 2)
    
    # Ração diária fornecida (kg) - base fixa + pequenas variações
    racao_kg = round(float(140.0 + (total_visitantes / 1000.0) * 8.0 + np.random.normal(0, 5.0)), 2)
    
    visitacao_records.append({
        "data": dt_str,
        "dia_semana": nome_dia,
        "tipo_dia": tipo_dia,
        "total_visitantes": total_visitantes,
        "temperatura_externa_c": temp_ext,
        "nivel_ruido_medio_db": ruido_db,
        "racao_consumida_kg": racao_kg,
        "receita_total_brl": receita_brl
    })

df_visitacao = pd.DataFrame(visitacao_records)

# 3. Geração de Qualidade da Água (180 dias x 2 turnos x 4 tanques = 1440 registros)
qualidade_records = []
reg_id = 10001

for row in visitacao_records:
    dt_str = row["data"]
    visitantes_dia = row["total_visitantes"]
    temp_ext_dia = row["temperatura_externa_c"]
    ruido_dia = row["nivel_ruido_medio_db"]
    
    for turno in ["manha", "tarde"]:
        # A tarde tem mais carga térmica e visitantes
        fator_turno = 1.15 if turno == "tarde" else 0.95
        
        for t_info in tanques_info:
            t_id = t_info["tanque_id"]
            
            # Temperatura base do tanque
            t_min = t_info["faixa_segura_temperatura"]["min"]
            t_max = t_info["faixa_segura_temperatura"]["max"]
            t_ideal = (t_min + t_max) / 2.0
            
            # Influência da temperatura externa e lotação (aquecimento do pavilhão e chiller sobrecarregado)
            delta_calor = max(0, (temp_ext_dia - 25.0) * 0.12)
            delta_lotacao = (visitantes_dia / 5000.0) * 0.45 * (1.2 if turno == "tarde" else 0.8)
            ruido_temp = np.random.normal(0, 0.25)
            
            # Anomalias pontuais: chiller falha em fins de semana de pico no TQ-01 e TQ-02
            if t_id in ["TQ-01-TUBARAO", "TQ-02-RECIFE"] and visitantes_dia > 3800 and temp_ext_dia > 28.0:
                anomalia_chiller = np.random.uniform(0.6, 1.4)
            else:
                anomalia_chiller = 0.0
                
            temp_agua = round(float(t_ideal + delta_calor + delta_lotacao + anomalia_chiller + ruido_temp), 2)
            
            # FÍSICA: Oxigênio Dissolvido tem forte correlação negativa com a Temperatura da Água
            # Solubilidade do O2 diminui com a temperatura: O2 = Base - alpha * Temp + ruído
            # Além disso, maior temperatura aumenta metabolismo dos peixes (mais consumo de O2)
            ox_ideal = (t_info["faixa_segura_oxigenio_mg_l"]["min"] + t_info["faixa_segura_oxigenio_mg_l"]["max"]) / 2.0
            
            # Declínio de oxigênio proporcional ao aumento térmico
            declinio_o2 = (temp_agua - t_ideal) * 0.85
            oxigenio = round(float(ox_ideal - declinio_o2 + np.random.normal(0, 0.22)), 2)
            oxigenio = max(3.5, oxigenio) # limite mínimo de asfixia
            
            # pH: ligeira acidificação se houver excesso de CO2 e temperatura alta
            ph_ideal = (t_info["faixa_segura_ph"]["min"] + t_info["faixa_segura_ph"]["max"]) / 2.0
            ph = round(float(ph_ideal - (temp_agua - t_ideal) * 0.05 + np.random.normal(0, 0.04)), 2)
            
            # Salinidade (estável nos marinhos, zero nos doces)
            if "Marinho" in t_info["bioma"] or "Recife" in t_info["bioma"]:
                salinidade = round(float(34.5 + np.random.normal(0, 0.3)), 1)
            elif "Costeiro" in t_info["bioma"]:
                salinidade = round(float(30.0 + np.random.normal(0, 0.4)), 1)
            else:
                salinidade = 0.1 # água doce
                
            # Amônia: sobe com excesso de visitantes (mais alimentação/resíduos) e alta temperatura
            amonia_base = t_info["limite_amonia_mg_l"] * 0.4
            amonia_extra = (visitantes_dia / 5000.0) * 0.035 + (temp_agua - t_ideal) * 0.015
            amonia = round(max(0.005, float(amonia_base + amonia_extra + np.random.normal(0, 0.008))), 3)
            
            # Turbidez (NTU): sobe se os peixes se agitam ou se a filtragem estiver sobrecarregada
            turbidez = round(max(0.2, float(1.2 + (visitantes_dia / 4000.0) * 1.5 + np.random.normal(0, 0.3))), 2)
            
            # Status da filtragem
            if oxigenio < t_info["faixa_segura_oxigenio_mg_l"]["min"] or amonia > t_info["limite_amonia_mg_l"] or temp_agua > t_max:
                status_filtragem = "Alerta"
            elif random.random() < 0.05:
                status_filtragem = "Manutenção Preventiva"
            else:
                status_filtragem = "Normal"
                
            qualidade_records.append({
                "registro_id": f"REG-{reg_id}",
                "data": dt_str,
                "turno": turno,
                "tanque_id": t_id,
                "temperatura_c": temp_agua,
                "oxigenio_dissolvido_mg_l": oxigenio,
                "ph": ph,
                "salinidade_ppt": salinidade,
                "amonia_mg_l": amonia,
                "turbidez_ntu": turbidez,
                "status_filtragem": status_filtragem
            })
            reg_id += 1

df_qualidade = pd.DataFrame(qualidade_records)

# 4. Geração de Ocorrências Veterinárias (JSON)
# As ocorrências ocorrem principalmente quando há estresse térmico, hipóxia (baixo O2) ou excesso de ruído
ocorrencias = []
oc_id = 501

sintomas_especies = {
    "TQ-01-TUBARAO": [
        ("Tubarão-Mangona", "Recusa de Alimentacao", "Nado errático próximo à superfície buscando oxigênio"),
        ("Tubarão-Lixa", "Letargia", "Permanência prolongada no substrato com brânquias ofegantes"),
        ("Raia-Chita", "Agitacao Excessiva", "Movimentos bruscos de fuga contra o acrílico")
    ],
    "TQ-02-RECIFE": [
        ("Corais Staghorn", "Branqueamento Parcial", "Expulsão de zooxantelas por estresse térmico"),
        ("Cirurgião-Patela", "Recusa de Alimentacao", "Esconderijo constante entre rochas e descoloração"),
        ("Peixe-Palhaço", "Agitacao Excessiva", "Hiperventilação e disputa territorial anômala")
    ],
    "TQ-03-PINGUIM": [
        ("Pinguim-de-Magalhães", "Stress Acustico", "Vocalização repetitiva e recusa de mergulho")
    ],
    "TQ-04-AMAZONIA": [
        ("Pirarucu", "Subida Frequente para Respiracao", "Boquejamento excessivo na superfície"),
        ("Tambaqui", "Letargia", "Agrupamento no fundo próximo ao difusor de água")
    ]
}

# Procurar dias com estresse nos registros de qualidade e visitação
for q in qualidade_records:
    # Apenas turno da tarde para não duplicar muito
    if q["turno"] != "tarde":
        continue
        
    t_id = q["tanque_id"]
    temp = q["temperatura_c"]
    o2 = q["oxigenio_dissolvido_mg_l"]
    amonia = q["amonia_mg_l"]
    dt_str = q["data"]
    
    # Encontrar dados do dia
    dia_info = next(v for v in visitacao_records if v["data"] == dt_str)
    ruido = dia_info["nivel_ruido_medio_db"]
    visitantes = dia_info["total_visitantes"]
    
    # Probabilidade de ocorrência clínica dispara se:
    # 1. Baixo O2 (< 5.8)
    # 2. Alto Ruído (> 75 dB)
    # 3. Alta Amônia
    score_risco = 0
    if o2 < 5.8:
        score_risco += 4
    elif o2 < 6.4:
        score_risco += 2
        
    if ruido > 78.0:
        score_risco += 3
    elif ruido > 70.0:
        score_risco += 1
        
    if amonia > 0.04:
        score_risco += 2
        
    # Chance de gerar ocorrência
    prob = 0.03 + (score_risco * 0.12)
    if random.random() < prob and score_risco >= 2:
        opcao = random.choice(sintomas_especies[t_id])
        especie, sintoma, obs = opcao
        
        nivel_estresse = min(10, max(2, int(score_risco + np.random.normal(1.5, 0.8))))
        
        if nivel_estresse >= 8:
            gravidade = "Critica"
            conduta = "Acionamento de aeração auxiliar de emergência, isolamento do recinto e suspensão de visitas técnicas."
        elif nivel_estresse >= 5:
            gravidade = "Moderada"
            conduta = "Ajuste na vazão de recirculação de ozônio/skimmer e aplicação de polivitamínico na alimentação."
        else:
            gravidade = "Leve"
            conduta = "Monitoramento intensivo por telemetria e redução de iluminação ambiente."
            
        ocorrencias.append({
            "ocorrencia_id": f"OCORR-{oc_id}",
            "data": dt_str,
            "tanque_id": t_id,
            "especie_afetada": especie,
            "tipo_sintoma": sintoma,
            "observacao_clinica": obs,
            "indice_estresse": nivel_estresse,
            "temperatura_registrada_c": temp,
            "oxigenio_registrado_mg_l": o2,
            "ruido_ambiente_db": ruido,
            "gravidade": gravidade,
            "conduta_adotada": conduta
        })
        oc_id += 1

# Salvar Arquivos
base_path = "C:/Users/lenovo/Desktop/projetoscopilot/case-aquario-dados/dados"

# 1. Qualidade da Água (CSV)
df_qualidade.to_csv(f"{base_path}/qualidade_agua.csv", index=False, encoding="utf-8")

# 2. Visitação Diária (CSV)
df_visitacao.to_csv(f"{base_path}/visitacao_diaria.csv", index=False, encoding="utf-8")

# 3. Tanques Metadados (JSON)
with open(f"{base_path}/tanques_recintos.json", "w", encoding="utf-8") as f:
    json.dump(tanques_info, f, ensure_ascii=False, indent=2)

# 4. Ocorrências Veterinárias (JSON)
with open(f"{base_path}/ocorrencias_veterinarias.json", "w", encoding="utf-8") as f:
    json.dump(ocorrencias, f, ensure_ascii=False, indent=2)

print(f"Sucesso!")
print(f"Qualidade da água: {len(df_qualidade)} linhas")
print(f"Visitação diária: {len(df_visitacao)} linhas")
print(f"Tanques metadados: {len(tanques_info)} tanques")
print(f"Ocorrências veterinárias: {len(ocorrencias)} registros")
