import streamlit as st
import time

from data_matematicas import reactivos_matematicas
from engine_matematicas import generar_examen_ceneval, calificar_examen

try:
    st.set_page_config(page_title="Competencias Matemáticas", layout="wide", page_icon="🔢")
except st.errors.StreamlitAPIException:
    pass # Ya se configuró en app_main.py

# --- Estilos ---
st.markdown("""
<style>
.mat-card {
    background:rgba(255,255,255,0.05);
    border:1px solid rgba(255,255,255,0.1);
    border-radius:10px;
    padding:15px;
    margin-bottom:10px;
}
.tag-badge {
    display:inline-block;
    padding:3px 8px;
    border-radius:8px;
    font-size:0.75rem;
    font-weight:600;
    margin-right:5px;
    background:#2c3e50;
    color:#ecf0f1;
}
</style>
""", unsafe_allow_html=True)

MATERIAS_DISPONIBLES = list(set(r['materia'] for r in reactivos_matematicas))

# --- Estado de sesión ---
def init_math_state():
    defaults = {
        'math_modo': '1. Práctica por Temas',
        'examen_activo': False,
        'examen_preguntas': [],
        'examen_respuestas': {},
        'examen_inicio': 0,
        'examen_duracion_min': 60,
        'examen_calificado': False,
        'examen_resultado': None
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_math_state()

def render_sidebar_math():
    init_math_state()
    st.sidebar.title("🔢 Competencias Matemáticas")
    st.sidebar.markdown("---")
    
    modo = st.sidebar.radio("📚 Módulo Matemático", [
        "1. Práctica por Temas",
        "2. Simulador CENEVAL EGEL",
        "3. Panel de Administración"
    ])
    
    st.sidebar.markdown("---")
    return modo

def show_practica():
    st.title("📖 Práctica por Temas")
    
    col1, col2 = st.columns(2)
    with col1:
        materia_sel = st.selectbox("Selecciona Materia", ["Todas"] + MATERIAS_DISPONIBLES)
    
    temas = list(set(r['tema'] for r in reactivos_matematicas if (materia_sel == "Todas" or r['materia'] == materia_sel)))
    with col2:
        tema_sel = st.selectbox("Selecciona Tema", ["Todos"] + sorted(temas))
        
    reactivos_fil = [r for r in reactivos_matematicas if 
                     (materia_sel == "Todas" or r['materia'] == materia_sel) and
                     (tema_sel == "Todos" or r['tema'] == tema_sel)]
                     
    st.info(f"Mostrando {len(reactivos_fil)} reactivos")
    
    for r in reactivos_fil:
        with st.expander(f"{r['materia']} - {r['tema']}: {r['subtema']}"):
            st.markdown(f"<span class='tag-badge'>{r['nivel'].upper()}</span> <span class='tag-badge'>{r['tipo'].replace('_', ' ').upper()}</span>", unsafe_allow_html=True)
            st.write(f"**Pregunta:** {r['enunciado']}")
            
            if r['tipo'] in ['opcion_multiple', 'caso_integrador']:
                resp = st.radio("Opciones", r['opciones'], key=f"prac_rad_{r['id']}")
            else:
                resp = st.text_input("Tu respuesta (desarrollo/algebraica)", key=f"prac_txt_{r['id']}")
                
            if st.button("Verificar", key=f"prac_btn_{r['id']}"):
                from engine_matematicas import validar_respuesta_desarrollo
                is_correct = False
                if r['tipo'] in ['opcion_multiple', 'caso_integrador']:
                    is_correct = (resp == r['respuesta_correcta'])
                else:
                    is_correct = validar_respuesta_desarrollo(resp, r['respuesta_correcta'])
                    
                if is_correct:
                    st.success("✅ ¡Correcto!")
                else:
                    st.error("❌ Incorrecto")
                    st.info(f"**Respuesta esperada:** {r['respuesta_correcta']}")
                    
                st.markdown(f"**📖 Justificación:** {r['justificacion']}")
                st.caption(f"📚 Ref: {r['referencia']}")

def show_simulador():
    st.title("⏱️ Simulador CENEVAL EGEL")
    
    if not st.session_state.examen_activo and not st.session_state.examen_calificado:
        st.subheader("Configuración del Examen")
        materias_sel = st.multiselect("Materias a incluir", MATERIAS_DISPONIBLES, default=MATERIAS_DISPONIBLES)
        n_preg = st.selectbox("Número de preguntas", [20, 40, 60, 80, 100, 160], index=1)
        duracion = st.number_input("Duración (minutos)", min_value=10, max_value=240, value=60)
        
        if st.button("🚀 Iniciar Simulación"):
            if not materias_sel:
                st.warning("Selecciona al menos una materia.")
                return
            
            preguntas = generar_examen_ceneval(reactivos_matematicas, materias_sel, n_preg)
            st.session_state.examen_preguntas = preguntas
            st.session_state.examen_respuestas = {}
            st.session_state.examen_inicio = time.time()
            st.session_state.examen_duracion_min = duracion
            st.session_state.examen_activo = True
            st.session_state.examen_calificado = False
            st.rerun()
            
    elif st.session_state.examen_activo:
        elapsed = time.time() - st.session_state.examen_inicio
        remaining = (st.session_state.examen_duracion_min * 60) - elapsed
        
        if remaining <= 0:
            st.error("⏰ ¡Tiempo agotado!")
            st.session_state.examen_activo = False
            st.session_state.examen_calificado = True
            st.session_state.examen_resultado = calificar_examen(st.session_state.examen_preguntas, st.session_state.examen_respuestas)
            st.rerun()
            
        mins, secs = divmod(int(remaining), 60)
        st.metric("⏳ Tiempo Restante", f"{mins:02d}:{secs:02d}")
        
        st.markdown("---")
        for i, r in enumerate(st.session_state.examen_preguntas):
            st.markdown(f"### Reactivo {i+1} ({r['materia']})")
            st.write(r['enunciado'])
            
            key = f"sim_resp_{r['id']}"
            if r['tipo'] in ['opcion_multiple', 'caso_integrador']:
                opciones = ["(Sin responder)"] + r['opciones']
                
                idx = 0
                val_prev = st.session_state.examen_respuestas.get(r['id'])
                if val_prev in opciones:
                    idx = opciones.index(val_prev)
                    
                resp = st.radio(f"Opciones (R{i+1})", opciones, index=idx, key=key, label_visibility="collapsed")
                if resp != "(Sin responder)":
                    st.session_state.examen_respuestas[r['id']] = resp
                elif r['id'] in st.session_state.examen_respuestas:
                    del st.session_state.examen_respuestas[r['id']]
            else:
                val_prev = st.session_state.examen_respuestas.get(r['id'], "")
                resp = st.text_input("Respuesta", value=val_prev, key=key)
                if resp:
                    st.session_state.examen_respuestas[r['id']] = resp
            st.markdown("---")
            
        if st.button("✅ Terminar y Calificar Examen"):
            st.session_state.examen_activo = False
            st.session_state.examen_calificado = True
            st.session_state.examen_resultado = calificar_examen(st.session_state.examen_preguntas, st.session_state.examen_respuestas)
            st.rerun()
            
    elif st.session_state.examen_calificado:
        res = st.session_state.examen_resultado
        st.subheader("📊 Resultados del Simulacro")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Puntaje", f"{res['puntaje']} / {res['total']}")
        col2.metric("Efectividad", f"{res['calificacion_100']:.1f}%")
        col3.markdown(f"**Nivel CENEVAL:** <br><span style='color:{res['color']}; font-size:1.2rem; font-weight:bold;'>{res['nivel']}</span>", unsafe_allow_html=True)
        
        st.markdown("### Desglose por Área")
        for mat, d in res['desglose'].items():
            pct = (d['correctas'] / d['total']) * 100 if d['total'] > 0 else 0
            st.write(f"**{mat}**: {d['correctas']}/{d['total']} ({pct:.1f}%)")
            st.progress(pct / 100)
            
        st.markdown("### Retroalimentación")
        for i, r in enumerate(st.session_state.examen_preguntas):
            with st.expander(f"Reactivo {i+1}: {r['materia']}"):
                resp_usr = st.session_state.examen_respuestas.get(r['id'], "(Sin respuesta)")
                st.write(f"**Pregunta:** {r['enunciado']}")
                st.write(f"**Tu respuesta:** {resp_usr}")
                st.write(f"**Respuesta correcta:** {r['respuesta_correcta']}")
                st.write(f"**Justificación:** {r['justificacion']}")
        
        if st.button("🔄 Nuevo Simulacro"):
            st.session_state.examen_calificado = False
            st.session_state.examen_activo = False
            st.rerun()

def show_admin():
    st.title("⚙️ Panel de Administración (Reactivos)")
    pwd = st.text_input("Contraseña de Administrador", type="password")
    
    if pwd == "admin123":
        st.success("Acceso concedido")
        st.dataframe(reactivos_matematicas)
        st.download_button(
            "⬇️ Exportar Banco a JSON",
            data=str(reactivos_matematicas).encode('utf-8'),
            file_name="reactivos_mat_backup.json",
            mime="application/json"
        )
    elif pwd:
        st.error("Contraseña incorrecta")

if __name__ == "__main__":
    modo = render_sidebar_math()
    
    if modo == "1. Práctica por Temas":
        show_practica()
    elif modo == "2. Simulador CENEVAL EGEL":
        show_simulador()
    elif modo == "3. Panel de Administración":
        show_admin()
