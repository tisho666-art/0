# Módulo de Datos: Banco de Flashcards (Datos que no perdonan)

flashcards = [
    # --- PLAZOS LEGALES (DÍAS NATURALES VS HÁBILES) ---
    {
        "pregunta": "¿Cuál es el plazo para interponer un Juicio para la Protección de los Derechos Político-Electorales (JDC) tras la notificación de la negativa del trámite (Instancia Administrativa)?",
        "respuesta": "**4 días.** \nRegla de oro: Durante los procesos electorales locales y federales, TODOS los días y horas son hábiles.",
        "nota_de_oro": "Aprende el '4'. Casi todos los medios de impugnación locales y federales (JIN, JDC, RAP) caducan a los 4 días de notificado el acto."
    },
    {
        "pregunta": "¿Con cuánta anticipación debe la Comisión Nacional de Vigilancia (CNV) emitir su recomendación sobre los escenarios de distritación nacional antes de su aprobación por el Consejo General?",
        "respuesta": "Al menos **30 días naturales** antes de la fecha programada para su aprobación.",
        "nota_de_oro": "La CNV es el órgano de vigilancia de los partidos. Siempre deben conocer la geografía un mes antes de que el Consejo General la vote."
    },
    {
        "pregunta": "Plazo máximo para que los partidos registren sus ingresos y gastos en el Sistema Integral de Fiscalización (SIF).",
        "respuesta": "**3 días (72 horas)** posteriores a la realización de la operación contable.",
        "nota_de_oro": "El famoso 'Tiempo Real' en fiscalización significa exactamente 3 días. Si facturas el lunes, el jueves ya estás en registro extemporáneo."
    },
    {
        "pregunta": "¿Cuál es el plazo límite de campaña electoral para que una emisora de radio/TV reponga un spot omitido?",
        "respuesta": "La reprogramación debe ocurrir **dentro de los 3 días hábiles** siguientes a la notificación del INE, o a más tardar el último día de la campaña.",
        "nota_de_oro": "Si el spot no se transmite antes de la veda electoral (miércoles previo a la elección), ya no sirve reponerlo. Procederá sanción directa."
    },
    {
        "pregunta": "¿Cuándo concluyen las Campañas Anuales Intensas (CAI) en el año previo a una elección federal?",
        "respuesta": "A más tardar el **15 de diciembre** del año previo a la elección (Art. 138 LGIPE).",
        "nota_de_oro": "Esta fecha marca el cierre masivo de los MAC. En año electoral regular, en enero y febrero solo se atienden reposiciones, no nuevas inscripciones."
    },

    # --- QUÓRUMS Y SESIONES ---
    {
        "pregunta": "¿Qué quórum se requiere para que el Consejo General del INE pueda sesionar válidamente?",
        "respuesta": "La asistencia de **la mayoría de los Consejeros Electorales (es decir, 6 de los 11)**, entre los que debe estar obligatoriamente el Consejero Presidente.",
        "nota_de_oro": "11 consejeros en total. La mitad más uno = 6. Los representantes de partido cuentan para debatir, pero NO hacen quórum para votar."
    },
    {
        "pregunta": "¿Quiénes integran la Comisión Nacional de Vigilancia (CNV) con derecho a voz y VOTO?",
        "respuesta": "Solo tienen derecho a voz y **voto los representantes de los Partidos Políticos Nacionales**. El Presidente de la CNV (Director Ejecutivo del RFE) y el Secretario solo tienen voz.",
        "nota_de_oro": "Curiosidad de poder: En los Consejos del INE, los partidos NO votan. Pero en las Comisiones de Vigilancia (del padrón), los partidos SÍ votan y el funcionario del INE no."
    },
    {
        "pregunta": "¿Cuántos días de anticipación se requieren para convocar a una Sesión Extraordinaria de una Junta Distrital Ejecutiva?",
        "respuesta": "Al menos **24 horas** de anticipación.",
        "nota_de_oro": "Ordinarias = 48 horas o más. Extraordinarias = 24 horas. Urgentes = de inmediato (sin plazo fijo)."
    },
    {
        "pregunta": "Para imponer la sanción de Pérdida de Registro a un partido político por incumplimiento grave, ¿qué votación requiere el Consejo General?",
        "respuesta": "**Votación calificada: Dos terceras partes** de los miembros del Consejo General (al menos 8 de los 11 consejeros).",
        "nota_de_oro": "Matar a un partido es la sanción máxima. No se aprueba por mayoría simple (6), se requieren 8 votos (Mayoría Calificada)."
    },

    # --- PORCENTAJES Y REPRESENTACIÓN ---
    {
        "pregunta": "¿Qué porcentaje mínimo de la Votación Válida Emitida (VVE) necesita un Partido Político Nacional para conservar su registro?",
        "respuesta": "El **3%** de la VVE en alguna de las elecciones federales (Presidente, Senadores o Diputados).",
        "nota_de_oro": "No es el 3% del padrón. Es el 3% de los votos válidos de los que sí fueron a votar."
    },
    {
        "pregunta": "En las Listas de Representación Proporcional (Plurinominales) al Senado, ¿qué porcentaje de alternancia de género se exige?",
        "respuesta": "**100% de paridad y alternancia.** La lista debe integrarse alternando fórmulas de distinto género (Mujer-Hombre-Mujer o Hombre-Mujer-Hombre) hasta agotar la lista.",
        "nota_de_oro": "La 'Fórmula Cremallera'. Y además, el suplente debe ser del mismo género que el propietario (para evitar 'Juanitas')."
    },
    {
        "pregunta": "¿Cuál es el tope Constitucional de sobrerrepresentación en la Cámara de Diputados para un partido político?",
        "respuesta": "Ningún partido podrá contar con un número de diputados (sumando ambos principios) que representen un porcentaje del total de la Cámara que exceda en **8 puntos** a su porcentaje de votación nacional emitida.",
        "nota_de_oro": "La famosa cláusula del 8%. Si ganaste el 40% de los votos, no puedes tener más del 48% de la cámara (es decir, 240 diputados máximo)."
    },
    {
        "pregunta": "Para solicitar una Consulta Popular, ¿qué porcentaje de ciudadanos de la Lista Nominal se requiere?",
        "respuesta": "Al menos el **2%** de los inscritos en la Lista Nominal de Electores.",
        "nota_de_oro": "Cuidado con la trampa: Revocación de Mandato pide el 3%, Consulta Popular pide el 2%."
    },
    {
        "pregunta": "Para que los resultados de una Revocación de Mandato sean vinculantes (obligatorios), ¿qué porcentaje de participación se exige?",
        "respuesta": "Debe participar al menos el **40%** de las personas inscritas en la Lista Nominal de Electores.",
        "nota_de_oro": "Si vota el 39%, aunque todos voten por revocar, no tiene efectos jurídicos."
    },

    # --- PROCEDIMIENTOS DEL RFE ---
    {
        "pregunta": "¿Cuántos intentos de notificación en domicilio se deben realizar antes de aplicar la exclusión de un ciudadano por Suspensión de Derechos si no acudió a aclarar su situación?",
        "respuesta": "**Dos notificaciones en domicilio.** (Si no atiende, se levanta razón y se dicta la baja en estrados).",
        "nota_de_oro": "El debido proceso exige buscar al ciudadano. 1era visita, si no está se deja citatorio. 2da visita, se notifica. Si de plano no vive ahí, se da de baja."
    },
    {
        "pregunta": "¿Qué es la VVE (Votación Válida Emitida) y cómo se calcula matemáticamente?",
        "respuesta": "VVE = Votación Total Emitida - (Votos Nulos + Votos por Candidatos No Registrados).",
        "nota_de_oro": "Es la base para saber si un partido llegó al 3%. Los nulos no cuentan para la repartición del pastel."
    },
    {
        "pregunta": "¿Quién nombra a los Vocales Ejecutivos de las Juntas Locales y Distritales?",
        "respuesta": "El **Secretario Ejecutivo** del INE, mediante acuerdo que se somete a aprobación del Consejo General.",
        "nota_de_oro": "Toda la estructura desconcentrada del SPEN depende orgánicamente de la Secretaría Ejecutiva del Instituto."
    },
    {
        "pregunta": "En caso de empate en una elección municipal o de diputados, ¿qué procede constitucionalmente?",
        "respuesta": "Se convoca a una **Elección Extraordinaria**. El desempate no se hace por 'volados' ni por designación del congreso.",
        "nota_de_oro": "Empate exacto = Nulidad de facto y se repite la elección."
    },
    {
        "pregunta": "¿Hasta qué fecha pueden los Partidos Políticos hacer observaciones a la Lista Nominal de Electores que se utilizará en la Jornada Electoral?",
        "respuesta": "Tienen como fecha límite el **15 de abril** del año de la elección.",
        "nota_de_oro": "Después del 15 de abril, el RFE congela e imprime la Lista Definitiva con Fotografía. Ya no hay marcha atrás."
    },
    {
        "pregunta": "Si un MAC (Módulo) es asaltado y roban credenciales para votar, ¿ante qué autoridad debe presentar denuncia el Vocal del RFE o el Vocal Ejecutivo?",
        "respuesta": "Ante la **Fiscalía Especializada en materia de Delitos Electorales (FISEL)** y dar vista a la DERFE y Dirección Jurídica del INE.",
        "nota_de_oro": "No se denuncia en el MP común por robo simple. Es robo de material electoral, que es delito federal en la LGMDE."
    }
]
