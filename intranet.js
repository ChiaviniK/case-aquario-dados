// ==========================================================================
// AQUASYS 2.0 — Lógica Interativa da Intranet do Aquário
// ==========================================================================

document.addEventListener('DOMContentLoaded', () => {
    carregarUsuario();
    popularTabelaTelemetria();
    popularTabelaOcorrencias();
    popularTabelaVisitacao();
});

// 1. Gerenciamento de Usuário & Sessão
function carregarUsuario() {
    const user = localStorage.getItem('aquasys_user') || 'audit.dados';
    const role = localStorage.getItem('aquasys_role') || 'Auditor de Dados Sênior';
    const dept = localStorage.getItem('aquasys_dept') || 'Divisão de Analytics';

    const lblName = document.getElementById('userNameLabel');
    const lblRole = document.getElementById('userRoleLabel');

    if (lblName) lblName.textContent = user;
    if (lblRole) lblRole.textContent = role;
}

function fazerLogout() {
    localStorage.removeItem('aquasys_user');
    localStorage.removeItem('aquasys_role');
    localStorage.removeItem('aquasys_dept');
    window.location.href = 'login.html';
}

// 2. Navegação entre Seções
function trocarSecao(secaoId, elementoMenu) {
    // Esconder todas as seções
    const secoes = ['case', 'telemetria', 'ocorrencias', 'visitacao', 'datalake', 'mensagens'];
    secoes.forEach(s => {
        const el = document.getElementById(`view-${s}`);
        if (el) el.style.display = 'none';
    });

    // Exibir seção escolhida
    const alvo = document.getElementById(`view-${secaoId}`);
    if (alvo) alvo.style.display = 'block';

    // Atualizar menu ativo
    document.querySelectorAll('.menu-item').forEach(item => item.classList.remove('active'));
    if (elementoMenu) elementoMenu.classList.add('active');

    // Atualizar títulos
    const titulos = {
        'case': {
            titulo: 'Enunciado Oficial do Desafio (Case Study)',
            sub: 'Briefing investigativo, perguntas norteadoras, objetivos e download do PDF oficial.'
        },
        'telemetria': {
            titulo: 'Telemetria dos Recintos em Tempo Real',
            sub: 'Monitoramento contínuo dos parâmetros físico-químicos dos 4 grandes habitats aquáticos.'
        },
        'ocorrencias': {
            titulo: 'Boletim de Ocorrências Veterinárias & Clínicas',
            sub: 'Acompanhamento de estresse comportamental, recusa alimentar e sinais vitais.'
        },
        'visitacao': {
            titulo: 'Fluxo de Visitação & Monitoramento Acústico',
            sub: 'Histórico diário de público, receita bruta e poluição sonora em decibéis nos corredores.'
        },
        'datalake': {
            titulo: 'Data Lake & Conexão com Google Colab',
            sub: 'Repositório oficial dos arquivos CSV e JSON para análise no Colab ou download direto.'
        },
        'mensagens': {
            titulo: 'Comunicações Internas & Boletins Confidenciais',
            sub: 'Troca de e-mails entre os setores de Manutenção, Biologia Marinha e Diretoria.'
        }
    };

    const header = titulos[secaoId];
    if (header) {
        document.getElementById('secaoTitulo').textContent = header.titulo;
        document.getElementById('secaoSubtitulo').textContent = header.sub;
    }
}

