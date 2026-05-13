# =========================================================
# APP.PY - SISTEMA ESPECIALISTA AERONÁUTICO
# =========================================================

import streamlit as st
from sistema_especialista import SistemaEspecialista

# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="AeroMind AI",
    page_icon="🛬",
    layout="wide"
)

# =========================================================
# CSS
# =========================================================

FUNDO = "https://images.unsplash.com/photo-1436491865332-7a61a109cc05"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@400;700&display=swap');

.stApp {{
    background-image:
        linear-gradient(rgba(4,8,18,0.88), rgba(4,8,18,0.94)),
        url("{FUNDO}");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    font-family: 'Share Tech Mono', monospace;
}}

section.main > div {{ padding-top: 1.5rem; }}
.block-container {{ padding-top: 0.5rem; max-width: 1280px; }}

h1, h2, h3, p, label, div {{ color: #c8d8e8 !important; }}

/* ── TOPO ── */
.hud-header {{
    text-align: center;
    padding: 24px 0 18px;
    border-bottom: 1px solid #1e3a5f;
    margin-bottom: 28px;
}}
.hud-title {{
    font-family: 'Orbitron', sans-serif;
    font-size: 42px;
    font-weight: 700;
    color: #4fc3f7 !important;
    letter-spacing: 8px;
    text-transform: uppercase;
}}
.hud-title span {{ color: #ffffff !important; }}
.hud-sub {{
    font-size: 11px;
    letter-spacing: 3px;
    color: #3a6a8a !important;
    margin-top: 6px;
    text-transform: uppercase;
}}

/* ── PAINÉIS ── */
.hud-panel {{
    background: rgba(10,14,26,0.85);
    border: 1px solid #1e3a5f;
    border-radius: 4px;
    padding: 22px 24px;
}}

.panel-label {{
    font-size: 10px;
    letter-spacing: 3px;
    color: #3a6a8a !important;
    text-transform: uppercase;
    margin-bottom: 16px;
    border-bottom: 1px solid #1a2a3a;
    padding-bottom: 8px;
}}

/* ── CHECKBOXES ── */
.stCheckbox label {{
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 12px !important;
    letter-spacing: 1px !important;
    color: #8aaac8 !important;
}}
.stCheckbox label:hover {{ color: #c8d8e8 !important; }}

/* ── STATUS CARD ── */
.status-card {{
    background: rgba(10,14,26,0.9);
    border-radius: 4px;
    padding: 28px;
    text-align: center;
    border: 1px solid;
    margin-bottom: 16px;
}}
.status-label {{
    font-size: 10px;
    letter-spacing: 4px;
    color: #3a6a8a !important;
    text-transform: uppercase;
    margin-bottom: 12px;
}}
.status-value {{
    font-family: 'Orbitron', sans-serif;
    font-size: 28px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 0;
}}

/* ── REGRAS ── */
.rule-row {{
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 9px 0;
    border-bottom: 1px solid #0f1e2e;
    font-size: 12px;
    color: #8aaac8 !important;
    line-height: 1.5;
}}
.rule-dot {{
    width: 6px;
    height: 6px;
    border-radius: 50%;
    margin-top: 5px;
    flex-shrink: 0;
}}

/* ── EXPLICAÇÕES ── */
.expl-row {{
    border-left: 3px solid #1e5a8a;
    background: rgba(30,58,90,0.15);
    padding: 12px 16px;
    border-radius: 0 4px 4px 0;
    margin-bottom: 10px;
    font-size: 12px;
    color: #8aaac8 !important;
    line-height: 1.6;
}}

/* ── MÉTRICAS ── */
.metric-card {{
    background: rgba(10,14,26,0.85);
    border: 1px solid #1e3a5f;
    border-radius: 4px;
    padding: 20px;
    text-align: center;
}}
.metric-val {{
    font-family: 'Orbitron', sans-serif;
    font-size: 26px;
    font-weight: 700;
    color: #4fc3f7 !important;
    margin-bottom: 4px;
}}
.metric-desc {{
    font-size: 10px;
    letter-spacing: 2px;
    color: #3a6a8a !important;
    text-transform: uppercase;
}}

/* ── RUNWAY VISUAL ── */
.runway-wrap {{
    background: rgba(10,14,26,0.9);
    border: 1px solid #1e3a5f;
    border-radius: 4px;
    padding: 12px;
    margin-bottom: 16px;
}}

/* esconde toolbar streamlit */
#MainMenu, footer, header {{ visibility: hidden; }}
</style>
""", unsafe_allow_html=True)

# =========================================================
# CABEÇALHO
# =========================================================

st.markdown("""
<div class="hud-header">
    <div class="hud-title">AERO<span>MIND</span> AI</div>
    <div class="hud-sub">Sistema Especialista · Avaliação de Segurança Operacional de Pistas</div>
</div>
""", unsafe_allow_html=True)

# =========================================================
# SISTEMA
# =========================================================

sistema = SistemaEspecialista()

# =========================================================
# LAYOUT
# =========================================================

col1, col2 = st.columns([1.2, 1], gap="large")

# =========================================================
# ENTRADAS
# =========================================================

CONDICOES = [
    ("vento_forte",        "VENTO FORTE",         "Rajadas elevadas e instabilidade lateral"),
    ("chuva_intensa",      "CHUVA INTENSA",        "Precipitação severa reduzindo aderência"),
    ("baixa_visibilidade", "BAIXA VISIBILIDADE",   "Dificuldade visual para aproximação"),
    ("pista_molhada",      "PISTA MOLHADA",        "Superfície com baixa aderência"),
    ("neblina",            "NEBLINA",              "Neblina intensa próxima à pista"),
    ("objetos_pista",      "OBJETOS NA PISTA",     "Presença de FOD na pista"),
    ("falha_iluminacao",   "FALHA DE ILUMINAÇÃO",  "Sistema luminoso comprometido"),
    ("temperatura_extrema","TEMPERATURA EXTREMA",  "Temperatura fora do padrão operacional"),
    ("freio_comprometido", "FREIO COMPROMETIDO",   "Capacidade de frenagem reduzida"),
    ("trafego_intenso",    "TRÁFEGO INTENSO",      "Fluxo elevado de aeronaves"),
    ("pista_escorregadia", "PISTA ESCORREGADIA",   "Condição severa de aderência"),
    ("manutencao_pendente","MANUTENÇÃO PENDENTE",  "Pendências técnicas operacionais"),
]

fatos = {}

with col1:
    st.markdown('<div class="hud-panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-label">▸ Condições Operacionais</div>', unsafe_allow_html=True)

    for key, label, tooltip in CONDICOES:
        fatos[key] = st.checkbox(label, help=tooltip, key=key)

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# ANÁLISE
# =========================================================

classificacao_final, resultados = sistema.analisar(fatos)

STATUS_CFG = {
    "Operação Segura":   {"cor": "#00e676", "borda": "#004020", "bg": "rgba(0,40,20,0.4)",  "icone": "✔"},
    "Atenção":           {"cor": "#ffca28", "borda": "#403000", "bg": "rgba(40,30,0,0.4)",  "icone": "⚠"},
    "Alto Risco":        {"cor": "#ff7043", "borda": "#401800", "bg": "rgba(40,10,0,0.4)",  "icone": "⬡"},
    "Operação Proibida": {"cor": "#ef5350", "borda": "#400000", "bg": "rgba(40,0,0,0.4)",   "icone": "✖"},
}

cfg = STATUS_CFG.get(classificacao_final, STATUS_CFG["Operação Segura"])

regras_ativadas  = [r["conclusao"] + " — " + r.get("regra", "") for r in resultados if r.get("regra")]
explicacoes      = [r.get("explicacao", "") for r in resultados if r.get("explicacao")]

# =========================================================
# RESULTADO
# =========================================================

with col2:

    # -- status principal
    st.markdown(f"""
    <div class="status-card" style="border-color:{cfg['borda']};background:{cfg['bg']};">
        <div class="status-label">▸ Status Operacional</div>
        <div class="status-value" style="color:{cfg['cor']} !important;">
            {cfg['icone']} {classificacao_final.upper()}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # -- pista visual (SVG inline)
    rwy_fill   = "#1a1e1a" if classificacao_final == "Operação Segura" \
            else "#1a1500" if classificacao_final == "Atenção" \
            else "#1a0a00" if classificacao_final == "Alto Risco" \
            else "#1a0000"

    papi_colors = {
        "Operação Segura":   ["#00e676","#00e676","#ef5350","#ef5350"],
        "Atenção":           ["#ef5350","#ffca28","#ffca28","#00e676"],
        "Alto Risco":        ["#ef5350","#ef5350","#ffca28","#00e676"],
        "Operação Proibida": ["#ef5350","#ef5350","#ef5350","#ef5350"],
    }
    pc = papi_colors.get(classificacao_final, papi_colors["Operação Segura"])

    st.markdown(f"""
    <div class="runway-wrap">
    <svg viewBox="0 0 520 180" xmlns="http://www.w3.org/2000/svg" style="width:100%;display:block;">
        <defs>
            <radialGradient id="sky2" cx="50%" cy="30%" r="80%">
                <stop offset="0%" stop-color="#0a1628"/>
                <stop offset="100%" stop-color="#060b14"/>
            </radialGradient>
        </defs>
        <rect width="520" height="180" fill="url(#sky2)"/>
        <rect y="115" width="520" height="65" fill="#0a0e0a"/>
        <!-- pista -->
        <polygon points="60,175 460,175 360,115 160,115" fill="{rwy_fill}"/>
        <!-- luzes borda esq -->
        <circle cx="60"  cy="175" r="3" fill="{cfg['cor']}" opacity=".9"/>
        <circle cx="110" cy="155" r="3" fill="{cfg['cor']}" opacity=".9"/>
        <circle cx="160" cy="138" r="3" fill="{cfg['cor']}" opacity=".9"/>
        <circle cx="210" cy="125" r="3" fill="{cfg['cor']}" opacity=".9"/>
        <circle cx="260" cy="117" r="3" fill="{cfg['cor']}" opacity=".9"/>
        <!-- luzes borda dir -->
        <circle cx="460" cy="175" r="3" fill="{cfg['cor']}" opacity=".9"/>
        <circle cx="410" cy="155" r="3" fill="{cfg['cor']}" opacity=".9"/>
        <circle cx="360" cy="138" r="3" fill="{cfg['cor']}" opacity=".9"/>
        <circle cx="310" cy="125" r="3" fill="{cfg['cor']}" opacity=".9"/>
        <!-- centerline -->
        <rect x="259" y="130" width="2" height="10" fill="white" opacity=".2"/>
        <rect x="259" y="148" width="2" height="10" fill="white" opacity=".2"/>
        <rect x="259" y="166" width="2" height="10" fill="white" opacity=".2"/>
        <!-- designator -->
        <text x="260" y="170" text-anchor="middle" font-family="monospace" font-size="14"
              font-weight="700" fill="#2a3a2a">28R</text>
        <!-- PAPI -->
        <text x="72" y="128" font-family="monospace" font-size="8" fill="#3a5a7a">PAPI</text>
        <rect x="72"  y="132" width="9" height="5" rx="1" fill="{pc[0]}"/>
        <rect x="84"  y="132" width="9" height="5" rx="1" fill="{pc[1]}"/>
        <rect x="96"  y="132" width="9" height="5" rx="1" fill="{pc[2]}"/>
        <rect x="108" y="132" width="9" height="5" rx="1" fill="{pc[3]}"/>
        <!-- status text -->
        <rect x="155" y="60" width="210" height="36" rx="3" fill="#060b14" opacity=".85"/>
        <text x="260" y="79" text-anchor="middle" font-family="monospace" font-size="11"
              font-weight="700" fill="{cfg['cor']}" letter-spacing="2">
            {classificacao_final.upper()}
        </text>
        <text x="260" y="91" text-anchor="middle" font-family="monospace" font-size="8"
              fill="#3a6a8a">RWY 28R / 10L · SBGR TWR</text>
    </svg>
    </div>
    """, unsafe_allow_html=True)

    # -- regras ativadas
    st.markdown('<div class="hud-panel">', unsafe_allow_html=True)
    st.markdown('<div class="panel-label">▸ Regras Ativadas</div>', unsafe_allow_html=True)

    if resultados:
        for r in resultados:
            conclusao = r.get("conclusao", "")
            regra     = r.get("regra", "Regra disparada")
            cor_regra = STATUS_CFG.get(conclusao, {}).get("cor", "#4fc3f7")
            st.markdown(f"""
            <div class="rule-row">
                <div class="rule-dot" style="background:{cor_regra};"></div>
                <div>{regra} <span style="color:{cor_regra} !important;">— {conclusao}</span></div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="rule-row">
            <div class="rule-dot" style="background:#00e676;"></div>
            <div>Nenhuma regra crítica ativada.</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# EXPLICAÇÕES
# =========================================================

st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div class="hud-panel">', unsafe_allow_html=True)
st.markdown('<div class="panel-label">▸ Justificativas Inteligentes</div>', unsafe_allow_html=True)

if explicacoes:
    for expl in explicacoes:
        st.markdown(f'<div class="expl-row">{expl}</div>', unsafe_allow_html=True)
else:
    st.markdown("""
    <div class="expl-row">
        Todas as condições operacionais encontram-se dentro dos padrões aceitáveis de segurança.
    </div>
    """, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# MÉTRICAS
# =========================================================

st.markdown("<br>", unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)

with m1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-val">{len(resultados)}</div>
        <div class="metric-desc">Regras Acionadas</div>
    </div>
    """, unsafe_allow_html=True)

with m2:
    ativos = sum(1 for v in fatos.values() if v)
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-val">{ativos}</div>
        <div class="metric-desc">Fatores Ativos</div>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-val" style="color:{cfg['cor']} !important;">{cfg['icone']}</div>
        <div class="metric-desc">{classificacao_final}</div>
    </div>
    """, unsafe_allow_html=True)