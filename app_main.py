import streamlit as st
import time
import random

# --- Módulos Propios ---
from data_cases import casos_practicos
from data_flashcards import flashcards
from engine_evaluator import calculate_score, get_performance_level, get_nota_de_oro

# --- Configuración Principal ---
st.set_page_config(page_title="SPEN 2026: Alto Rendimiento", layout="wide", page_icon="🏛️")

# ─── Estilos CSS Premium ───────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* Badges de eje */
.eje-badge {
    display:inline-block;
    padding:2px 10px;
    border-radius:12px;
    font-size:0.75rem;
    font-weight:600;
    margin-bottom:6px;
}
.eje-rfe        { background:#1a3a5c; color:#7ec8e3; }
.eje-fisc       { background:#2d1a5c; color:#b69cf7; }
.eje-radio      { background:#1a4c2d; color:#6ed5a0; }
.eje-incl       { background:#4c2d1a; color:#f5b16e; }
.eje-geo        { background:#3a1a1a; color:#f57c7c; }
.eje-cpeum      { background:#1a2a4c; color:#7ab3f5; }
.eje-lgipe      { background:#2a4c1a; color:#9ef57a; }
.eje-lgpp       { background:#4c3a1a; color:#f5d07a; }
.eje-lgsmime    { background:#1a4c4c; color:#7af5f5; }
.eje-demo       { background:#3a1a4c; color:#d07af5; }
.eje-consult    { background:#4c1a2a; color:#f57ab3; }
.eje-delitos    { background:#2a1a1a; color:#f5a07a; }
.eje-revoca     { background:#1a3a2a; color:#7af5b3; }

/* Tarjeta de progreso por eje */
.eje-card {
    background:rgba(255,255,255,0.05);
    border:1px solid rgba(255,255,255,0.08);
    border-radius:10px;
    padding:10px 14px;
    margin-bottom:8px;
}
.eje-card h4 { margin:0 0 4px 0; font-size:0.85rem; color:#ccc; }
</style>
""", unsafe_allow_html=True)

# ─── Mapa de colores por eje ──────────────────────────────────────────────────
EJE_CSS = {
    "RFE Avanzado":                "eje-rfe",
    "Fiscalización":               "eje-fisc",
    "Radio y TV":                  "eje-radio",
    "Inclusión y Paridad":         "eje-incl",
    "Geografía Electoral":         "eje-geo",
    "CPEUM":                       "eje-cpeum",
    "LGIPE":                       "eje-lgipe",
    "LGPP":                        "eje-lgpp",
    "LGSMIME":                     "eje-lgsmime",
    "Democracia Directa (Teoría)": "eje-demo",
    "Consulta Popular (LFCPo)":    "eje-consult",
    "Delitos Electorales":         "eje-delitos",
    "Revocación de Mandato":       "eje-revoca",
}

# ─── Estado de sesión ─────────────────────────────────────────────────────────
def init_state():
    defaults = {
        'score_casos': 0,
        'errores_casos': [],
        'casos_respondidos': set(),
        'start_time': time.time(),
        'flashcard_index': 0,
        'show_answer': False,
        'simulacro_mode': "Simulacro General (Aleatorio)",
        'current_cases_order': [],
        'exam_eje': None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v
    if not st.session_state.current_cases_order:
        ids = [c['id'] for c in casos_practicos]
        random.shuffle(ids)
        st.session_state.current_cases_order = ids

init_state()

# ─── Sidebar ──────────────────────────────────────────────────────────────────
def render_sidebar():
    st.sidebar.image(
        "https://upload.wikimedia.org/wikipedia/commons/4/4e/Logo_Instituto_Nacional_Electoral.svg",
        width=150
    )
    st.sidebar.title("🛠️ Panel SPEN Alto Rendimiento")

    elapsed = int(time.time() - st.session_state.start_time)
    mins, secs = divmod(elapsed, 60)
    st.sidebar.metric("⏱️ Tiempo de Sesión", f"{mins:02d}:{secs:02d}")

    n_resp = len(st.session_state.casos_respondidos)
    score = calculate_score(st.session_state.score_casos, n_resp) if n_resp > 0 else 0
    nivel, color = get_performance_level(score)

    st.sidebar.markdown(f"### 🎯 Efectividad: {score}%")
    st.sidebar.markdown(f"Casos Resueltos: **{n_resp}** / {len(casos_practicos)}")
    st.sidebar.markdown(f"<h4 style='color:{color};'>{nivel}</h4>", unsafe_allow_html=True)
    if n_resp > 0:
        st.sidebar.progress(score / 100)

    st.sidebar.markdown("---")
    modo = st.sidebar.radio("📚 Módulo", [
        "1. Dashboard y Nivel",
        "2. Simulador Cero Errores",
        "3. Examen por Ley / Eje",
        "4. Active Recall (Banco de Datos)",
        "5. Competencias Matemáticas"
    ])

    st.sidebar.markdown("---")
    if st.sidebar.button("🔄 Reiniciar Estadísticas"):
        for k in ['score_casos','errores_casos','casos_respondidos',
                  'flashcard_index','show_answer','exam_eje']:
            if k in st.session_state:
                del st.session_state[k]
        st.session_state.start_time = time.time()
        st.session_state.simulacro_mode = "Simulacro General (Aleatorio)"
        ids = [c['id'] for c in casos_practicos]
        random.shuffle(ids)
        st.session_state.current_cases_order = ids
        st.rerun()

    return modo

# ─── Helper: badge HTML ───────────────────────────────────────────────────────
def badge(eje):
    css = EJE_CSS.get(eje, "eje-rfe")
    return f"<span class='eje-badge {css}'>{eje}</span>"

# ─── Vista: Dashboard ─────────────────────────────────────────────────────────
def show_dashboard():
    st.title("🏛️ Dashboard SPEN 2026: Rendimiento Cero Errores")

    # Resumen por eje
    ejes = {}
    for c in casos_practicos:
        ejes.setdefault(c['eje'], {'total': 0, 'ok': 0})
        ejes[c['eje']]['total'] += 1
        if c['id'] in st.session_state.casos_respondidos:
            ejes[c['eje']]['ok'] += 1  # simplificado; todos suman

    st.subheader("📊 Cobertura por Eje Temático")
    cols = st.columns(3)
    for idx, (eje, datos) in enumerate(sorted(ejes.items())):
        pct = int(datos['ok'] / datos['total'] * 100) if datos['total'] else 0
        with cols[idx % 3]:
            st.markdown(
                f"<div class='eje-card'>"
                f"{badge(eje)}"
                f"<h4>{datos['total']} casos · {pct}% visto</h4>"
                f"</div>",
                unsafe_allow_html=True
            )
            st.progress(pct / 100)

    st.markdown("---")
    st.subheader("⚠️ Talón de Aquiles (Errores)")
    if not st.session_state.errores_casos:
        st.success("¡Impecable! Sin errores registrados todavía.")
    else:
        temas_err = list({e['tema'] for e in st.session_state.errores_casos})
        st.warning(f"Tienes **{len(temas_err)}** áreas críticas por repasar.")
        for error in reversed(st.session_state.errores_casos):
            with st.expander(f"⚠️ {error['tema']}"):
                st.write(error['nota_oro'])

# ─── Vista: Simulador General ─────────────────────────────────────────────────
def show_simulador():
    st.title("⚖️ Simulador Estructural 'Cero Errores'")

    ejes_disponibles = sorted(set(c['eje'] for c in casos_practicos))
    opciones_filtro = ["Simulacro General (Aleatorio)"] + ejes_disponibles

    idx = opciones_filtro.index(st.session_state.simulacro_mode) \
        if st.session_state.simulacro_mode in opciones_filtro else 0
    selected_mode = st.selectbox("Estrategia de Estudio:", opciones_filtro, index=idx)

    if selected_mode != st.session_state.simulacro_mode:
        st.session_state.simulacro_mode = selected_mode
        if selected_mode == "Simulacro General (Aleatorio)":
            ids = [c['id'] for c in casos_practicos]
            random.shuffle(ids)
            st.session_state.current_cases_order = ids
        else:
            st.session_state.current_cases_order = [
                c['id'] for c in casos_practicos if c['eje'] == selected_mode
            ]
        st.rerun()

    casos_a_mostrar = [c for c in casos_practicos
                       if c['id'] in st.session_state.current_cases_order]
    casos_a_mostrar.sort(key=lambda x: st.session_state.current_cases_order.index(x['id']))
    _render_casos(casos_a_mostrar)

# ─── Vista: Examen por Ley / Eje ──────────────────────────────────────────────
GRUPOS = {
    "⚖️ Constitución (CPEUM)": ["CPEUM"],
    "📋 LGIPE": ["LGIPE"],
    "🏛️ Partidos (LGPP)": ["LGPP"],
    "🔍 Medios de Impugnación (LGSMIME)": ["LGSMIME"],
    "🗳️ Democracia Directa": ["Democracia Directa (Teoría)", "Consulta Popular (LFCPo)", "Revocación de Mandato"],
    "⚠️ Delitos Electorales": ["Delitos Electorales"],
    "🏅 Módulo Clásico (RFE / Fiscalización / Paridad)": [
        "RFE Avanzado", "Fiscalización", "Radio y TV", "Inclusión y Paridad", "Geografía Electoral"
    ],
}

def show_examen_por_ley():
    st.title("📜 Examen por Ley / Eje Temático")
    st.markdown("Elige un grupo de leyes para practicar en modo enfocado.")

    grupo_sel = st.selectbox("Grupo de Estudio:", list(GRUPOS.keys()))
    ejes_sel = GRUPOS[grupo_sel]

    casos_filtrados = [c for c in casos_practicos if c['eje'] in ejes_sel]
    st.info(f"**{len(casos_filtrados)} escenarios** disponibles en este grupo.")

    # Sub-filtro por eje dentro del grupo
    if len(ejes_sel) > 1:
        sub_opciones = ["Todos los ejes del grupo"] + ejes_sel
        sub_sel = st.selectbox("Sub-eje:", sub_opciones)
        if sub_sel != "Todos los ejes del grupo":
            casos_filtrados = [c for c in casos_filtrados if c['eje'] == sub_sel]

    _render_casos(casos_filtrados, collapsed=True)

# ─── Renderizado de casos (compartido) ────────────────────────────────────────
def _render_casos(casos, collapsed=False):
    st.markdown(f"**Mostrando {len(casos)} escenarios.**")
    for caso in casos:
        respondido = caso['id'] in st.session_state.casos_respondidos
        icon = "✅" if respondido else "📝"
        eje_html = badge(caso['eje'])
        header = f"{icon} {caso['tema']}"

        with st.expander(header, expanded=(not collapsed and not respondido)):
            st.markdown(eje_html, unsafe_allow_html=True)
            if caso.get('punto_de_quiebre') and caso['punto_de_quiebre'].startswith('Nivel'):
                st.caption(caso['punto_de_quiebre'])

            st.write(f"**📋 Escenario:** {caso['pregunta']}")

            radio_key = f"radio_{caso['id']}"
            respuesta_usuario = st.radio("Resolución:", caso['opciones'], key=radio_key)

            if st.button("Dictaminar", key=f"btn_{caso['id']}"):
                is_correct = (respuesta_usuario == caso['respuesta_correcta'])

                if caso['id'] not in st.session_state.casos_respondidos:
                    st.session_state.casos_respondidos.add(caso['id'])
                    if is_correct:
                        st.session_state.score_casos += 1
                    else:
                        err = {"tema": caso['tema'], "nota_oro": caso.get('nota_de_oro', '')}
                        if err not in st.session_state.errores_casos:
                            st.session_state.errores_casos.append(err)

                if is_correct:
                    st.success("✅ **Resolución Correcta**")
                else:
                    st.error("❌ **Resolución Incorrecta**")
                    st.info(f"**Respuesta correcta:** {caso['respuesta_correcta']}")

                st.markdown("---")
                if caso.get('justificacion_juridica'):
                    st.markdown(f"**⚖️ Fundamentación:** {caso['justificacion_juridica']}")
                if caso.get('punto_de_quiebre') and not caso['punto_de_quiebre'].startswith('Nivel'):
                    st.markdown(f"**🧠 Punto de Quiebre:** {caso['punto_de_quiebre']}")

                nota = get_nota_de_oro(is_correct, caso.get('nota_de_oro', ''))
                if nota:
                    st.warning(nota)

# ─── Vista: Active Recall ─────────────────────────────────────────────────────
def show_active_recall():
    st.title("🧠 Active Recall: Datos Duros")
    st.markdown("Plazos, quórums, porcentajes y procedimientos clave. Sin margen de error.")

    if st.session_state.flashcard_index >= len(flashcards):
        st.success("🎉 ¡Dominaste todo el banco de datos!")
        if st.button("Reiniciar Flashcards"):
            st.session_state.flashcard_index = 0
            st.session_state.show_answer = False
            st.rerun()
        return

    card = flashcards[st.session_state.flashcard_index]
    st.info(
        f"**Tarjeta {st.session_state.flashcard_index + 1} de {len(flashcards)}**\n\n"
        f"### ❓ {card['pregunta']}"
    )

    if not st.session_state.show_answer:
        if st.button("👁️ Mostrar Respuesta Oficial"):
            st.session_state.show_answer = True
            st.rerun()
    else:
        st.markdown("---")
        st.success(f"**📚 Respuesta Institucional:**\n\n{card['respuesta']}")
        if card.get('nota_de_oro'):
            st.warning(f"💡 **Nota de Oro:** {card['nota_de_oro']}")

        st.markdown("¿Dominaste el dato duro?")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("❌ Fallé / Dudé"):
                st.session_state.flashcard_index += 1
                st.session_state.show_answer = False
                st.rerun()
        with col2:
            if st.button("✅ Lo sabía bien"):
                st.session_state.flashcard_index += 1
                st.session_state.show_answer = False
                st.rerun()

# ─── Entry Point ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    modo = render_sidebar()

    if modo == "1. Dashboard y Nivel":
        show_dashboard()
    elif modo == "2. Simulador Cero Errores":
        show_simulador()
    elif modo == "3. Examen por Ley / Eje":
        show_examen_por_ley()
    elif modo == "4. Active Recall (Banco de Datos)":
        show_active_recall()
    elif modo == "5. Competencias Matemáticas":
        import matematicas_app
        modo_mat = matematicas_app.render_sidebar_math()
        if modo_mat == "1. Práctica por Temas":
            matematicas_app.show_practica()
        elif modo_mat == "2. Simulador CENEVAL EGEL":
            matematicas_app.show_simulador()
        elif modo_mat == "3. Panel de Administración":
            matematicas_app.show_admin()