// 3. Preenchimento Dinâmico de Amostras das Tabelas
function popularTabelaTelemetria() {
    const corpo = document.getElementById('corpoTabelaTelemetria');
    if (!corpo) return;

    const amostras = [
        { id: 'REG-10001', data: '2026-01-01', turno: 'manha', tanque: 'TQ-01-TUBARAO', temp: '24.2°C', o2: '7.2 mg/L', ph: '8.22', amonia: '0.018 mg/L', status: 'Normal' },
        { id: 'REG-10002', data: '2026-01-01', turno: 'manha', tanque: 'TQ-02-RECIFE', temp: '25.6°C', o2: '7.5 mg/L', ph: '8.30', amonia: '0.012 mg/L', status: 'Normal' },
        { id: 'REG-10145', data: '2026-01-17', turno: 'tarde (Sábado)', tanque: 'TQ-01-TUBARAO', temp: '26.8°C', o2: '4.8 mg/L', ph: '8.05', amonia: '0.058 mg/L', status: 'Alerta' },
        { id: 'REG-10146', data: '2026-01-17', turno: 'tarde (Sábado)', tanque: 'TQ-02-RECIFE', temp: '27.3°C', o2: '5.4 mg/L', ph: '8.12', amonia: '0.038 mg/L', status: 'Alerta' },
        { id: 'REG-10147', data: '2026-01-17', turno: 'tarde (Sábado)', tanque: 'TQ-03-PINGUIM', temp: '16.4°C', o2: '8.0 mg/L', ph: '8.01', amonia: '0.024 mg/L', status: 'Normal' },
        { id: 'REG-10148', data: '2026-01-17', turno: 'tarde (Sábado)', tanque: 'TQ-04-AMAZONIA', temp: '27.4°C', o2: '6.7 mg/L', ph: '6.60', amonia: '0.030 mg/L', status: 'Normal' }
    ];

    corpo.innerHTML = amostras.map(r => `
        <tr>
            <td><code>${r.id}</code></td>
            <td>${r.data}</td>
            <td>${r.turno}</td>
            <td><strong>${r.tanque}</strong></td>
            <td style="${parseFloat(r.temp) > 26 ? 'color: var(--danger); font-weight: bold;' : ''}">${r.temp}</td>
            <td style="${parseFloat(r.o2) < 6.0 ? 'color: var(--danger); font-weight: bold;' : 'color: var(--accent);'}">${r.o2}</td>
            <td>${r.ph}</td>
            <td style="${parseFloat(r.amonia) > 0.03 ? 'color: var(--warning);' : ''}">${r.amonia}</td>
            <td><span class="status-indicator ${r.status === 'Normal' ? 'ok' : 'danger'}">${r.status}</span></td>
        </tr>
    `).join('');
}

function popularTabelaOcorrencias() {
    const corpo = document.getElementById('corpoTabelaOcorrencias');
    if (!corpo) return;

    const amostras = [
        { id: 'OCORR-501', data: '2026-01-10', tanque: 'TQ-01-TUBARAO', especie: 'Tubarão-Mangona', sintoma: 'Nado Irregular / Superfície', score: '8 / 10', grav: 'Critica', conduta: 'Aeração suplementar ligada de emergência e suspensão de visitas técnicas.' },
        { id: 'OCORR-502', data: '2026-01-10', tanque: 'TQ-02-RECIFE', especie: 'Cirurgião-Patela', sintoma: 'Recusa de Alimentacao', score: '6 / 10', grav: 'Moderada', conduta: 'Ajuste na recirculação de ozônio e adição de polivitamínico.' },
        { id: 'OCORR-503', data: '2026-01-17', tanque: 'TQ-01-TUBARAO', especie: 'Tubarão-Lixa', sintoma: 'Letargia & Brânquias Ofegantes', score: '9 / 10', grav: 'Critica', conduta: 'Redução manual de iluminação do pavilhão e resfriamento forçado via chiller portátil.' },
        { id: 'OCORR-504', data: '2026-01-24', tanque: 'TQ-03-PINGUIM', especie: 'Pinguim-de-Magalhães', sintoma: 'Stress Acustico', score: '7 / 10', grav: 'Moderada', conduta: 'Intervenção dos monitores para conter batidas nos vidros acrílicos.' },
        { id: 'OCORR-505', data: '2026-01-31', tanque: 'TQ-02-RECIFE', especie: 'Corais Staghorn', sintoma: 'Branqueamento Parcial', score: '8 / 10', grav: 'Critica', conduta: 'Troca parcial de água salgada a 24°C e adição de tamponador de pH.' }
    ];

    corpo.innerHTML = amostras.map(o => `
        <tr>
            <td><code>${o.id}</code></td>
            <td>${o.data}</td>
            <td>${o.tanque}</td>
            <td><strong>${o.especie}</strong></td>
            <td style="color: var(--warning);">${o.sintoma}</td>
            <td style="font-weight: bold; color: ${parseInt(o.score) >= 8 ? 'var(--danger)' : 'var(--warning)'};">${o.score}</td>
            <td><span class="status-indicator ${o.grav === 'Critica' ? 'danger' : 'ok'}">${o.grav}</span></td>
            <td style="font-size: 0.8rem; color: var(--text-muted);">${o.conduta}</td>
        </tr>
    `).join('');
}

