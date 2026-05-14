import random
import sympy

def generar_examen_ceneval(banco, materias, n_preguntas, semilla=None):
    if semilla is not None:
        random.seed(semilla)
    
    # Filtrar por materias
    filtrado = [r for r in banco if r['materia'] in materias]
    
    if len(filtrado) <= n_preguntas:
        seleccion = filtrado.copy()
        random.shuffle(seleccion)
        return seleccion
        
    # Distribucion proporcional
    materias_count = {m: len([r for r in filtrado if r['materia'] == m]) for m in materias}
    total_filtrado = len(filtrado)
    
    seleccion = []
    for m in materias:
        if total_filtrado > 0:
            n_materia = int((materias_count[m] / total_filtrado) * n_preguntas)
            disponibles = [r for r in filtrado if r['materia'] == m]
            seleccion.extend(random.sample(disponibles, min(n_materia, len(disponibles))))
        
    # Si faltan preguntas por redondeo, llenar con randoms de las restantes
    faltantes = n_preguntas - len(seleccion)
    if faltantes > 0:
        ids_seleccionados = {r['id'] for r in seleccion}
        restantes = [r for r in filtrado if r['id'] not in ids_seleccionados]
        seleccion.extend(random.sample(restantes, min(faltantes, len(restantes))))
        
    random.shuffle(seleccion)
    return seleccion

def validar_respuesta_desarrollo(respuesta_usuario, respuesta_correcta):
    if not respuesta_usuario:
        return False
        
    try:
        # Intenta parsear como float primero (tolerancia numerica)
        val_usr = float(respuesta_usuario)
        val_cor = float(respuesta_correcta)
        return abs(val_usr - val_cor) < 1e-5
    except ValueError:
        pass
        
    try:
        # Parsing algebraico con sympy
        expr_usr = sympy.sympify(respuesta_usuario.replace('^', '**'))
        expr_cor = sympy.sympify(respuesta_correcta.replace('^', '**'))
        diff = sympy.simplify(expr_usr - expr_cor)
        return diff == 0
    except Exception:
        # Comparación de string como fallback
        return str(respuesta_usuario).strip().lower() == str(respuesta_correcta).strip().lower()

def calificar_examen(reactivos, respuestas_usuario):
    puntaje = 0
    desglose = {}
    
    for r in reactivos:
        materia = r['materia']
        if materia not in desglose:
            desglose[materia] = {'correctas': 0, 'total': 0}
            
        desglose[materia]['total'] += 1
        
        resp_usr = respuestas_usuario.get(r['id'])
        if resp_usr is None or resp_usr == "":
            continue
            
        is_correct = False
        if r['tipo'] in ['opcion_multiple', 'caso_integrador']:
            # Extraer letra si es A) B) etc.
            if isinstance(resp_usr, str) and ')' in resp_usr:
                is_correct = (resp_usr == r['respuesta_correcta'])
            else:
                is_correct = (resp_usr == r['respuesta_correcta'])
        elif r['tipo'] == 'desarrollo':
            is_correct = validar_respuesta_desarrollo(resp_usr, r['respuesta_correcta'])
            
        if is_correct:
            puntaje += 1
            desglose[materia]['correctas'] += 1
            
    total = len(reactivos)
    calificacion_100 = (puntaje / total) * 100 if total > 0 else 0
    
    # Nivel EGEL CENEVAL
    if calificacion_100 < 60:
        nivel = "Aún no satisfactorio"
        color = "#FF4B4B"
    elif calificacion_100 < 80:
        nivel = "Satisfactorio"
        color = "#FFA500"
    else:
        nivel = "Sobresaliente"
        color = "#4CAF50"
        
    return {
        'puntaje': puntaje,
        'total': total,
        'calificacion_100': calificacion_100,
        'nivel': nivel,
        'color': color,
        'desglose': desglose
    }