function popularTabelaVisitacao() {
    const corpo = document.getElementById('corpoTabelaVisitacao');
    if (!corpo) return;

    const amostras = [
        { data: '2026-01-12', dia: 'Segunda', tipo: 'Dia Útil', vis: '912', ruido: '47.5 dB', racao: '148 kg', rec: 'R$ 74.500,00' },
        { data: '2026-01-13', dia: 'Terça', tipo: 'Dia Útil', vis: '1.020', ruido: '49.1 dB', racao: '152 kg', rec: 'R$ 83.640,00' },
        { data: '2026-01-16', dia: 'Sexta', tipo: 'Dia Útil', vis: '1.450', ruido: '53.8 dB', racao: '161 kg', rec: 'R$ 118.900,00' },
        { data: '2026-01-17', dia: 'Sábado', tipo: 'Fim de Semana (PICO)', vis: '5.240', ruido: '86.4 dB', racao: '198 kg', rec: 'R$ 429.680,00' },
        { data: '2026-01-18', dia: 'Domingo', tipo: 'Fim de Semana (PICO)', vis: '4.890', ruido: '84.2 dB', racao: '192 kg', rec: 'R$ 400.980,00' }
    ];

    corpo.innerHTML = amostras.map(v => `
        <tr>
            <td>${v.data}</td>
            <td><strong>${v.dia}</strong></td>
            <td>${v.tipo}</td>
            <td style="font-weight: bold; color: ${parseInt(v.vis.replace('.', '')) > 4000 ? 'var(--danger)' : 'var(--foam)'};">${v.vis}</td>
            <td style="font-weight: bold; color: ${parseFloat(v.ruido) > 75 ? 'var(--danger)' : 'var(--accent)'};">${v.ruido}</td>
            <td>${v.racao}</td>
            <td style="color: var(--accent);">${v.rec}</td>
        </tr>
    `).join('');
}

// 4. Copiar Snippet para o Colab
function copiarSnippetColab() {
    const codigo = `import pandas as pd

# Carregando bases oficiais do Aquário Municipal de SP via GitHub
df_qualidade = pd.read_csv('https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/qualidade_agua.csv')
df_visitacao = pd.read_csv('https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/visitacao_diaria.csv')
df_tanques = pd.read_json('https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/tanques_recintos.json')
df_ocorrencias = pd.read_json('https://raw.githubusercontent.com/ChiaviniK/case-aquario-dados/main/dados/ocorrencias_veterinarias.json')

print("Bases carregadas com sucesso!")
print(df_qualidade.head())`;

    navigator.clipboard.writeText(codigo).then(() => {
        const btn = document.getElementById('btnCopiarColab');
        if (btn) {
            const originalText = btn.textContent;
            btn.textContent = '✅ Código Copiado com Sucesso!';
            btn.style.background = 'var(--accent)';
            setTimeout(() => {
                btn.textContent = originalText;
                btn.style.background = '';
            }, 3000);
        }
    });
}
