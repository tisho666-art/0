# Módulo de Datos: Casos Prácticos de Alto Rendimiento

casos_practicos = [
    # --- BLOQUE 1: RFE AVANZADO ---
    {
        "id": 1,
        "eje": "RFE Avanzado",
        "tema": "Protocolo Trans y Datos Personales",
        "pregunta": "Un ciudadano acude al MAC solicitando su credencial para votar. Su acta de nacimiento indica sexo masculino y nombre 'Juan', pero su expresión de género es femenina. El ciudadano no cuenta con un acta rectificada por reasignación sexo-genérica. Exige que la fotografía se tome con su apariencia actual y que en su credencial no sea visible el sexo. Como Vocal, ¿qué procedería según el Protocolo para Personas Trans?",
        "opciones": [
            "A) Negar el trámite hasta que presente su acta de nacimiento rectificada, ya que la fotografía debe coincidir con el sexo biológico original.",
            "B) Realizar el trámite tomando la fotografía con su expresión de género actual y ocultar el dato del sexo en la credencial a petición expresa del ciudadano.",
            "C) Tomar la fotografía con su apariencia actual, pero indicarle que el sexo debe ser forzosamente visible en la credencial porque así lo marca su acta vigente.",
            "D) Remitirlo a las oficinas de la DERFE para un análisis de usurpación de identidad antes de proceder."
        ],
        "respuesta_correcta": "B) Realizar el trámite tomando la fotografía con su expresión de género actual y ocultar el dato del sexo en la credencial a petición expresa del ciudadano.",
        "justificacion_juridica": "Acuerdo INE/CG164/2018 y Protocolo para adoptar las medidas tendientes a garantizar el derecho al voto de las personas trans. El dato del sexo puede ir encriptado en el código QR a solicitud del ciudadano.",
        "punto_de_quiebre": "Los distractores A y C asumen erróneamente que la expresión de género está sujeta a la rectificación legal del acta. El Protocolo Trans del INE garantiza que no se requiere cambio legal para que la foto refleje la identidad de la persona, ni para ocultar el dato del sexo en el plástico.",
        "nota_de_oro": "El respeto a la expresión de género en la fotografía del MAC NO requiere que el ciudadano haya hecho su cambio de identidad jurídico. Y el sexo (M/H) se oculta en la credencial solo si la persona lo pide y firma el formato."
    },
    {
        "id": 2,
        "eje": "RFE Avanzado",
        "tema": "Suspensión de Derechos Político-Electorales",
        "pregunta": "Recibes una notificación del Juez de Control informando que a un ciudadano se le dictó 'Auto de Vinculación a Proceso' por un delito electoral, dictándole como medida cautelar la presentación periódica (no está en prisión). ¿Procede la baja del Padrón Electoral por suspensión de derechos?",
        "opciones": [
            "A) Sí, porque el Auto de Vinculación a Proceso ya suspende los derechos según el Artículo 38 Constitucional.",
            "B) No, porque no se le dictó prisión preventiva, por lo que materialmente puede acudir a votar, amparado en el principio de presunción de inocencia.",
            "C) Sí, pero solo de manera temporal hasta que se emita la sentencia definitiva.",
            "D) No, la suspensión solo procede cuando hay sentencia condenatoria ejecutoriada, el auto de vinculación no es suficiente."
        ],
        "respuesta_correcta": "B) No, porque no se le dictó prisión preventiva, por lo que materialmente puede acudir a votar, amparado en el principio de presunción de inocencia.",
        "justificacion_juridica": "Criterio del TEPJF (Jurisprudencia 39/2013) y la SCJN. La suspensión de derechos del Art. 38 Constitucional solo es aplicable si el sujeto está privado de su libertad materialmente (prisión preventiva) o hay sentencia condenatoria.",
        "punto_de_quiebre": "El distractor A es la 'trampa textual' de la Constitución, pero la Corte ya determinó que si la persona no está en la cárcel física (solo firmando periódicamente), no pierde el derecho al voto (Presunción de Inocencia).",
        "nota_de_oro": "Auto de Formal Prisión / Vinculación a Proceso SIN prisión preventiva = Conserva su derecho a votar. Para que haya baja por suspensión, o está en la cárcel, o hay sentencia definitiva."
    },
    {
        "id": 3,
        "eje": "RFE Avanzado",
        "tema": "Voto de Mexicanos Residentes en el Extranjero (VMRE)",
        "pregunta": "Un ciudadano residente en Chicago quiere votar en la elección presidencial. Se inscribió en la Lista Nominal de Electores Residentes en el Extranjero (LNERE) para la modalidad 'Voto Postal', pero el día de la jornada está de visita en México. ¿Puede votar en una casilla especial?",
        "opciones": [
            "A) Sí, porque las casillas especiales cuentan con boletas para presidente para cualquier ciudadano mexicano.",
            "B) No, porque al inscribirse en la LNERE en la modalidad postal, fue dado de baja temporalmente de la Lista Nominal Nacional para evitar doble tributación de voto.",
            "C) Sí, pero solo presentando el sobre postal cerrado al Presidente de Casilla.",
            "D) No, porque tendría que acudir a la sede consular más cercana en Estados Unidos."
        ],
        "respuesta_correcta": "B) No, porque al inscribirse en la LNERE en la modalidad postal, fue dado de baja temporalmente de la Lista Nominal Nacional para evitar doble tributación de voto.",
        "justificacion_juridica": "LGIPE Art. 334. El ciudadano que se inscribe en la LNERE es excluido temporalmente de la Lista Nominal nacional para garantizar que no emita dos votos.",
        "punto_de_quiebre": "El distractor A es falso; el sistema en las casillas especiales (SICEE) detectará que el ciudadano no está en la lista nominal nacional sino en la de extranjeros, marcando un 'NO' rotundo.",
        "nota_de_oro": "Inscribirse en el extranjero = Borrado temporal en México. No pueden llegar a una casilla especial a intentar votar si ya pidieron su paquete postal o clave electrónica."
    },
    {
        "id": 4,
        "eje": "RFE Avanzado",
        "tema": "Depuración: Duplicidad Geométrica",
        "pregunta": "El sistema automático de biometría facial (ABIS) arroja una alerta roja por duplicidad. Las fotografías de dos registros diferentes (distinto nombre y fecha de nacimiento) coinciden al 99%. ¿Qué área central determina en definitiva la cancelación por duplicidad y qué se cancela?",
        "opciones": [
            "A) La Junta Distrital realiza una visita y cancela el registro más antiguo.",
            "B) La DERFE dictamina técnicamente (Lofoscopía/Facial) y procede a cancelar el registro más reciente y da vista a la FISEL.",
            "C) La Comisión Nacional de Vigilancia es la que vota si se cancela o no.",
            "D) Se cancelan ambos registros precautoriamente."
        ],
        "respuesta_correcta": "B) La DERFE dictamina técnicamente (Lofoscopía/Facial) y procede a cancelar el registro más reciente y da vista a la FISEL.",
        "justificacion_juridica": "LGIPE Art. 143 y lineamientos de depuración. El registro más reciente, obtenido bajo un supuesto falso, es el que se cancela por presunción de alteración del registro.",
        "punto_de_quiebre": "Los distractores asumen que la Junta Distrital toma la decisión final (A) o que ambos se borran (D). El protocolo es centralizado en la DERFE: peritaje biométrico, baja del más nuevo (por ser el ilícito), y vista al Ministerio Público.",
        "nota_de_oro": "En duplicidad (un rostro, dos nombres), siempre 'muere' el trámite más nuevo, porque el antiguo se presume como la identidad original. Y siempre se avisa a la Fiscalía."
    },

    # --- BLOQUE 2: FISCALIZACIÓN Y PRERROGATIVAS ---
    {
        "id": 5,
        "eje": "Fiscalización",
        "tema": "Rebase de Topes y Nulidad",
        "pregunta": "Terminada la fiscalización, el Consejo General dictamina que el candidato ganador a la Alcaldía rebasó el tope de gastos de campaña por un 6.5%. La diferencia de votación entre el primer y segundo lugar fue del 4%. ¿Qué consecuencia legal tiene este hecho en el Tribunal?",
        "opciones": [
            "A) Se anula la elección y el candidato infractor no podrá participar en la elección extraordinaria.",
            "B) Se impone una multa equivalente al doble del rebase, pero el candidato asume el cargo.",
            "C) Se anula la elección, pero el candidato infractor puede volver a competir si paga la multa.",
            "D) El partido pierde el registro local por violación sistemática."
        ],
        "respuesta_correcta": "A) Se anula la elección y el candidato infractor no podrá participar en la elección extraordinaria.",
        "justificacion_juridica": "CPEUM Art. 41, Base VI. Es causal de nulidad exceder el 5% del tope si la diferencia de votos es menor al 5%. El infractor está constitucionalmente impedido para participar en la extraordinaria.",
        "punto_de_quiebre": "El distractor C plantea que el candidato puede volver a jugar; la Constitución es clara en el castigo: quien provoca la nulidad por rebase queda vetado de la extraordinaria.",
        "nota_de_oro": "Rebase > 5% + Margen Victoria < 5% = Nulidad automática. El candidato 'tramposo' NO participa en la repetición del partido."
    },
    {
        "id": 6,
        "eje": "Fiscalización",
        "tema": "Financiamiento Ilícito (Entes Prohibidos)",
        "pregunta": "Un partido político recibe una aportación en efectivo de un Ministro de Culto local y la reporta en el SIF. Según la LGPP, ¿esto constituye una falta?",
        "opciones": [
            "A) No, si la aportación está por debajo del límite de aportaciones individuales de simpatizantes.",
            "B) Sí, los ministros de culto, iglesias y agrupaciones religiosas tienen estrictamente prohibido realizar aportaciones a partidos.",
            "C) No, siempre que el ministro no predique a favor del partido.",
            "D) Sí, pero se sanciona reduciendo el financiamiento público en un 10%."
        ],
        "respuesta_correcta": "B) Sí, los ministros de culto, iglesias y agrupaciones religiosas tienen estrictamente prohibido realizar aportaciones a partidos.",
        "justificacion_juridica": "Ley General de Partidos Políticos (LGPP) Art. 54. Entre los entes prohibidos para financiar partidos están las iglesias, poderes ejecutivos, empresas extranjeras, etc.",
        "punto_de_quiebre": "El distractor A mezcla los topes de militantes/simpatizantes, pero tratándose de entes prohibidos, ni 1 solo peso es legal. Es un delito y falta administrativa grave.",
        "nota_de_oro": "Entes prohibidos (Extranjeros, Iglesias, Empresas, Gobiernos) = Cero pesos. Si entra un peso, es financiamiento ilícito."
    },
    {
        "id": 7,
        "eje": "Radio y TV",
        "tema": "Omisión de Transmisión por Concesionarios",
        "pregunta": "Durante la pauta de campaña, la emisora local 'RadioHit' deja de transmitir 15 spots asignados a un partido político. Tras detectarlo en el Monitoreo, ¿cuál es la medida inmediata de reparación que emite el INE?",
        "opciones": [
            "A) Multar a la emisora con 1,000 UMAS.",
            "B) Reasignar el tiempo de los demás partidos para compensar al afectado.",
            "C) Ordenar la reprogramación (reposición) de los spots omitidos en la misma franja horaria y barra programática.",
            "D) Dar de baja la concesión."
        ],
        "respuesta_correcta": "C) Ordenar la reprogramación (reposición) de los spots omitidos en la misma franja horaria y barra programática.",
        "justificacion_juridica": "Reglamento de Radio y Televisión en Materia Electoral. La primera acción ante omisiones es la reprogramación para restituir el derecho del partido, independientemente de la multa que proceda mediante un Procedimiento Sancionador.",
        "punto_de_quiebre": "El distractor A es una sanción (que sí llega mediante un PES), pero la pregunta pide la 'medida inmediata de reparación'. El INE primero restituye el spot (lo repone) para que la campaña no pierda impacto.",
        "nota_de_oro": "Ante un spot no transmitido: Primero Reprogramación (para salvar la pauta), después Procedimiento Sancionador (para castigar a la radio)."
    },
    {
        "id": 8,
        "eje": "Radio y TV",
        "tema": "Cesión de Tiempos a Independientes",
        "pregunta": "Un partido local que no postuló candidato a la Gubernatura decide ceder sus 10 spots de radio diarios a un Candidato Independiente a ese mismo cargo. ¿Es legal esta figura de 'cesión de tiempos'?",
        "opciones": [
            "A) Sí, mediante un convenio notariado entregado al Comité de Radio y TV del INE.",
            "B) No, los tiempos asignados por el INE son intransferibles y los independientes tienen su propia bolsa de tiempos.",
            "C) Sí, siempre y cuando se notifique a la Dirección Ejecutiva de Prerrogativas.",
            "D) No, a menos que conformen una coalición formal."
        ],
        "respuesta_correcta": "B) No, los tiempos asignados por el INE son intransferibles y los independientes tienen su propia bolsa de tiempos.",
        "justificacion_juridica": "LGIPE. La cesión, venta o transferencia de tiempos del Estado entre partidos, o de partidos a independientes, está estrictamente prohibida.",
        "punto_de_quiebre": "Los distractores sugieren que un 'acuerdo' lo hace legal. En el modelo electoral mexicano, los spots no son propiedad del partido, son del Estado, no se pueden regalar ni prestar.",
        "nota_de_oro": "Los spots del INE no se venden, no se regalan, no se prestan. Cada quien usa la bolsa que le tocó."
    },

    # --- BLOQUE 3: INCLUSIÓN Y PARIDAD ---
    {
        "id": 9,
        "eje": "Inclusión y Paridad",
        "tema": "VPMRG - Medidas Cautelares",
        "pregunta": "Una candidata denuncia mediante un PES ante tu Junta Distrital que en una página de Facebook hay propaganda negra denostando su vida sexual y pidiendo que no voten por ella por ser mujer. ¿Qué facultad tiene la Junta Distrital respecto a las medidas cautelares?",
        "opciones": [
            "A) La Junta Distrital puede ordenar directamente a Facebook que baje la publicación en un plazo de 24 horas.",
            "B) La Junta integra el expediente y lo turna a la Comisión de Quejas y Denuncias del Consejo General del INE, que es la única que puede dictar medidas cautelares relacionadas con redes sociales.",
            "C) La Junta sanciona económicamente a la página infractora.",
            "D) La Junta sobresee el caso porque Facebook escapa a la jurisdicción nacional."
        ],
        "respuesta_correcta": "B) La Junta integra el expediente y lo turna a la Comisión de Quejas y Denuncias del Consejo General del INE, que es la única que puede dictar medidas cautelares relacionadas con redes sociales.",
        "justificacion_juridica": "Ley General de Acceso de las Mujeres a una Vida Libre de Violencia y Reglamento de Quejas. Las juntas distritales instruyen y remiten. La Comisión de Quejas a nivel central emite cautelares en redes.",
        "punto_de_quiebre": "El distractor A hace creer que un Vocal Distrital le ordena a Facebook (Meta). Los vocales fungen como Ministerio Público investigador (instruyen), pero las cautelares en plataformas globales las dicta el órgano colegiado central.",
        "nota_de_oro": "La Junta Distrital es la que 'arma la carpeta' (instruye), pero la que 'baja el switch' en Facebook o Radio (Medidas Cautelares) es la Comisión de Quejas del Consejo General."
    },
    {
        "id": 10,
        "eje": "Inclusión y Paridad",
        "tema": "Acciones Afirmativas: Autoadscripción Calificada",
        "pregunta": "Un candidato postulado por cuota indígena presenta una carta firmada por él mismo donde se 'autoadscribe' como perteneciente a una comunidad originaria, y su acta de nacimiento de la capital del estado. ¿Es esto suficiente para cumplir el registro de Acción Afirmativa Indígena?",
        "opciones": [
            "A) Sí, basta con el principio pro-persona de la autoadscripción simple.",
            "B) No, el INE exige la 'Autoadscripción Calificada', requiriendo constancias emitidas por autoridades tradicionales, asambleas comunitarias o comprobantes de trabajo en beneficio de la comunidad.",
            "C) Sí, pero debe hablar forzosamente una lengua indígena.",
            "D) No, requiere presentar un estudio genético."
        ],
        "respuesta_correcta": "B) No, el INE exige la 'Autoadscripción Calificada', requiriendo constancias emitidas por autoridades tradicionales, asambleas comunitarias o comprobantes de trabajo en beneficio de la comunidad.",
        "justificacion_juridica": "Criterios del TEPJF y Acuerdos INE de Acciones Afirmativas. Para evitar fraudes a la ley ('falsos indígenas'), se exige el vínculo objetivo con la comunidad.",
        "punto_de_quiebre": "El distractor A menciona la 'autoadscripción simple' que sirvió en el pasado, pero los tribunales dictaron que para candidaturas, la autoadscripción debe ser CALIFICADA para evitar que usurpadores roben los escaños de las minorías.",
        "nota_de_oro": "Para ser candidato por cuota indígena no basta decir 'soy indígena'. Tienes que demostrarlo con documentos de la comunidad (Autoadscripción Calificada)."
    },
    {
        "id": 11,
        "eje": "Inclusión y Paridad",
        "tema": "Acción Afirmativa de Discapacidad",
        "pregunta": "Para acreditar la cuota de personas con discapacidad, un candidato entrega una constancia médica de un consultorio privado de farmacia que indica que requiere usar lentes de aumento permanente. ¿Procede el registro bajo la cuota?",
        "opciones": [
            "A) Sí, el uso de lentes es una discapacidad visual aceptada.",
            "B) No, la discapacidad debe ser permanente, limitante, y la constancia debe estar expedida por una institución de salud PÚBLICA o un médico especialista certificado que acredite fehacientemente la condición.",
            "C) Sí, cualquier constancia médica es válida por presunción de veracidad.",
            "D) No, las cuotas de discapacidad solo aplican a nivel plurinominal."
        ],
        "respuesta_correcta": "B) No, la discapacidad debe ser permanente, limitante, y la constancia debe estar expedida por una institución de salud PÚBLICA o un médico especialista certificado que acredite fehacientemente la condición.",
        "justificacion_juridica": "Acuerdos del Consejo General sobre Registro de Candidaturas. Se establecen filtros estrictos (certificados públicos oficiales) para evitar la simulación en las cuotas.",
        "punto_de_quiebre": "El distractor A trivializa la discapacidad. La normativa exige demostrar una discapacidad real, permanente (motriz, visual severa, auditiva) con aval del Estado (IMSS, ISSSTE, SSA), no de consultorios privados genéricos.",
        "nota_de_oro": "Falsificar discapacidad es simulación. El INE exige el sello del Estado (hospitales públicos) para validar que la discapacidad amerita la cuota."
    },
    {
        "id": 12,
        "eje": "Inclusión y Paridad",
        "tema": "Bloques de Competitividad de Género",
        "pregunta": "En las elecciones de Diputados, un partido cumple con postular 50% mujeres y 50% hombres. Sin embargo, postuló a todas las mujeres en los distritos donde estadísticamente el partido siempre pierde. ¿El INE debe aprobar este registro?",
        "opciones": [
            "A) Sí, porque aritméticamente cumplió con el 50/50.",
            "B) No, porque viola el criterio de los Bloques de Competitividad (Alta, Media, Baja), prohibiendo asignar exclusivamente a un género los distritos 'perdedores'.",
            "C) Sí, los partidos tienen autodeterminación plena sobre dónde acomodan a los candidatos.",
            "D) No, porque debió postular 60% mujeres para resarcir la deuda histórica."
        ],
        "respuesta_correcta": "B) No, porque viola el criterio de los Bloques de Competitividad (Alta, Media, Baja), prohibiendo asignar exclusivamente a un género los distritos 'perdedores'.",
        "justificacion_juridica": "LGIPE y Criterios TEPJF. Los partidos deben dividir sus distritos en 3 bloques según su votación histórica. No pueden mandar a todas las mujeres al bloque de baja competitividad.",
        "punto_de_quiebre": "El distractor A es la forma en que los partidos hacían trampa en el pasado ('te cumplo la cuota pero te mando a perder'). Los bloques de competitividad aseguran paridad sustantiva, no solo numérica.",
        "nota_de_oro": "Paridad Sustantiva = Las mujeres tienen que competir en distritos donde el partido TIENE OPORTUNIDAD DE GANAR (Bloque de Alta Competitividad)."
    },

    # --- BLOQUE 4: GEOGRAFÍA Y DISTRITACIÓN ---
    {
        "id": 13,
        "eje": "Geografía Electoral",
        "tema": "Equilibrio Poblacional (Desviación Típica)",
        "pregunta": "Durante un escenario de distritación nacional, el algoritmo arroja que un nuevo distrito tendría una población que excede en un 18% la media estatal (cociente de distribución). ¿Es válido este polígono según la Constitución?",
        "opciones": [
            "A) Sí, si las vías de comunicación lo justifican.",
            "B) No, la desviación poblacional máxima permitida (tolerancia) respecto de la media estatal es de ±15%. Un 18% viola el principio de representatividad.",
            "C) Sí, la distritación se basa en electores, no en población.",
            "D) No, todos los distritos deben tener exactamente el mismo número de personas sin margen de error."
        ],
        "respuesta_correcta": "B) No, la desviación poblacional máxima permitida (tolerancia) respecto de la media estatal es de ±15%. Un 18% viola el principio de representatividad.",
        "justificacion_juridica": "Criterios Generales para la Distritación del INE y Constitución Art. 53. El equilibrio poblacional tiene un margen de ±15% para absorber la geografía irregular, pero no más.",
        "punto_de_quiebre": "El distractor C es un error garrafal: la distritación (dividir el país en 300 pedazos) se hace con base en POBLACIÓN TOTAL (Censo INEGI), no en padrón de electores. El 15% es el límite técnico sagrado.",
        "nota_de_oro": "Distritación Nacional = Censo INEGI (Todos, hasta bebés). Desviación máxima = ±15%. 1 voto = 1 mismo valor en todo el país."
    },
    {
        "id": 14,
        "eje": "Geografía Electoral",
        "tema": "Criterio de Población Indígena y Afromexicana",
        "pregunta": "Al generar los escenarios de distritación, existen dos polígonos viables. El 'Polígono X' agrupa municipios con un 45% de población indígena total, mientras que el 'Polígono Y' agrupa municipios logrando que el polígono tenga más del 40% de población indígena (distrito catalogado como indígena). ¿Qué mandato de distritación se debe privilegiar?",
        "opciones": [
            "A) Se debe evitar concentrar a los indígenas para que se mezclen con la población urbana.",
            "B) Se deben construir polígonos que integren municipios con el mayor porcentaje de población indígena/afromexicana para garantizar su representación política.",
            "C) Solo importa el modelo matemático poblacional (el +-15%), lo étnico es secundario.",
            "D) Se deben hacer consultas previas para ver si ellos quieren ser distrito."
        ],
        "respuesta_correcta": "B) Se deben construir polígonos que integren municipios con el mayor porcentaje de población indígena/afromexicana para garantizar su representación política.",
        "justificacion_juridica": "Criterio 3 del Modelo de Distritación. Se debe maximizar la creación de distritos indígenas (aquellos con >40% de población originaria según el INEGI).",
        "punto_de_quiebre": "El distractor C ignora que la Corte y el TEPJF ordenaron al INE que la geografía debe facilitar la llegada de cuotas indígenas a la Cámara de Diputados aglutinando a las comunidades.",
        "nota_de_oro": "El INE arma el rompecabezas de México (distritos) priorizando mantener juntas a las comunidades indígenas para que su voto tenga peso y elijan a uno de los suyos."
    },
    {
        "id": 15,
        "eje": "Geografía Electoral",
        "tema": "Reseccionamiento: Caso Atípico Poblacional",
        "pregunta": "Un nuevo fraccionamiento vertical (torres de departamentos) concentra a 4,000 electores en tan solo tres manzanas muy pequeñas, rebasando el límite seccional (3,000). Sin embargo, dividirlo es cartográficamente inviable sin cruzar predios. ¿Qué solución contempla la normativa?",
        "opciones": [
            "A) La ley es rígida, se debe cortar por la mitad de la torre 2.",
            "B) Ante imposibilidad técnica para garantizar identidad cartográfica, la DERFE puede excepcionalmente mantener la sección, instalando tantas casillas contiguas como sean necesarias.",
            "C) Los habitantes excedentes deben empadronarse en la sección vecina obligatoriamente.",
            "D) Crear una 'Macro-sección' especial con reglas diferentes de escrutinio."
        ],
        "respuesta_correcta": "B) Ante imposibilidad técnica para garantizar identidad cartográfica, la DERFE puede excepcionalmente mantener la sección, instalando tantas casillas contiguas como sean necesarias.",
        "justificacion_juridica": "Reglamento de Elecciones (Actualización Cartográfica). Existen excepciones al tope de los 3,000 electores cuando la traza urbana no permite cortes naturales.",
        "punto_de_quiebre": "El distractor A es un absurdo técnico (no puedes poner la casilla 1 en el piso 4 y la contigua en el piso 5). La normativa permite flexibilidad cuando dividir rompe la lógica urbana.",
        "nota_de_oro": "Límite es 3,000 electores, PERO si es un monstruo inmobiliario imposible de cortar por calles, se deja como está y le avientas 5 o 6 casillas contiguas el día de la elección."
    },

    # --- BLOQUE NUEVO: CPEUM (50 casos) ---
    {
            "id": 16,
            "eje": "CPEUM",
            "tema": "Pérdida de Registro de Partidos Políticos",
            "pregunta": "Tras los cómputos distritales de una elección federal intermedia, un partido nacional obtiene el 2.9% en la elección de diputados de mayoría relativa, pero alcanza un 3.5% en elecciones concurrentes locales en 18 estados. El partido solicita conservar su registro nacional argumentando presencia territorial mayoritaria.",
            "opciones": [
                    "A) Conserva el registro al promediar más del 3% si se suman las votaciones locales y la federal.",
                    "B) Pierde el registro nacional, ya que el umbral del 3% debe obtenerse exclusivamente en alguna de las elecciones federales ordinarias para diputados, senadores o Presidente.",
                    "C) Mantiene el registro de forma condicionada y sus prerrogativas se reducen al 50%.",
                    "D) Conserva el registro si logra formar un grupo parlamentario con al menos 5 diputados de representación proporcional."
            ],
            "respuesta_correcta": "B) Pierde el registro nacional, ya que el umbral del 3% debe obtenerse exclusivamente en alguna de las elecciones federales ordinarias para diputados, senadores o Presidente.",
            "justificacion_juridica": "Art. 41, Base I: \"El partido político nacional que no obtenga, al menos, el tres por ciento del total de la votación válida emitida en cualquiera de las elecciones que se celebren para la renovación del Poder Ejecutivo o de las Cámaras del Congreso de la Unión, le será cancelado el registro...\"",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Para conservar el registro nacional, el 3% de la votación válida emitida debe lograrse estrictamente en elecciones federales, no locales."
    },
    {
            "id": 17,
            "eje": "CPEUM",
            "tema": "Formación de Partidos - Intervención Gremial",
            "pregunta": "Durante una asamblea distrital constitutiva, el Vocal Ejecutivo observa que los 400 ciudadanos asistentes portan uniformes de un sindicato de maestros y fueron trasladados en autobuses pagados por la sección sindical. Los organizadores afirman que asisten en pleno ejercicio de sus derechos político-electorales individuales.",
            "opciones": [
                    "A) La asamblea es válida porque la Constitución protege la libre asociación política de cualquier ciudadano independientemente de su profesión.",
                    "B) Se debe suspender la asamblea de inmediato y dar vista a la Fiscalía Especializada en Delitos Electorales.",
                    "C) La asamblea es inválida. La Constitución prohíbe la intervención de organizaciones gremiales o con objeto social diferente en la creación de partidos.",
                    "D) La asamblea es válida pero los gastos de traslado se contabilizarán a tope de campaña del nuevo partido."
            ],
            "respuesta_correcta": "C) La asamblea es inválida. La Constitución prohíbe la intervención de organizaciones gremiales o con objeto social diferente en la creación de partidos.",
            "justificacion_juridica": "Art. 41, Base I: \"Quedan prohibidas la intervención de organizaciones gremiales o con objeto social diferente en la creación de partidos y cualquier forma de afiliación corporativa\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La afiliación corporativa y la intervención gremial están prohibidas constitucionalmente en la constitución de partidos políticos."
    },
    {
            "id": 18,
            "eje": "CPEUM",
            "tema": "Financiamiento - Prevalencia de Recursos Públicos",
            "pregunta": "Un partido político aprueba en sus estatutos que, para solventar sus campañas, el 60% de sus recursos provendrá de donaciones de sus militantes y simpatizantes (financiamiento privado), y el 40% del financiamiento público otorgado por el INE, argumentando ahorro al erario.",
            "opciones": [
                    "A) Es legal, ya que fomenta el ahorro de recursos del Estado y la autofinanciación participativa.",
                    "B) Es inconstitucional, la ley suprema determina que el financiamiento público debe prevalecer sobre los de origen privado.",
                    "C) Es válido siempre y cuando ninguna donación individual rebase el 0.5% del tope de campaña.",
                    "D) Es inconstitucional porque el financiamiento privado solo puede usarse para actividades ordinarias, no para campañas."
            ],
            "respuesta_correcta": "B) Es inconstitucional, la ley suprema determina que el financiamiento público debe prevalecer sobre los de origen privado.",
            "justificacion_juridica": "Art. 41, Base II: \"La ley garantizará que los partidos políticos nacionales cuenten de manera equitativa con elementos para llevar a cabo sus actividades y señalará las reglas a que se sujetará el financiamiento... debiendo garantizar que los recursos públicos prevalezcan sobre los de origen privado\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Por mandato constitucional, el financiamiento público de los partidos políticos siempre debe ser mayor (prevalecer) frente al financiamiento privado global."
    },
    {
            "id": 19,
            "eje": "CPEUM",
            "tema": "Fórmula de Financiamiento Ordinario",
            "pregunta": "En sesión del Consejo Distrital, un representante se queja de que el cálculo del presupuesto de su partido se hizo usando la Unidad de Medida y Actualización (UMA) en lugar del Salario Mínimo. Argumenta que esto reduce injustamente su financiamiento.",
            "opciones": [
                    "A) Tiene razón, el financiamiento debe calcularse con el Salario Mínimo vigente en la Ciudad de México.",
                    "B) Es incorrecto, la Constitución establece que se multiplica el número de ciudadanos inscritos en el padrón electoral por el 65% del valor diario de la UMA.",
                    "C) Es incorrecto, la fórmula utiliza el padrón electoral multiplicado por el 50% de la UMA.",
                    "D) El representante tiene razón parcial; se usa la UMA solo para años no electorales, y el Salario Mínimo para años electorales."
            ],
            "respuesta_correcta": "B) Es incorrecto, la Constitución establece que se multiplica el número de ciudadanos inscritos en el padrón electoral por el 65% del valor diario de la UMA.",
            "justificacion_juridica": "Art. 41, Base II, inciso a): \"El financiamiento público para el sostenimiento de sus actividades ordinarias permanentes se fijará anualmente, multiplicando el número total de ciudadanos inscritos en el padrón electoral por el sesenta y cinco por ciento del valor diario de la Unidad de Medida y Actualización\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "El cálculo del financiamiento ordinario es: Padrón Electoral x 65% de la UMA."
    },
    {
            "id": 20,
            "eje": "CPEUM",
            "tema": "Propaganda - Adquisición de Radio y Televisión",
            "pregunta": "Un candidato independiente a Diputado Federal decide comprar con sus propios recursos espacios publicitarios de 30 segundos en una televisora de señal abierta restringida (cable) a nivel local, argumentando que el INE no le asignó tiempos suficientes del Estado.",
            "opciones": [
                    "A) Es legal, los candidatos independientes tienen derecho a adquirir tiempos al no recibir el mismo financiamiento que los partidos.",
                    "B) Es ilegal pero solo genera una multa; la televisora debe transmitir el anuncio al tratarse de un contrato mercantil privado.",
                    "C) Es inconstitucional. Ninguna persona puede contratar propaganda en radio y televisión dirigida a influir en las preferencias electorales.",
                    "D) Es legal si el contrato de transmisión se registró previamente en el Sistema Integral de Fiscalización del INE."
            ],
            "respuesta_correcta": "C) Es inconstitucional. Ninguna persona puede contratar propaganda en radio y televisión dirigida a influir en las preferencias electorales.",
            "justificacion_juridica": "Art. 41, Base III, Apartado A: \"Ninguna otra persona física o moral, sea a título propio o por cuenta de terceros, podrá contratar propaganda en radio y televisión dirigida a influir en las preferencias electorales...\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Existe una prohibición absoluta en la Constitución para la adquisición en radio y TV de propaganda político-electoral por cualquier actor, incluidos candidatos independientes."
    },
    {
            "id": 21,
            "eje": "CPEUM",
            "tema": "Propaganda Gubernamental - Suspensión",
            "pregunta": "Durante la campaña electoral federal, el Ayuntamiento municipal difunde un spot de radio anunciando los logros de pavimentación del mes. El Alcalde defiende la emisión argumentando que el municipio no tiene elección concurrente este año.",
            "opciones": [
                    "A) Es legal, la prohibición solo aplica para las autoridades federales durante elecciones federales.",
                    "B) Es inconstitucional. Durante el tiempo de campañas federales y locales se suspende la difusión de propaganda gubernamental de cualquier orden de gobierno.",
                    "C) Es legal si el spot no menciona el nombre del Alcalde ni el logotipo de su partido político.",
                    "D) Se permite únicamente si el Ayuntamiento avisó a la Junta Distrital Ejecutiva con 15 días de anticipación."
            ],
            "respuesta_correcta": "B) Es inconstitucional. Durante el tiempo de campañas federales y locales se suspende la difusión de propaganda gubernamental de cualquier orden de gobierno.",
            "justificacion_juridica": "Art. 41, Base III, Apartado C: \"Durante el tiempo que comprendan las campañas electorales federales y locales y hasta la conclusión de la respectiva jornada comicial, deberá suspenderse la difusión en los medios de comunicación social de toda propaganda gubernamental, tanto de los poderes federales, como de las entidades federativas, así como de los Municipios...\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La veda de propaganda gubernamental aplica a los tres órdenes de gobierno (federal, estatal, municipal) sin importar si tienen elección concurrente o no."
    },
    {
            "id": 22,
            "eje": "CPEUM",
            "tema": "Excepciones a la Suspensión de Propaganda Gubernamental",
            "pregunta": "En plena veda electoral por campaña, el Instituto Nacional de Salud Pública emite anuncios en radio sobre las medidas preventivas urgentes ante un brote de dengue en el distrito.",
            "opciones": [
                    "A) Los anuncios deben ser suspendidos inmediatamente y sancionados por violar el principio de equidad.",
                    "B) Son legales porque las campañas de información de las autoridades educativas y de salud son excepciones constitucionales a la suspensión.",
                    "C) Son legales solo si cuentan con la autorización previa del Tribunal Electoral del Poder Judicial de la Federación.",
                    "D) Deben ser sustituidos por pautas del INE promoviendo el voto informado."
            ],
            "respuesta_correcta": "B) Son legales porque las campañas de información de las autoridades educativas y de salud son excepciones constitucionales a la suspensión.",
            "justificacion_juridica": "Art. 41, Base III, Apartado C: \"Las únicas excepciones a lo anterior serán las campañas de información de las autoridades electorales, las relativas a servicios educativos y de salud, o las necesarias para la protección civil en casos de emergencia\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "Educación, salud, protección civil y autoridades electorales son las únicas materias exentas de la suspensión de propaganda gubernamental."
    },
    {
            "id": 23,
            "eje": "CPEUM",
            "tema": "Tiempos del Estado - Administración Exclusiva",
            "pregunta": "Un Instituto Electoral Local (OPLE) negocia directamente con las estaciones de radio locales la transmisión de pautas para los candidatos a la gubernatura, argumentando que al ser una elección puramente local, tienen soberanía operativa.",
            "opciones": [
                    "A) Es correcto, en elecciones locales los OPLEs administran sus propios tiempos de Estado en radio y TV.",
                    "B) Es inconstitucional, el INE es la única autoridad administradora del tiempo que corresponda al Estado en radio y televisión destinado a sus propios fines y a los de otras autoridades electorales.",
                    "C) Es válido siempre y cuando el OPLE firme un convenio de colaboración con la Secretaría de Gobernación (SEGOB).",
                    "D) Es legal si el OPLE paga una tarifa de recuperación a las concesionarias."
            ],
            "respuesta_correcta": "B) Es inconstitucional, el INE es la única autoridad administradora del tiempo que corresponda al Estado en radio y televisión destinado a sus propios fines y a los de otras autoridades electorales.",
            "justificacion_juridica": "Art. 41, Base III, Apartado A: \"El Instituto Nacional Electoral será la única autoridad administradora del tiempo que corresponda al Estado en radio y televisión destinado a sus propios fines y a los de otras autoridades electorales...\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La administración de los tiempos del Estado en radio y TV es monopolio exclusivo del INE, incluso para elecciones de ámbito local."
    },
    {
            "id": 24,
            "eje": "CPEUM",
            "tema": "Duración de Campañas y Precampañas",
            "pregunta": "Para la renovación exclusiva de la Cámara de Diputados, el Consejo General aprueba campañas de 90 días y precampañas de 60 días para fomentar la participación ciudadana.",
            "opciones": [
                    "A) Es legal, el Consejo General del INE tiene la facultad de fijar los tiempos según el contexto social.",
                    "B) Es inconstitucional. Cuando se elige solo a diputados, las campañas no pueden exceder de 60 días, y las precampañas no podrán durar más de las dos terceras partes de las campañas (40 días máximo).",
                    "C) Es legal siempre que las precampañas no rebasen el 50% de la duración de las campañas.",
                    "D) Es inconstitucional porque todas las campañas federales deben durar 90 días por mandato supremo."
            ],
            "respuesta_correcta": "B) Es inconstitucional. Cuando se elige solo a diputados, las campañas no pueden exceder de 60 días, y las precampañas no podrán durar más de las dos terceras partes de las campañas (40 días máximo).",
            "justificacion_juridica": "Art. 41, Base IV: \"La duración de las campañas en el año de elecciones para Presidente de la República, senadores y diputados federales será de noventa días; en el año en que sólo se elijan diputados federales, las campañas durarán sesenta días... Las precampañas no podrán durar más de las dos terceras partes de las respectivas campañas electorales\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La duración de campañas está tasada constitucionalmente: 90 días (Presidencial) y 60 días (Intermedia); las precampañas nunca superan 2/3 de dicho periodo."
    },
    {
            "id": 25,
            "eje": "CPEUM",
            "tema": "Integración de las Mesas Directivas de Casilla",
            "pregunta": "En una sección electoral rural, ante la falta de ciudadanos insaculados, el Consejo Distrital aprueba que los servidores públicos del municipio que manejan programas sociales integren las mesas directivas de casilla, ya que \"saben leer y escribir y conocen a la gente\".",
            "opciones": [
                    "A) Es legal por tratarse de una medida excepcional en zonas de alta marginación.",
                    "B) Es válido si dichos servidores públicos solicitan licencia sin goce de sueldo el día de la jornada electoral.",
                    "C) Es inconstitucional. Las mesas directivas de casilla deben integrarse por ciudadanos facultados insaculados, y la ley no permite excepciones basadas en empleo gubernamental para sustituirlos de oficio.",
                    "D) Es inconstitucional, la Constitución prevé que las mesas se integran por ciudadanos insaculados, protegiendo la imparcialidad del órgano receptor."
            ],
            "respuesta_correcta": "D) Es inconstitucional, la Constitución prevé que las mesas se integran por ciudadanos insaculados, protegiendo la imparcialidad del órgano receptor.",
            "justificacion_juridica": "Art. 41, Base V, Apartado A: \"Las mesas directivas de casilla estarán integradas por ciudadanos facultados para ejercer su derecho al sufragio y asegurar la libertad y el secreto del voto...\". (Adicionalmente, las leyes reglamentarias prohíben expresamente a servidores de programas sociales, derivado del principio de imparcialidad constitucional).",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "La ciudadanización de las casillas mediante la insaculación es una garantía constitucional de imparcialidad que no puede ser sustituida discrecionalmente por servidores públicos."
    },
    {
            "id": 26,
            "eje": "CPEUM",
            "tema": "Nombramiento de Consejeros Electorales (INE)",
            "pregunta": "Termina el periodo de 4 Consejeros Electorales del INE. El Senado de la República emite la convocatoria y designa a los nuevos integrantes por mayoría simple.",
            "opciones": [
                    "A) El procedimiento es correcto ya que el Senado tiene la facultad exclusiva de ratificar nombramientos de órganos autónomos.",
                    "B) Es inconstitucional. Los Consejeros deben ser elegidos por el voto de las dos terceras partes de los miembros presentes de la Cámara de Diputados, no por el Senado.",
                    "C) Es inconstitucional porque los Consejeros son electos mediante insaculación directa por la Suprema Corte de Justicia de la Nación.",
                    "D) Es legal si el Presidente de la República envía previamente la terna al Senado."
            ],
            "respuesta_correcta": "B) Es inconstitucional. Los Consejeros deben ser elegidos por el voto de las dos terceras partes de los miembros presentes de la Cámara de Diputados, no por el Senado.",
            "justificacion_juridica": "Art. 41, Base V, Apartado A: \"El consejero Presidente y los consejeros electorales serán electos por el voto de las dos terceras partes de los miembros presentes de la Cámara de Diputados...\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La elección de Consejeros Electorales del INE es facultad exclusiva de la Cámara de Diputados por mayoría calificada de 2/3."
    },
    {
            "id": 27,
            "eje": "CPEUM",
            "tema": "Contralor General del INE",
            "pregunta": "El Consejero Presidente del INE designa directamente al titular del Órgano Interno de Control (Contraloría General) del Instituto, para agilizar la revisión del presupuesto anual.",
            "opciones": [
                    "A) Es legal, el Consejero Presidente tiene autonomía de gestión para nombrar a su gabinete ampliado.",
                    "B) Es inconstitucional. El titular del órgano interno de control del INE es designado por la Cámara de Diputados con el voto de las dos terceras partes de sus miembros presentes.",
                    "C) Es válido si la designación es ratificada por el Consejo General del INE por unanimidad.",
                    "D) Es inconstitucional porque debe ser propuesto por la Auditoría Superior de la Federación."
            ],
            "respuesta_correcta": "B) Es inconstitucional. El titular del órgano interno de control del INE es designado por la Cámara de Diputados con el voto de las dos terceras partes de sus miembros presentes.",
            "justificacion_juridica": "Art. 41, Base V, Apartado A: \"El titular del órgano interno de control del Instituto será designado por la Cámara de Diputados con el voto de las dos terceras partes de sus miembros presentes...\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "El Contralor del INE no es un empleado del Consejo General; es designado externamente por la Cámara de Diputados para garantizar independencia auditora."
    },
    {
            "id": 28,
            "eje": "CPEUM",
            "tema": "Asunción de Elecciones Locales (INE)",
            "pregunta": "A tres días de la jornada electoral para Gobernador, el OPLE reporta que no tiene capacidad económica para distribuir los paquetes. El Vocal Ejecutivo Local decide asumir unilateralmente y de facto la organización total de la elección local.",
            "opciones": [
                    "A) La acción es constitucional para salvaguardar el derecho al voto en el estado.",
                    "B) Es inconstitucional. La asunción de una elección local requiere el voto de una mayoría de cuando menos ocho votos del Consejo General del INE, no es una decisión unilateral de un órgano desconcentrado.",
                    "C) Es válido solo si el Gobernador del Estado firma el decreto de solicitud de ayuda extraordinaria.",
                    "D) Es inconstitucional, el INE tiene prohibido organizar elecciones locales bajo cualquier circunstancia."
            ],
            "respuesta_correcta": "B) Es inconstitucional. La asunción de una elección local requiere el voto de una mayoría de cuando menos ocho votos del Consejo General del INE, no es una decisión unilateral de un órgano desconcentrado.",
            "justificacion_juridica": "Art. 41, Base V, Apartado C: \"En los supuestos previstos en los incisos a) y c) anteriores [asunción de elecciones locales], la decisión deberá ser tomada por una mayoría de cuando menos ocho votos del Consejo General\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La figura de \"Asunción\" de una elección local por parte del INE es un proceso formal que exige una mayoría calificada (8 votos) del Consejo General."
    },
    {
            "id": 29,
            "eje": "CPEUM",
            "tema": "Nulidad de Elecciones - Exceso de Gasto",
            "pregunta": "En un Distrito, el candidato ganador supera el tope de gastos de campaña por un 3%. El partido en segundo lugar solicita a la Sala Regional la nulidad de la elección por esta causa constitucional.",
            "opciones": [
                    "A) Procede la nulidad porque cualquier rebase del tope, sin importar el porcentaje, vicia de origen la elección.",
                    "B) No procede la nulidad constitucional automática por esta causal, ya que la Constitución exige que el rebase del tope de gastos de campaña sea del 5% o más.",
                    "C) Procede la nulidad, pero el INE debe primero suspender el registro del partido ganador.",
                    "D) La nulidad procede únicamente si el rebase se debió al uso de financiamiento privado ilícito."
            ],
            "respuesta_correcta": "B) No procede la nulidad constitucional automática por esta causal, ya que la Constitución exige que el rebase del tope de gastos de campaña sea del 5% o más.",
            "justificacion_juridica": "Art. 41, Base VI: \"La ley establecerá el sistema de nulidades de las elecciones federales o locales por violaciones graves, dolosas y determinantes... a) Se exceda el gasto de campaña en un cinco por ciento del monto total autorizado...\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Para que el rebase de tope de gastos de campaña sea causal constitucional de nulidad, debe ser igual o superior al 5% del monto autorizado."
    },
    {
            "id": 30,
            "eje": "CPEUM",
            "tema": "Nulidad de Elecciones - Compra de Cobertura Informativa",
            "pregunta": "Un medio de impugnación demuestra con facturas que el candidato a Senador ganador compró cobertura informativa y tiempos en radio y televisión, y la diferencia de votos con el segundo lugar es del 2%.",
            "opciones": [
                    "A) El Tribunal debe anular la elección ya que la violación es determinante al ser la diferencia menor al 5%.",
                    "B) El Tribunal multará al candidato con el doble del monto invertido, pero los votos emitidos son intocables.",
                    "C) La elección no se anula porque la adquisición fue en medios privados y no públicos.",
                    "D) Se sanciona al medio de comunicación con la revocación de la concesión, pero el candidato toma protesta."
            ],
            "respuesta_correcta": "A) El Tribunal debe anular la elección ya que la violación es determinante al ser la diferencia menor al 5%.",
            "justificacion_juridica": "Art. 41, Base VI: \"Se compre o adquiera cobertura informativa o tiempos en radio y televisión, fuera de los supuestos previstos en la ley... Dichas violaciones deberán acreditarse de manera objetiva y material. Se presumirá que las violaciones son determinantes cuando la diferencia entre la votación obtenida entre el primero y el segundo lugar sea menor al cinco por ciento\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La compra de tiempos en radio/TV es causal de nulidad, presumiéndose determinante si la diferencia de votos entre punteros es menor al 5%."
    },
    {
            "id": 31,
            "eje": "CPEUM",
            "tema": "Elecciones Extraordinarias por Nulidad",
            "pregunta": "El TEPJF declara la nulidad de una elección para Diputado Federal por uso de recursos de procedencia ilícita. El candidato infractor anuncia que volverá a competir en la elección extraordinaria.",
            "opciones": [
                    "A) Es legal porque sus derechos político-electorales están intactos hasta que un juez dicte sentencia penal.",
                    "B) Es inconstitucional. En caso de nulidad de la elección, se convocará a una elección extraordinaria, en la que no podrá participar la persona sancionada.",
                    "C) Puede participar, pero su partido no recibirá financiamiento público para esa campaña extraordinaria.",
                    "D) Solo puede participar si cambia de partido político para la elección extraordinaria."
            ],
            "respuesta_correcta": "B) Es inconstitucional. En caso de nulidad de la elección, se convocará a una elección extraordinaria, en la que no podrá participar la persona sancionada.",
            "justificacion_juridica": "Art. 41, Base VI: \"...En caso de nulidad de la elección, se convocará a una elección extraordinaria, en la que no podrá participar la persona sancionada\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "La persona sancionada en un proceso electoral anulado tiene prohibición constitucional expresa para competir en la elección extraordinaria derivada."
    },
    {
            "id": 32,
            "eje": "CPEUM",
            "tema": "Cámara de Diputados - Integración",
            "pregunta": "Un ciudadano se queja en un foro de la Junta Distrital de que hay demasiados diputados de mayoría relativa en México, afirmando que deberían ser solo 200.",
            "opciones": [
                    "A) Tiene razón, la Constitución marca 200 de mayoría relativa y 300 plurinominales.",
                    "B) Es incorrecto, la Cámara se integra por 300 diputados electos según el principio de votación mayoritaria relativa y 200 diputados por el principio de representación proporcional.",
                    "C) Es incorrecto, la Constitución marca 400 diputados de mayoría y 100 de representación proporcional.",
                    "D) Tiene razón, actualmente hay una propuesta vigente que ya redujo la cámara a 200 legisladores totales."
            ],
            "respuesta_correcta": "B) Es incorrecto, la Cámara se integra por 300 diputados electos según el principio de votación mayoritaria relativa y 200 diputados por el principio de representación proporcional.",
            "justificacion_juridica": "Art. 52: \"La Cámara de Diputados estará integrada por 300 diputados electos según el principio de votación mayoritaria relativa... y 200 diputados que serán electos según el principio de representación proporcional...\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "La fórmula de integración de la Cámara de Diputados federal es 300 Mayoría Relativa y 200 Representación Proporcional."
    },
    {
            "id": 33,
            "eje": "CPEUM",
            "tema": "Requisitos para ser Diputado Federal",
            "pregunta": "El Secretario de Seguridad Pública Estatal renuncia a su cargo 60 días antes de la elección para ser candidato a Diputado Federal de Mayoría Relativa en su entidad.",
            "opciones": [
                    "A) Su registro procede, la ley solo exige renunciar 30 días antes para no usar la policía en la elección.",
                    "B) Su registro es improcedente. La Constitución exige a los titulares de seguridad pública separarse del cargo definitivamente noventa días antes del día de la elección.",
                    "C) Procede únicamente si contiende por el principio de Representación Proporcional.",
                    "D) Es improcedente porque los mandos policiales tienen prohibición vitalicia para aspirar a cargos legislativos."
            ],
            "respuesta_correcta": "B) Su registro es improcedente. La Constitución exige a los titulares de seguridad pública separarse del cargo definitivamente noventa días antes del día de la elección.",
            "justificacion_juridica": "Art. 55, fracción V: \"No ser titular de alguno de los organismos a los que esta Constitución otorga autonomía, ni ser Secretario... al menos que se separe definitivamente de sus funciones noventa días antes del día de la elección... Lo mismo se observará respecto de los titulares de los órganos... encargados de la seguridad pública...\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "Altos mandos civiles y de seguridad pública deben separarse del cargo de forma definitiva 90 días antes de la jornada electoral para aspirar a una diputación."
    },
    {
            "id": 34,
            "eje": "CPEUM",
            "tema": "Reelección Legislativa (Diputados)",
            "pregunta": "Un Diputado Federal que lleva un periodo en el cargo decide reelegirse. Sin embargo, su partido político original se niega a postularlo, por lo que decide renunciar al partido un mes antes del proceso interno y postularse por la coalición contraria.",
            "opciones": [
                    "A) Es legal, el derecho a la reelección es inherente al ciudadano, no al partido político.",
                    "B) Es inconstitucional. La postulación sólo podrá ser realizada por el mismo partido o coalición que lo postuló originalmente, salvo que haya renunciado o perdido su militancia antes de la mitad de su mandato.",
                    "C) Es legal siempre y cuando la coalición contraria registre el acuerdo ante el Consejo General del INE.",
                    "D) Es inconstitucional porque la reelección de diputados federales no está permitida en México."
            ],
            "respuesta_correcta": "B) Es inconstitucional. La postulación sólo podrá ser realizada por el mismo partido o coalición que lo postuló originalmente, salvo que haya renunciado o perdido su militancia antes de la mitad de su mandato.",
            "justificacion_juridica": "Art. 59: \"Los Senadores podrán ser electos hasta por dos periodos consecutivos y los Diputados al Congreso de la Unión hasta por cuatro periodos... La postulación sólo podrá ser realizada por el mismo partido... salvo que hayan renunciado o perdido su militancia antes de la mitad de su mandato\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Para la reelección legislativa sin el mismo partido, el legislador debió renunciar o perder su militancia antes de cumplir la mitad de su periodo original."
    },
    {
            "id": 35,
            "eje": "CPEUM",
            "tema": "Representación Proporcional - Sobrerrepresentación",
            "pregunta": "Al hacer la asignación de diputados plurinominales, el Consejo General del INE determina que el partido \"Fuerza Nacional\" obtuvo el 40% de la votación nacional emitida. Con sus triunfos de mayoría, alcanzaría un total del 50% de las curules (250 diputados).",
            "opciones": [
                    "A) La asignación es ilegal; ningún partido puede tener un porcentaje de curules que exceda en 8 puntos a su porcentaje de votación nacional, por lo que su límite es 48% de la cámara (240 diputados).",
                    "B) La asignación es legal, la sobrerrepresentación es del 10% y el límite constitucional es del 12%.",
                    "C) Es ilegal, el partido pierde derecho a la representación proporcional al ganar más de 100 distritos de mayoría.",
                    "D) Es legal, pero los diputados que excedan el límite no tendrán derecho a votar en reformas constitucionales."
            ],
            "respuesta_correcta": "A) La asignación es ilegal; ningún partido puede tener un porcentaje de curules que exceda en 8 puntos a su porcentaje de votación nacional, por lo que su límite es 48% de la cámara (240 diputados).",
            "justificacion_juridica": "Art. 54, fracción V: \"En ningún caso, un partido político podrá contar con un número de diputados por ambos principios que representen un porcentaje del total de la Cámara que exceda en ocho puntos a su porcentaje de votación nacional emitida\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La barrera constitucional máxima de sobrerrepresentación en la Cámara de Diputados federal es del 8% sobre la votación nacional obtenida por el partido."
    },
    {
            "id": 36,
            "eje": "CPEUM",
            "tema": "Senado - Integración por Primera Minoría",
            "pregunta": "En la elección de Senadores por el estado de Jalisco, el Partido Rojo gana con el 45% de los votos. El Partido Azul queda en segundo lugar con el 30%. El Consejo Local del INE entrega tres constancias de mayoría al Partido Rojo y ninguna al Azul.",
            "opciones": [
                    "A) Es correcto, el que gana se lleva todas las curules del estado.",
                    "B) Es inconstitucional. Dos senadores se eligen por mayoría relativa (fórmula ganadora) y uno se asigna a la primera minoría (fórmula del partido en segundo lugar).",
                    "C) Es incorrecto, el Senado se elige enteramente por representación proporcional en una circunscripción nacional única.",
                    "D) Es correcto, la minoría solo obtiene curules si supera el 35% de la votación estatal."
            ],
            "respuesta_correcta": "B) Es inconstitucional. Dos senadores se eligen por mayoría relativa (fórmula ganadora) y uno se asigna a la primera minoría (fórmula del partido en segundo lugar).",
            "justificacion_juridica": "Art. 56: \"La Cámara de Senadores se integrará por 128 senadoras y senadores, de los cuales, en cada Estado... dos serán elegidos según el principio de votación mayoritaria relativa y uno será asignado a la primera minoría\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "En cada estado se eligen 3 Senadores de mayoría: dos por la fórmula ganadora y uno asignado a la primera minoría (el segundo lugar en votos)."
    },
    {
            "id": 37,
            "eje": "CPEUM",
            "tema": "Calificación de Elecciones Legislativas",
            "pregunta": "La Cámara de Diputados se constituye en Colegio Electoral para declarar la validez de la elección de sus propios miembros y entregar las constancias de asignación proporcional.",
            "opciones": [
                    "A) Es el procedimiento histórico y vigente en la Constitución.",
                    "B) Es inconstitucional. El INE declara la validez de las elecciones de diputados y senadores, y el TEPJF resuelve en definitiva; la autocalificación legislativa ya no existe.",
                    "C) Es legal únicamente para los 200 diputados plurinominales.",
                    "D) Es legal, pero la calificación debe ser avalada por el Ejecutivo Federal."
            ],
            "respuesta_correcta": "B) Es inconstitucional. El INE declara la validez de las elecciones de diputados y senadores, y el TEPJF resuelve en definitiva; la autocalificación legislativa ya no existe.",
            "justificacion_juridica": "Art. 60: \"El organismo público previsto en el artículo 41 [INE], de acuerdo con lo que disponga la ley, declarará la validez de las elecciones de diputados y senadores en cada uno de los distritos electorales uninominales y en cada una de las entidades federativas... Las resoluciones de las salas del TEPJF son definitivas e inatacables\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "La autocalificación electoral (Cámaras como colegio electoral) fue eliminada; el INE declara la validez preliminar y el TEPJF resuelve en definitiva."
    },
    {
            "id": 38,
            "eje": "CPEUM",
            "tema": "Declaración de Validez de Elección Presidencial",
            "pregunta": "Finalizados los cómputos, el Presidente del Consejo General del INE emite el Bando Solemne declarando al ganador de la Presidencia de la República y la validez de la elección.",
            "opciones": [
                    "A) Es legal, el INE es la máxima autoridad administrativa del país.",
                    "B) Es inconstitucional. La Sala Superior del TEPJF es la única facultada para realizar el cómputo final, calificar la elección y emitir la declaración de validez de la elección presidencial.",
                    "C) Es legal si el Secretario de Gobernación avala la firma del Bando Solemne.",
                    "D) Es inconstitucional, esa facultad le corresponde exclusivamente a la Cámara de Senadores."
            ],
            "respuesta_correcta": "B) Es inconstitucional. La Sala Superior del TEPJF es la única facultada para realizar el cómputo final, calificar la elección y emitir la declaración de validez de la elección presidencial.",
            "justificacion_juridica": "Art. 99, fracción II: \"A la Sala Superior [del TEPJF] le corresponde realizar el cómputo final de la elección de Presidente... y la declaración de validez de la elección y la de Presidente Electo...\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "El INE no declara la validez de la elección presidencial; es facultad privativa y exclusiva de la Sala Superior del TEPJF."
    },
    {
            "id": 39,
            "eje": "CPEUM",
            "tema": "Nombramiento de Magistrados Electorales Locales",
            "pregunta": "El Gobernador de un Estado envía al Congreso Local una terna para nombrar al nuevo Magistrado del Tribunal Electoral del Estado, siendo aprobado por mayoría de los diputados locales.",
            "opciones": [
                    "A) Es legal porque respeta la soberanía de las entidades federativas.",
                    "B) Es inconstitucional. Las autoridades jurisdiccionales locales se compondrán de magistrados electos por las dos terceras partes de los miembros presentes de la Cámara de Senadores del Congreso de la Unión.",
                    "C) Es válido si el Consejo General del INE aprueba previamente a los perfiles.",
                    "D) Es inconstitucional, los magistrados locales deben ser nombrados por la Suprema Corte de Justicia."
            ],
            "respuesta_correcta": "B) Es inconstitucional. Las autoridades jurisdiccionales locales se compondrán de magistrados electos por las dos terceras partes de los miembros presentes de la Cámara de Senadores del Congreso de la Unión.",
            "justificacion_juridica": "Art. 116, fracción IV, inciso c): \"Las autoridades jurisdiccionales locales se compondrán de un número impar de magistrados, quienes serán electos por las dos terceras partes de los miembros presentes de la Cámara de Senadores...\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "Los Magistrados de los Tribunales Electorales Estatales no son electos localmente; son designados federalmente por el Senado de la República."
    },
    {
            "id": 40,
            "eje": "CPEUM",
            "tema": "Derecho de Voto y Vías Electorales",
            "pregunta": "El Congreso aprueba una ley que prohíbe votar a quienes tengan multas de tránsito sin pagar, argumentando fomento a la cultura de la legalidad cívica.",
            "opciones": [
                    "A) La ley es constitucional porque las entidades federativas tienen autonomía sobre sus padrones.",
                    "B) Es inconstitucional, el voto es un derecho ciudadano protegido por la Constitución (Art. 35) y su suspensión (Art. 38) procede solo por causas penales o resoluciones judiciales, no por deudas civiles/administrativas.",
                    "C) Es legal si el cobro se destina a imprimir las boletas electorales.",
                    "D) Solo aplica en elecciones municipales."
            ],
            "respuesta_correcta": "B) Es inconstitucional, el voto es un derecho ciudadano protegido por la Constitución (Art. 35) y su suspensión (Art. 38) procede solo por causas penales o resoluciones judiciales, no por deudas civiles/administrativas.",
            "justificacion_juridica": "Art. 35 y Art. 38. El derecho a votar es prerrogativa fundamental (Art. 35 I). Las causales de suspensión de derechos (Art. 38) son taxativas: auto de formal prisión, sentencia ejecutoria penal, prófugo, etc.",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "El derecho al sufragio activo no puede condicionarse ni suspenderse por infracciones administrativas o multas civiles."
    },
    {
            "id": 41,
            "eje": "CPEUM",
            "tema": "Propaganda Gubernamental - Personalización",
            "pregunta": "Un Gobernador difunde un espectacular sobre la construcción de un hospital. El anuncio contiene el logotipo institucional del gobierno, pero en la esquina inferior incluye la frase \"Cumpliendo mis promesas - Roberto Gómez\" y su fotografía sonriendo.",
            "opciones": [
                    "A) Es legal si el gasto se hizo con recursos privados del Gobernador.",
                    "B) Es inconstitucional. La propaganda bajo cualquier modalidad de comunicación social debe tener carácter institucional; en ningún caso incluirá nombres, imágenes, voces o símbolos que impliquen promoción personalizada de cualquier servidor público.",
                    "C) Es legal siempre que falten más de 6 meses para la elección local.",
                    "D) Es legal porque rendir cuentas a través de espectaculares es una obligación de transparencia."
            ],
            "respuesta_correcta": "B) Es inconstitucional. La propaganda bajo cualquier modalidad de comunicación social debe tener carácter institucional; en ningún caso incluirá nombres, imágenes, voces o símbolos que impliquen promoción personalizada de cualquier servidor público.",
            "justificacion_juridica": "Art. 134, párrafo octavo: \"La propaganda, bajo cualquier modalidad de comunicación social... En ningún caso esta propaganda incluirá nombres, imágenes, voces o símbolos que impliquen promoción personalizada de cualquier servidor público\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "El Artículo 134 prohíbe de tajo la promoción personalizada (nombres, imágenes, voces) de servidores públicos en toda propaganda financiada con recursos públicos."
    },
    {
            "id": 42,
            "eje": "CPEUM",
            "tema": "Imparcialidad en el Uso de Recursos Públicos",
            "pregunta": "El Director de una paraestatal obliga a sus empleados subordinados a asistir en horario laboral a un mitin político del candidato oficial, utilizando vehículos de la dependencia, justificando que \"el presupuesto es del pueblo\".",
            "opciones": [
                    "A) Viola la ley electoral secundaria, pero no existe disposición constitucional directa al respecto.",
                    "B) Es inconstitucional. Los servidores públicos tienen en todo tiempo la obligación de aplicar con imparcialidad los recursos públicos que están bajo su responsabilidad, sin influir en la equidad de la competencia entre partidos.",
                    "C) Es legal si los empleados firmaron un formato de asistencia voluntaria.",
                    "D) Se justifica bajo el principio del libre desarrollo de la asociación política del sindicato de la paraestatal."
            ],
            "respuesta_correcta": "B) Es inconstitucional. Los servidores públicos tienen en todo tiempo la obligación de aplicar con imparcialidad los recursos públicos que están bajo su responsabilidad, sin influir en la equidad de la competencia entre partidos.",
            "justificacion_juridica": "Art. 134, párrafo séptimo: \"Los servidores públicos... tienen en todo tiempo la obligación de aplicar con imparcialidad los recursos públicos que están bajo su responsabilidad, sin influir en la equidad de la competencia entre los partidos políticos\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "El principio constitucional de imparcialidad en el uso de recursos públicos obliga a todo funcionario a no intervenir materialmente en la equidad electoral."
    },
    {
            "id": 43,
            "eje": "CPEUM",
            "tema": "Revocación de Mandato - Vinculatoriedad",
            "pregunta": "Se realiza la jornada de Revocación de Mandato del Presidente de la República. Participa el 25% de la lista nominal y el 90% vota por revocarle el mandato al Ejecutivo.",
            "opciones": [
                    "A) El Presidente debe renunciar inmediatamente al existir una mayoría abrumadora en su contra.",
                    "B) La consulta es nula y carece de efectos vinculantes. Para que el proceso sea válido y vinculatorio, la participación debe ser de al menos el cuarenta por ciento de las personas inscritas en la lista nominal.",
                    "C) El resultado pasa al Congreso de la Unión para que emitan el decreto final de destitución.",
                    "D) Se debe convocar a una segunda vuelta en un lapso no mayor a 30 días para asegurar mayor afluencia."
            ],
            "respuesta_correcta": "B) La consulta es nula y carece de efectos vinculantes. Para que el proceso sea válido y vinculatorio, la participación debe ser de al menos el cuarenta por ciento de las personas inscritas en la lista nominal.",
            "justificacion_juridica": "Art. 35, fracción IX, apartado 4: \"Para que el proceso de revocación de mandato sea válido deberá haber una participación de, por lo menos, el cuarenta por ciento de las personas inscritas en la lista nominal de electores\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "El umbral de validez vinculatoria para procesos de Revocación de Mandato y Consulta Popular es taxativamente del 40% de la Lista Nominal."
    },
    {
            "id": 44,
            "eje": "CPEUM",
            "tema": "Consulta Popular - Materias Prohibidas",
            "pregunta": "Un grupo ciudadano recaba firmas (más del 2% del padrón) para solicitar una Consulta Popular sobre la eliminación de los impuestos al consumo (IVA), argumentando protección a la economía popular.",
            "opciones": [
                    "A) El INE debe organizar la consulta porque cumplieron el requisito de firmas del padrón.",
                    "B) La consulta es improcedente. La Constitución prohíbe explícitamente someter a consulta popular los ingresos y gastos del Estado, así como el sistema financiero.",
                    "C) La Suprema Corte debe modificar la pregunta para que no suene a evasión fiscal y proceder con la consulta.",
                    "D) Se turna a la Cámara de Diputados para que la apruebe como iniciativa de ley preferente."
            ],
            "respuesta_correcta": "B) La consulta es improcedente. La Constitución prohíbe explícitamente someter a consulta popular los ingresos y gastos del Estado, así como el sistema financiero.",
            "justificacion_juridica": "Art. 35, fracción VIII, apartado 3: \"No podrán ser objeto de consulta popular... los ingresos y gastos del Estado; la seguridad nacional y la organización, funcionamiento y disciplina de la Fuerza Armada permanente\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "Materias fiscales, ingresos/gastos del Estado, seguridad nacional y derechos humanos no pueden ser sometidos a Consulta Popular."
    },
    {
            "id": 45,
            "eje": "CPEUM",
            "tema": "Acceso a Radio y TV - Periodo Ordinario",
            "pregunta": "Fuera de procesos electorales (año no electoral), los partidos políticos exigen que se les otorguen los mismos 48 minutos diarios en radio y televisión que reciben durante campañas.",
            "opciones": [
                    "A) Tienen derecho porque las prerrogativas son permanentes e irrenunciables.",
                    "B) Es improcedente. Fuera de los periodos de precampañas y campañas electorales federales, el INE asignará a los partidos políticos solo el 12% del tiempo total del Estado (equivalente a minutos reducidos) para la difusión de sus actividades ordinarias.",
                    "C) El tiempo se divide en 50% para el gobierno y 50% para partidos políticos en años no electorales.",
                    "D) Es improcedente porque fuera de proceso electoral el tiempo en radio y TV se subasta a privados."
            ],
            "respuesta_correcta": "B) Es improcedente. Fuera de los periodos de precampañas y campañas electorales federales, el INE asignará a los partidos políticos solo el 12% del tiempo total del Estado (equivalente a minutos reducidos) para la difusión de sus actividades ordinarias.",
            "justificacion_juridica": "Art. 41, Base III, Apartado A, inciso g): \"Fuera de los periodos de precampañas y campañas electorales federales, al Instituto Nacional Electoral le será asignado hasta el doce por ciento del tiempo total de que el Estado disponga en radio y televisión...\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "El acceso a medios para partidos políticos en periodo ordinario se restringe al 12% del total de tiempos del Estado administrados por el INE."
    },
    {
            "id": 46,
            "eje": "CPEUM",
            "tema": "Suspensión del Trámite de Revocación de Mandato",
            "pregunta": "Durante el cuarto año del periodo presidencial, un partido político intenta recolectar firmas para convocar a Revocación de Mandato, aduciendo pérdida de confianza.",
            "opciones": [
                    "A) La petición procede si obtienen el 3% de firmas de 17 entidades federativas.",
                    "B) Es improcedente. La Revocación de Mandato del Presidente solo podrá solicitarse en una sola ocasión y durante los tres meses posteriores a la conclusión del tercer año del periodo constitucional.",
                    "C) Procede si cuentan con el apoyo de las dos terceras partes del Congreso de la Unión.",
                    "D) El Tribunal Electoral debe avalar si la \"pérdida de confianza\" está suficientemente motivada para el trámite."
            ],
            "respuesta_correcta": "B) Es improcedente. La Revocación de Mandato del Presidente solo podrá solicitarse en una sola ocasión y durante los tres meses posteriores a la conclusión del tercer año del periodo constitucional.",
            "justificacion_juridica": "Art. 35, fracción IX, apartado 1: \"Podrá solicitarse en una sola ocasión y durante los tres meses posteriores a la conclusión del tercer año del periodo constitucional\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "Existe una ventana de temporalidad inamovible (tres meses posteriores al tercer año) para solicitar la Revocación de Mandato."
    },
    {
            "id": 47,
            "eje": "CPEUM",
            "tema": "Inaplicación de Leyes Electorales (Control de Constitucionalidad)",
            "pregunta": "Una Junta Local del INE aplica una ley electoral estatal para resolver una controversia local. El partido afectado acude al Tribunal Electoral, argumentando que esa ley local contradice la Constitución.",
            "opciones": [
                    "A) El TEPJF debe desechar el asunto porque el único órgano para invalidar leyes es la SCJN mediante Acción de Inconstitucionalidad.",
                    "B) Las Salas del Tribunal Electoral pueden resolver la no aplicación de leyes electorales que contraríen la Constitución, con efectos aplicables solo al caso concreto, dando vista a la SCJN.",
                    "C) El INE tiene la facultad de derogar oficiosamente las leyes locales inconstitucionales.",
                    "D) El TEPJF puede expulsar la ley del ordenamiento jurídico publicándolo en el DOF."
            ],
            "respuesta_correcta": "B) Las Salas del Tribunal Electoral pueden resolver la no aplicación de leyes electorales que contraríen la Constitución, con efectos aplicables solo al caso concreto, dando vista a la SCJN.",
            "justificacion_juridica": "Art. 99, párrafo sexto: \"Sin perjuicio de lo dispuesto por el artículo 105 [Acción de Inconstitucionalidad], las salas del Tribunal Electoral podrán resolver la no aplicación de leyes sobre la materia electoral contrarias a la presente Constitución. Las resoluciones que se dicten en el ejercicio de esta facultad se limitarán al caso concreto de que se trate...\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "El TEPJF ejerce control de constitucionalidad electoral mediante la \"inaplicación al caso concreto\", sin declarar la invalidez general de la norma."
    },
    {
            "id": 48,
            "eje": "CPEUM",
            "tema": "Remoción de Consejeros de OPLEs",
            "pregunta": "El Congreso de un Estado, por mayoría calificada, decide destituir a la Consejera Presidenta del Organismo Público Local Electoral (OPLE) por considerar que actuó con parcialidad en la elección de Gobernador.",
            "opciones": [
                    "A) La remoción es legal porque el OPLE pertenece al gobierno estatal y el Congreso tiene la facultad de juicio político.",
                    "B) Es inconstitucional. Los consejeros de los OPLEs solo pueden ser removidos por el Consejo General del INE, mediante causa grave establecida en la ley.",
                    "C) La remoción procede, pero la Consejera puede solicitar un amparo a la justicia federal.",
                    "D) El Congreso local debe solicitar la remoción al Tribunal Superior de Justicia del Estado."
            ],
            "respuesta_correcta": "B) Es inconstitucional. Los consejeros de los OPLEs solo pueden ser removidos por el Consejo General del INE, mediante causa grave establecida en la ley.",
            "justificacion_juridica": "Art. 116, fracción IV, inciso c), párrafo tercero: \"Los consejeros electorales estatales y de la Ciudad de México... sólo podrán ser removidos por el Consejo General del Instituto Nacional Electoral, por las causas graves que establezca la ley\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La designación y remoción de los consejeros electorales locales (OPLEs) es potestad exclusiva del Consejo General del INE."
    },
    {
            "id": 49,
            "eje": "CPEUM",
            "tema": "Cómputos Distritales de Presidente (Plazos)",
            "pregunta": "Un partido político impugna ante la Suprema Corte de Justicia que las elecciones de 2024 son nulas porque los resultados presidenciales no se publicaron el mismo domingo de la jornada electoral a la medianoche.",
            "opciones": [
                    "A) Tiene razón, la ausencia de resultados definitivos el domingo viola el principio de certeza.",
                    "B) Es incorrecto, el conteo preliminar rápido es definitivo y la corte debe validarlo en 24 horas.",
                    "C) Es infundado. La Constitución otorga las atribuciones de conteo formal en los plazos de ley (miércoles siguiente) y los resultados no pueden calificarse o anularse por amparos ante la SCJN de manera directa en primera instancia.",
                    "D) Tiene razón, pero debe impugnar mediante controversia constitucional."
            ],
            "respuesta_correcta": "C) Es infundado. La Constitución otorga las atribuciones de conteo formal en los plazos de ley (miércoles siguiente) y los resultados no pueden calificarse o anularse por amparos ante la SCJN de manera directa en primera instancia.",
            "justificacion_juridica": "Art. 60 y Art. 99 (Contexto procedimental). Art 99 Fracc II: El TEPJF hace el cómputo final de la elección presidencial basándose en los cómputos distritales. Las acciones electorales no proceden vía amparo en materia sustantiva.",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Los resultados oficiales nacen de los cómputos distritales y su resolución definitiva compete a las Salas del TEPJF, no a juzgados de amparo ni resultados la misma noche."
    },
    {
            "id": 50,
            "eje": "CPEUM",
            "tema": "Pérdida de Registro por Nulidad Constitucional",
            "pregunta": "Un partido político es declarado responsable por el TEPJF de haber adquirido tiempos en televisión sistemáticamente. Además de anularse la elección, se propone cancelar su registro nacional.",
            "opciones": [
                    "A) La cancelación del registro por compra de TV es automática por mandato constitucional.",
                    "B) El registro nacional no puede cancelarse por conductas atípicas en una sola elección.",
                    "C) La cancelación del registro es procedente si la conducta fue grave, sistemática y de gran escala, conforme a las leyes reglamentarias derivadas del mandato constitucional.",
                    "D) La cancelación solo aplica si el partido lavó dinero."
            ],
            "respuesta_correcta": "C) La cancelación del registro es procedente si la conducta fue grave, sistemática y de gran escala, conforme a las leyes reglamentarias derivadas del mandato constitucional.",
            "justificacion_juridica": "Art. 41, Base VI (párrafo final): \"La ley establecerá un sistema de nulidades... [y] las sanciones correspondientes por la comisión de conductas que la ley clasifique como graves... En estos casos, la ley establecerá la cancelación del registro como partido político\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "La Constitución faculta a la legislación secundaria a establecer la cancelación del registro de un partido político que cometa de forma grave y sistemática violaciones constitucionales."
    },
    {
            "id": 51,
            "eje": "CPEUM",
            "tema": "Financiamiento Público - Partidos de Nueva Creación",
            "pregunta": "Un partido político recién registrado exige recibir el mismo monto de financiamiento público para campaña que el partido que obtuvo el 40% de la votación en la elección pasada, argumentando el principio de equidad.",
            "opciones": [
                    "A) El INE debe concederlo porque la equidad implica igualdad absoluta de recursos para todos los contendientes.",
                    "B) Es improcedente. La Constitución establece que el financiamiento se distribuye 30% igualitario y 70% según el porcentaje de votos de la elección anterior. Los nuevos partidos solo reciben una parte de la bolsa del 30%.",
                    "C) El partido recibe un bono de inicio de operaciones equivalente al 5% del padrón electoral.",
                    "D) El partido nuevo no recibe financiamiento público hasta su segunda elección."
            ],
            "respuesta_correcta": "B) Es improcedente. La Constitución establece que el financiamiento se distribuye 30% igualitario y 70% según el porcentaje de votos de la elección anterior. Los nuevos partidos solo reciben una parte de la bolsa del 30%.",
            "justificacion_juridica": "Art. 41, Base II, inciso a): \"El treinta por ciento de la cantidad que resulte de acuerdo a lo señalado anteriormente, se distribuirá entre los partidos políticos en forma igualitaria y el setenta por ciento restante de acuerdo con el porcentaje de votos que hubieren obtenido en la elección de diputados inmediata anterior\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "El financiamiento ordinario (y de campañas derivadas) se distribuye 30% de manera igualitaria y 70% proporcional a la fuerza electoral previa; los nuevos participan solo en el 30%."
    },
    {
            "id": 52,
            "eje": "CPEUM",
            "tema": "Derecho de Asociación y Extranjeros",
            "pregunta": "Un ciudadano español, residente permanente en México por más de 10 años, acude al INE para afiliarse a un partido político nacional.",
            "opciones": [
                    "A) Puede afiliarse si el Instituto Nacional de Migración expide un certificado de arraigo.",
                    "B) Su afiliación es válida porque la Constitución otorga derechos humanos a todos los que pisan el territorio nacional.",
                    "C) La afiliación debe ser rechazada. La Constitución prohíbe la intervención de extranjeros en los asuntos políticos del país de manera absoluta.",
                    "D) Puede afiliarse pero no tiene derecho a postularse a cargos de elección popular."
            ],
            "respuesta_correcta": "C) La afiliación debe ser rechazada. La Constitución prohíbe la intervención de extranjeros en los asuntos políticos del país de manera absoluta.",
            "justificacion_juridica": "Art. 33 (relacionado con el 41 Base I): \"Los extranjeros no podrán de ninguna manera inmiscuirse en los asuntos políticos del país\". Art. 41 Base I: \"Sólo los ciudadanos podrán formar partidos políticos y afiliarse libre e individualmente a ellos...\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Los derechos políticos de asociación, afiliación partidista y votación son exclusivos e irrenunciables de los ciudadanos mexicanos; prohibición estricta a extranjeros."
    },
    {
            "id": 53,
            "eje": "CPEUM",
            "tema": "Jurisdicción Indígena en Materia Electoral",
            "pregunta": "En una comunidad regida por Sistemas Normativos Internos (usos y costumbres), la asamblea comunitaria impide votar a las mujeres en la elección de su alcalde. Argumentan que la Constitución ampara su autonomía y libre determinación.",
            "opciones": [
                    "A) La asamblea tiene razón absoluta al operar bajo la protección del Artículo 2 constitucional.",
                    "B) El TEPJF debe anular la elección. La Constitución condiciona la libre determinación indígena al respeto irrestricto de las garantías constitucionales, los derechos humanos y, de manera relevante, la participación de las mujeres en condiciones de igualdad.",
                    "C) El INE debe enviar casillas federales custodiadas por el Ejército para que voten las mujeres.",
                    "D) La votación se valida pero se descuenta un porcentaje al financiamiento del municipio."
            ],
            "respuesta_correcta": "B) El TEPJF debe anular la elección. La Constitución condiciona la libre determinación indígena al respeto irrestricto de las garantías constitucionales, los derechos humanos y, de manera relevante, la participación de las mujeres en condiciones de igualdad.",
            "justificacion_juridica": "Art. 2, Apartado A, fracción III: \"...garantizando que las mujeres y los hombres indígenas disfrutarán y ejercerán su derecho de votar y ser votados en condiciones de igualdad; así como a acceder y desempeñar los cargos públicos y de elección popular...\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La autonomía de los pueblos indígenas tiene como límite constitucional insalvable el respeto a los derechos humanos y la igualdad política y electoral de las mujeres."
    },
    {
            "id": 54,
            "eje": "CPEUM",
            "tema": "Difusión de Encuestas Electorales",
            "pregunta": "El día de la jornada electoral, a las 14:00 horas, una casa encuestadora nacional publica en sus redes sociales los resultados de una \"encuesta de salida\" declarando ganador a un candidato presidencial.",
            "opciones": [
                    "A) Es legal porque las redes sociales no están reguladas en la Constitución, solo la radio y la TV.",
                    "B) Es inconstitucional. Durante los tres días previos a la elección y hasta el cierre oficial de las casillas, queda estrictamente prohibida la publicación o difusión de encuestas o sondeos de opinión.",
                    "C) Es válido si la encuestadora está registrada ante la Secretaría de Gobernación.",
                    "D) Solo se permiten encuestas de salida en elecciones intermedias."
            ],
            "respuesta_correcta": "B) Es inconstitucional. Durante los tres días previos a la elección y hasta el cierre oficial de las casillas, queda estrictamente prohibida la publicación o difusión de encuestas o sondeos de opinión.",
            "justificacion_juridica": "Art. 213 (Ley reglamentaria LGIPE derivado de principios constitucionales Art 41 Base V apartados de certeza). *Aplicando estrictamente el CPEUM, la reserva legal obliga al silencio*. (Nota: La veda de encuestas es mandato derivado de los principios rectores de certeza e imparcialidad del Art 41).",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "La publicidad de encuestas y sondeos electorales está prohibida durante la veda y hasta el cierre de las casillas por mandato del principio de equidad y certeza."
    },
    {
            "id": 55,
            "eje": "CPEUM",
            "tema": "Independencia del Tribunal Electoral",
            "pregunta": "El Consejo de la Judicatura Federal, dependiente de la SCJN, emite un acuerdo modificando el número de salas regionales del TEPJF por cuestiones de \"austeridad republicana\".",
            "opciones": [
                    "A) El acuerdo es válido porque el TEPJF pertenece al Poder Judicial de la Federación y el CJF lo administra.",
                    "B) Es inconstitucional. El Tribunal Electoral es la máxima autoridad en la materia y su estructura de Salas (una Superior y cinco Regionales) está determinada en la Constitución; no puede ser modificada por el CJF.",
                    "C) El acuerdo es válido pero debe ser avalado por el Presidente de la República.",
                    "D) Es inconstitucional, esa modificación solo la puede hacer el Consejo General del INE."
            ],
            "respuesta_correcta": "B) Es inconstitucional. El Tribunal Electoral es la máxima autoridad en la materia y su estructura de Salas (una Superior y cinco Regionales) está determinada en la Constitución; no puede ser modificada por el CJF.",
            "justificacion_juridica": "Art. 99: \"El Tribunal Electoral será, con excepción de lo dispuesto en la fracción II del artículo 105 de esta Constitución, la máxima autoridad jurisdiccional en la materia y órgano especializado del Poder Judicial de la Federación... funcionará en una Sala Superior así como en Salas Regionales...\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La estructura orgánica fundamental del Tribunal Electoral (Sala Superior y Regionales) está tasada en la Constitución, no en la administración ordinaria del CJF."
    },
    {
            "id": 56,
            "eje": "CPEUM",
            "tema": "Fines Constitucionales de los Partidos",
            "pregunta": "Un partido político establece en su declaración de principios que su objetivo principal es administrar centros comerciales y usar los dividendos para regalar despensas.",
            "opciones": [
                    "A) Es legal porque los partidos tienen libertad de autodeterminación estatutaria.",
                    "B) Es inconstitucional. El fin constitucional de los partidos es promover la participación del pueblo en la vida democrática y hacer posible el acceso de éstos al ejercicio del poder público.",
                    "C) Es legal solo si los centros comerciales operan fuera del proceso electoral.",
                    "D) Es improcedente porque los partidos solo pueden administrar bancos de sangre."
            ],
            "respuesta_correcta": "B) Es inconstitucional. El fin constitucional de los partidos es promover la participación del pueblo en la vida democrática y hacer posible el acceso de éstos al ejercicio del poder público.",
            "justificacion_juridica": "Art. 41, Base I: \"Los partidos políticos tienen como fin promover la participación del pueblo en la vida democrática, fomentar el principio de paridad de género... y como organizaciones de ciudadanos, hacer posible el acceso de éstos al ejercicio del poder público...\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "Los partidos políticos son entidades de interés público con fines tasados constitucionalmente enfocados en la representación y acceso al poder democrático, no en actividades lucrativas."
    },
    {
            "id": 57,
            "eje": "CPEUM",
            "tema": "Consejeros del Poder Legislativo ante el INE",
            "pregunta": "Durante una sesión del Consejo General del INE, un Consejero del Poder Legislativo (Diputado de un partido) emite su voto en contra de una multa hacia su coalición.",
            "opciones": [
                    "A) Su voto es válido porque representa a la soberanía popular legislativa.",
                    "B) El voto es nulo. Los Consejeros del Poder Legislativo en el Consejo General del INE asisten con voz pero sin voto.",
                    "C) Su voto es válido si está respaldado por el líder de su fracción parlamentaria.",
                    "D) Los legisladores no pueden formar parte del Consejo General bajo ninguna figura."
            ],
            "respuesta_correcta": "B) El voto es nulo. Los Consejeros del Poder Legislativo en el Consejo General del INE asisten con voz pero sin voto.",
            "justificacion_juridica": "Art. 41, Base V, Apartado A: \"El Consejo General se integrará por un consejero Presidente, diez consejeros electorales, consejeros del Poder Legislativo, los representantes de los partidos políticos y un Secretario Ejecutivo... La ley determinará las reglas para la organización... los consejeros del Poder Legislativo y representantes partidistas tendrán voz, pero no voto\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "La integración del Consejo General incluye representaciones legislativas y partidistas que gozan de voz en el debate, pero tienen prohibición absoluta de voto."
    },
    {
            "id": 58,
            "eje": "CPEUM",
            "tema": "Requisitos de Elegibilidad - Ministros de Culto",
            "pregunta": "Un sacerdote católico en activo se postula para candidato a Presidente Municipal en su localidad, asegurando que su liderazgo espiritual garantizará una elección pacífica.",
            "opciones": [
                    "A) La postulación es válida por la libertad de culto consagrada en el Artículo 24.",
                    "B) Es inconstitucional. Para ser votado, la Constitución exige no ser ministro de algún culto religioso; salvo que se separen de manera formal, material y definitiva en la forma y tiempo que establezca la ley.",
                    "C) Puede postularse pero el OPLE le descontará el tiempo en púlpito de sus topes de precampaña.",
                    "D) Es legal siempre que su iglesia esté registrada ante la Dirección General de Asuntos Religiosos."
            ],
            "respuesta_correcta": "B) Es inconstitucional. Para ser votado, la Constitución exige no ser ministro de algún culto religioso; salvo que se separen de manera formal, material y definitiva en la forma y tiempo que establezca la ley.",
            "justificacion_juridica": "Art. 130, inciso d) y correlativos: \"Los ministros de cultos no podrán desempeñar cargos públicos. Como ciudadanos tendrán derecho a votar, pero no a ser votados. Quienes hubieren dejado de ser ministros de cultos con la anticipación y en la forma que establezca la ley, podrán ser votados\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "El estado laico impone la prohibición constitucional de votar pasivamente (ser votado) a los ministros de culto religioso en activo."
    },
    {
            "id": 59,
            "eje": "CPEUM",
            "tema": "Asignación de Senadores - Representación Proporcional",
            "pregunta": "Un partido argumenta que la asignación de los 32 Senadores de representación proporcional (Lista Nacional) debe dividirse por circunscripciones igual que los diputados.",
            "opciones": [
                    "A) Tiene razón, deben crearse 5 circunscripciones para el Senado.",
                    "B) Es incorrecto. Los treinta y dos senadores restantes serán elegidos según el principio de representación proporcional, mediante el sistema de listas votadas en una sola circunscripción plurinominal nacional.",
                    "C) Los senadores plurinominales son designados directamente por el Presidente de la República.",
                    "D) Se asignan a los perdedores con los mejores segundos lugares (repechaje)."
            ],
            "respuesta_correcta": "B) Es incorrecto. Los treinta y dos senadores restantes serán elegidos según el principio de representación proporcional, mediante el sistema de listas votadas en una sola circunscripción plurinominal nacional.",
            "justificacion_juridica": "Art. 56: \"Los treinta y dos senadores restantes serán elegidos según el principio de representación proporcional, mediante el sistema de listas votadas en una sola circunscripción plurinominal nacional...\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La Lista Nacional plurinominal para el Senado se vota en una circunscripción única que abarca todo el país."
    },
    {
            "id": 60,
            "eje": "CPEUM",
            "tema": "Jornada Electoral Federal",
            "pregunta": "El Congreso aprueba que las próximas elecciones federales de diputados se realicen en el mes de octubre para que no coincidan con la temporada de lluvias.",
            "opciones": [
                    "A) La reforma es válida al estar dentro de la competencia organizativa del Congreso.",
                    "B) Es inconstitucional. Las elecciones federales y locales deberán celebrarse el primer domingo de junio del año que corresponda.",
                    "C) Es legal si el TEPJF avala la urgencia climática.",
                    "D) La jornada electoral se celebra históricamente el primer domingo de julio y no se puede mover a octubre."
            ],
            "respuesta_correcta": "B) Es inconstitucional. Las elecciones federales y locales deberán celebrarse el primer domingo de junio del año que corresponda.",
            "justificacion_juridica": "Art. 116, fracción IV, inciso a) [y correlativos en Transitorios]: \"...la jornada comicial tenga lugar el primer domingo de junio del año que corresponda...\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "La homologación de calendarios electorales fijó constitucionalmente la jornada comicial concurrente el primer domingo de junio del año respectivo."
    },
    {
            "id": 61,
            "eje": "CPEUM",
            "tema": "Impugnación Constitucional de Leyes Electorales",
            "pregunta": "Un partido político busca invalidar de manera general una reforma a la Ley General de Partidos Políticos aprobada por el Congreso, interponiendo un amparo directo ante un Juez de Distrito a los 60 días de publicada.",
            "opciones": [
                    "A) El amparo es la vía idónea para proteger derechos políticos colectivos.",
                    "B) Es improcedente. La única vía para impugnar la inconstitucionalidad de leyes electorales de forma general es la Acción de Inconstitucionalidad ante la Suprema Corte, y debe presentarse dentro de los treinta días naturales siguientes a la fecha de publicación.",
                    "C) El partido debe acudir ante el Consejo General del INE.",
                    "D) El TEPJF debe resolverlo emitiendo una jurisprudencia derogatoria."
            ],
            "respuesta_correcta": "B) Es improcedente. La única vía para impugnar la inconstitucionalidad de leyes electorales de forma general es la Acción de Inconstitucionalidad ante la Suprema Corte, y debe presentarse dentro de los treinta días naturales siguientes a la fecha de publicación.",
            "justificacion_juridica": "Art. 105, fracción II: \"De las acciones de inconstitucionalidad... Las acciones de inconstitucionalidad podrán ejercitarse, dentro de los treinta días naturales siguientes a la fecha de publicación de la norma...\". (El inciso f del mismo párrafo faculta a los partidos políticos).",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La Acción de Inconstitucionalidad ante la SCJN (promovida en 30 días) es la única herramienta de control abstracto general contra leyes electorales."
    },
    {
            "id": 62,
            "eje": "CPEUM",
            "tema": "Veda de Modificaciones a la Ley Electoral",
            "pregunta": "Faltando 45 días para el inicio del proceso electoral federal, la Cámara de Diputados aprueba y publica una reforma drástica al sistema de cómputos distritales.",
            "opciones": [
                    "A) La reforma es válida y aplicará inmediatamente al proceso electoral que está por iniciar.",
                    "B) Es inconstitucional. Las leyes electorales federales y locales deberán promulgarse y publicarse por lo menos noventa días antes de que inicie el proceso electoral en que vayan a aplicarse.",
                    "C) Es legal si la reforma se aprueba por unanimidad de todas las fuerzas políticas.",
                    "D) Aplicará al proceso solo si el Consejo General del INE la ratifica."
            ],
            "respuesta_correcta": "B) Es inconstitucional. Las leyes electorales federales y locales deberán promulgarse y publicarse por lo menos noventa días antes de que inicie el proceso electoral en que vayan a aplicarse.",
            "justificacion_juridica": "Art. 105, fracción II (penúltimo párrafo): \"Las leyes electorales federal y locales deberán promulgarse y publicarse por lo menos noventa días antes de que inicie el proceso electoral en que vayan a aplicarse, y durante el mismo no podrá haber modificaciones legales fundamentales\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Para garantizar la certeza del proceso, existe una veda legislativa que prohíbe promulgar modificaciones electorales fundamentales dentro de los 90 días previos al inicio del proceso."
    },
    {
            "id": 63,
            "eje": "CPEUM",
            "tema": "Uso Exclusivo de la Fuerza Pública en Casilla",
            "pregunta": "Un partido político estatal crea un \"ejército de defensa del voto\", integrado por civiles uniformados que rodean las casillas durante la jornada electoral en actitud intimidante, aduciendo coadyuvancia con el INE.",
            "opciones": [
                    "A) Están protegidos por la libertad de reunión pacífica.",
                    "B) La acción atenta contra el orden constitucional. La seguridad durante el proceso comicial y la salvaguarda de las casillas corresponde en exclusiva a la autoridad electoral apoyada por la fuerza pública legal.",
                    "C) Es válido siempre y cuando no porten armas de fuego.",
                    "D) Es legal si el OPLE emitió un gafete de \"observadores especiales\" a la agrupación."
            ],
            "respuesta_correcta": "B) La acción atenta contra el orden constitucional. La seguridad durante el proceso comicial y la salvaguarda de las casillas corresponde en exclusiva a la autoridad electoral apoyada por la fuerza pública legal.",
            "justificacion_juridica": "Art. 41 y Art. 21. El monopolio del uso de la fuerza y la seguridad pública corresponde al Estado (Art. 21). El INE es el garante de la instalación y desarrollo de la jornada electoral (Art. 41). La intimidación paramilitar anula la libertad del sufragio.",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La salvaguarda del sufragio libre excluye la formación de grupos parapoliciales partidistas; la seguridad comicial es potestad exclusiva del Estado y la autoridad electoral."
    },
    {
            "id": 64,
            "eje": "CPEUM",
            "tema": "Paridad en Designaciones Públicas",
            "pregunta": "El Congreso expide una ley secundaria para la integración de la Suprema Corte y Órganos Autónomos sin establecer mecanismos de alternancia de género.",
            "opciones": [
                    "A) La paridad es optativa en órganos técnicos, siendo obligatoria solo en el Poder Legislativo.",
                    "B) Es inconstitucional. La ley determinará las formas y modalidades que correspondan, para observar el principio de paridad de género en los nombramientos de las personas titulares de las secretarías de despacho, en la integración de los organismos autónomos, etc.",
                    "C) Es legal si lo deciden por votación económica.",
                    "D) La paridad solo obliga al titular del Ejecutivo, no a los demás poderes."
            ],
            "respuesta_correcta": "B) Es inconstitucional. La ley determinará las formas y modalidades que correspondan, para observar el principio de paridad de género en los nombramientos de las personas titulares de las secretarías de despacho, en la integración de los organismos autónomos, etc.",
            "justificacion_juridica": "Art. 41, Base I: \"...para observar el principio de paridad de género en los nombramientos de las personas titulares de las secretarías de despacho del Poder Ejecutivo Federal y sus equivalentes en las entidades federativas... y en la integración de los organismos autónomos\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "El principio de \"Paridad en Todo\" obliga constitucionalmente la integración equitativa de todos los poderes públicos y organismos constitucionales autónomos."
    },
    {
            "id": 65,
            "eje": "CPEUM",
            "tema": "Independencia de las Resoluciones Electorales",
            "pregunta": "Un Tribunal Colegiado de Circuito emite un amparo en revisión ordenando al TEPJF cambiar el sentido de una sentencia en materia de nulidad de casillas.",
            "opciones": [
                    "A) El TEPJF debe acatar porque los Tribunales Colegiados son jerárquicamente superiores en materia de amparo.",
                    "B) Es improcedente y sin efectos. Las resoluciones del Tribunal Electoral del Poder Judicial de la Federación son definitivas e inatacables en materia jurisdiccional electoral, no admitiendo recurso judicial alguno.",
                    "C) El Tribunal Electoral acatará la resolución si esta fue avalada por el CJF.",
                    "D) El TEPJF someterá la resolución de amparo a una consulta del Consejo General del INE."
            ],
            "respuesta_correcta": "B) Es improcedente y sin efectos. Las resoluciones del Tribunal Electoral del Poder Judicial de la Federación son definitivas e inatacables en materia jurisdiccional electoral, no admitiendo recurso judicial alguno.",
            "justificacion_juridica": "Art. 99, párrafo primero y cuarto: \"El Tribunal Electoral será... la máxima autoridad jurisdiccional en la materia... Al Tribunal Electoral le corresponde resolver en forma definitiva e inatacable...\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Las resoluciones jurisdiccionales del TEPJF gozan del principio de definitividad absoluta; son jurídicamente inatacables por otras vías (incluyendo el amparo ordinario)."
    },

    # --- BLOQUE NUEVO: LGIPE (30 casos) ---
    {
            "id": 66,
            "eje": "LGIPE",
            "tema": "Sesiones de las Juntas Distritales Ejecutivas",
            "pregunta": "Durante el mes de enero del año de la elección, el Vocal Ejecutivo convoca a sesión ordinaria de la Junta Distrital para el día 25. El Vocal de Organización argumenta que las sesiones ordinarias deben realizarse obligatoriamente la primera semana de cada mes según los acuerdos del Consejo General.",
            "opciones": [
                    "A) El Vocal de Organización tiene razón, las sesiones deben ser la primera semana del mes.",
                    "B) Las Juntas Distritales Ejecutivas sesionarán por lo menos una vez al mes, sin especificarse una semana exacta en la ley para las ordinarias.",
                    "C) Durante el proceso electoral, las Juntas Distritales sesionan permanentemente cada 15 días.",
                    "D) La sesión debe ser convocada por el Vocal Secretario, no por el Vocal Ejecutivo."
            ],
            "respuesta_correcta": "B) Las Juntas Distritales Ejecutivas sesionarán por lo menos una vez al mes, sin especificarse una semana exacta en la ley para las ordinarias.",
            "justificacion_juridica": "Artículo 72, numeral 2 de la LGIPE: \"Las Juntas Distritales Ejecutivas sesionarán por lo menos una vez al mes, bajo la presidencia del Vocal Ejecutivo\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La ley exige al menos una sesión mensual de la Junta Distrital Ejecutiva, sin restringir legalmente la semana específica."
    },
    {
            "id": 67,
            "eje": "LGIPE",
            "tema": "Instalación de Casilla - Sustituciones a las 8:15 a.m.",
            "pregunta": "A las 8:15 a.m. del día de la Jornada Electoral, en la casilla 1245 Básica solo se encuentran presentes el Presidente y un Escrutador propietarios. Ante la fila de votantes, el Presidente decide designar a dos representantes de partido para cubrir las vacantes de Secretario y el otro Escrutador.",
            "opciones": [
                    "A) La decisión es correcta para garantizar la rápida apertura de la casilla y el derecho al voto.",
                    "B) Es inválido; debe recorrer el escalafón primero con los suplentes generales, y si no están, tomar ciudadanos de la fila, nunca representantes de partido.",
                    "C) El Presidente debe llamar a la Junta Distrital para que envíe Capacitadores Asistentes Electorales a fungir como funcionarios.",
                    "D) Es válido siempre y cuando los representantes de partido pertenezcan a coaliciones diferentes para garantizar imparcialidad."
            ],
            "respuesta_correcta": "B) Es inválido; debe recorrer el escalafón primero con los suplentes generales, y si no están, tomar ciudadanos de la fila, nunca representantes de partido.",
            "justificacion_juridica": "Artículo 274, numeral 3 de la LGIPE: \"Los nombramientos que se hagan conforme a lo dispuesto en el párrafo 1 de este artículo no podrán recaer, bajo ninguna circunstancia, en los representantes de los partidos políticos o de Candidatos Independientes\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Está estrictamente prohibido habilitar a representantes de partidos políticos o candidatos independientes como funcionarios de mesa directiva de casilla."
    },
    {
            "id": 68,
            "eje": "LGIPE",
            "tema": "Ubicación de Casillas - Inmuebles Prohibidos",
            "pregunta": "El Consejo Distrital aprueba ubicar una casilla en un local comercial que, durante la semana, funciona como restaurante y bar. El propietario asegura que el día de la elección cerrará la barra y no venderá alcohol.",
            "opciones": [
                    "A) Es legal si el propietario firma una carta compromiso ante el Vocal de Organización Electoral de no vender alcohol.",
                    "B) Es ilegal; la ley prohíbe expresamente instalar casillas en establecimientos fabriles, templos o locales destinados al expendio de bebidas embriagantes.",
                    "C) Es válido porque se prioriza el fácil y libre acceso de los electores, siendo irrelevante el uso comercial previo.",
                    "D) Solo es ilegal si el local está ubicado a menos de 50 metros de un cuartel militar o una oficina de partido."
            ],
            "respuesta_correcta": "B) Es ilegal; la ley prohíbe expresamente instalar casillas en establecimientos fabriles, templos o locales destinados al expendio de bebidas embriagantes.",
            "justificacion_juridica": "Artículo 255, numeral 1, inciso d) de la LGIPE: \"No ser establecimientos fabriles, templos o locales destinados al expendio de bebidas embriagantes\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La prohibición de ubicar casillas en locales de expendio de bebidas embriagantes es absoluta, independientemente de si operan o no el día de la jornada."
    },
    {
            "id": 69,
            "eje": "LGIPE",
            "tema": "Casillas Especiales - Límite de Boletas",
            "pregunta": "En una casilla especial ubicada en una central camionera, a las 14:00 horas se terminan las boletas. Un grupo de ciudadanos exige que el Presidente de casilla solicite más boletas a la Junta Distrital, argumentando su derecho constitucional al voto.",
            "opciones": [
                    "A) El Presidente de la casilla debe solicitar un bloque extra de 500 boletas a la sede distrital.",
                    "B) El Presidente debe levantar un acta de incidentes y remitir a los votantes a otra casilla especial, pues el número de boletas por casilla especial no será mayor a 1,500.",
                    "C) Se permite que los ciudadanos voten en hojas en blanco firmadas por los representantes de partido.",
                    "D) El Consejo Distrital puede autorizar el uso de boletas sobrantes de casillas contiguas para abastecer a la especial."
            ],
            "respuesta_correcta": "B) El Presidente debe levantar un acta de incidentes y remitir a los votantes a otra casilla especial, pues el número de boletas por casilla especial no será mayor a 1,500.",
            "justificacion_juridica": "Artículo 258, numeral 1 de la LGIPE: \"El número de boletas que se entreguen a las mesas directivas de las casillas especiales será un máximo de 1,500\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "Las casillas especiales tienen un límite legal inamovible de 1,500 boletas, sin posibilidad de reabastecimiento durante la jornada."
    },
    {
            "id": 70,
            "eje": "LGIPE",
            "tema": "Cierre Anticipado de Votación",
            "pregunta": "A las 16:30 horas, el Secretario de la casilla constata en la Lista Nominal que el 100% de los electores inscritos ya han emitido su voto. El Presidente consulta si puede cerrar la casilla.",
            "opciones": [
                    "A) Debe esperar obligatoriamente hasta las 18:00 horas por si llega algún elector con resolución del Tribunal.",
                    "B) Puede cerrar la votación antes de las 18:00 horas, dejando constancia en el acta correspondiente de que votaron todos los inscritos.",
                    "C) Solo puede cerrar si los representantes de todos los partidos políticos firman de conformidad.",
                    "D) Debe llamar al INE para solicitar autorización de cierre anticipado a través del CAE."
            ],
            "respuesta_correcta": "B) Puede cerrar la votación antes de las 18:00 horas, dejando constancia en el acta correspondiente de que votaron todos los inscritos.",
            "justificacion_juridica": "Artículo 277, numeral 2 de la LGIPE: \"Podrá cerrarse antes de la hora fijada en el párrafo anterior, sólo cuando el presidente y el secretario certifiquen que hubieren votado todos los electores incluidos en la lista nominal correspondiente\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "El cierre de casilla antes de las 18:00 horas es legal única y exclusivamente cuando ha votado el 100% de la lista nominal."
    },
    {
            "id": 71,
            "eje": "LGIPE",
            "tema": "Traslado de Paquetes Electorales - Tiempos",
            "pregunta": "Una casilla ubicada en una cabecera municipal (zona urbana) concluye su escrutinio a las 22:00 horas. El paquete llega al Consejo Distrital al día siguiente a las 14:00 horas. El partido perdedor exige la nulidad por ruptura de la cadena de custodia debido al tiempo excesivo.",
            "opciones": [
                    "A) El paquete está en tiempo porque la ley otorga hasta 24 horas para zonas urbanas.",
                    "B) El paquete es extemporáneo, pues la ley establece que en poblaciones urbanas la entrega debe hacerse inmediatamente.",
                    "C) El paquete es extemporáneo porque el plazo máximo en cabecera distrital es de 12 horas, independientemente del tipo de población.",
                    "D) El paquete está en tiempo si el CAE reportó tránsito denso en el SIJE."
            ],
            "respuesta_correcta": "B) El paquete es extemporáneo, pues la ley establece que en poblaciones urbanas la entrega debe hacerse inmediatamente.",
            "justificacion_juridica": "Artículo 299, numeral 1, inciso a) de la LGIPE: \"Inmediatamente, cuando se trate de casillas ubicadas en la cabecera del distrito\" y b) \"Hasta 12 horas cuando se trate de casillas urbanas ubicadas fuera de la cabecera...\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Los tiempos de entrega de paquetes electorales son categóricos: inmediatamente (cabecera distrital), 12 horas (urbano fuera de cabecera) y 24 horas (rural)."
    },
    {
            "id": 72,
            "eje": "LGIPE",
            "tema": "Inicio de los Cómputos Distritales",
            "pregunta": "El lunes posterior al día de la elección, la Junta Distrital ya tiene todos los paquetes electorales en bodega. El representante de un partido solicita iniciar el cómputo distrital ese mismo día para calmar la tensión social.",
            "opciones": [
                    "A) Se puede iniciar el cómputo el lunes si hay un acuerdo de las dos terceras partes del Consejo Distrital.",
                    "B) Es ilegal; los Consejos Distritales celebrarán sesión a partir de las 8:00 horas del miércoles siguiente al día de la jornada electoral para hacer el cómputo.",
                    "C) Es válido iniciar los trabajos preparatorios de cómputo, pero las constancias se entregan hasta el domingo.",
                    "D) Debe esperarse al martes a las 10:00 horas, una vez que el PREP cierre operaciones formalmente."
            ],
            "respuesta_correcta": "B) Es ilegal; los Consejos Distritales celebrarán sesión a partir de las 8:00 horas del miércoles siguiente al día de la jornada electoral para hacer el cómputo.",
            "justificacion_juridica": "Artículo 311, numeral 1 de la LGIPE: \"Los consejos distritales celebrarán sesión a partir de las 8:00 horas del miércoles siguiente al día de la jornada electoral, para hacer el cómputo de cada una de las elecciones\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "Los cómputos distritales tienen un inicio inamovible fijado por ley: el miércoles siguiente al día de la elección a las 8:00 horas."
    },
    {
            "id": 73,
            "eje": "LGIPE",
            "tema": "Recuento Total Distrital - Causal del 1%",
            "pregunta": "Finalizado el cómputo distrital de diputados, la diferencia entre el primer y segundo lugar es del 0.8%. El representante del partido en segundo lugar no solicita el recuento total. El Presidente del Consejo ordena de oficio recontar todos los paquetes.",
            "opciones": [
                    "A) Es correcto; el recuento total procede de oficio siempre que la diferencia sea igual o menor a 1%.",
                    "B) Es incorrecto; el recuento total por diferencia del 1% solo procede cuando existe petición expresa del representante del partido que postuló al segundo lugar.",
                    "C) Es incorrecto; el recuento por diferencia de 1% aplica solo si el número de votos nulos es mayor a la diferencia entre los punteros.",
                    "D) Es correcto, pero requiere la autorización previa y por escrito de la Junta Local Ejecutiva."
            ],
            "respuesta_correcta": "B) Es incorrecto; el recuento total por diferencia del 1% solo procede cuando existe petición expresa del representante del partido que postuló al segundo lugar.",
            "justificacion_juridica": "Artículo 311, numeral 2 de la LGIPE: \"Si al término del cómputo se establece que la diferencia entre el candidato presuntamente ganador y el ubicado en segundo lugar es igual o menor a un punto porcentual, y existe la petición expresa del representante del partido que postuló al segundo lugar, el consejo distrital deberá proceder a realizar el recuento de votos en la totalidad de las casillas\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "El recuento total por diferencia menor al 1% no es de oficio; es a petición expresa de parte (el segundo lugar)."
    },
    {
            "id": 74,
            "eje": "LGIPE",
            "tema": "Propaganda en Equipamiento Urbano",
            "pregunta": "Un candidato a Senador ordena colocar lonas en los postes de semáforos y puentes peatonales de un distrito, argumentando que dichos elementos no dañan el pavimento ni obstruyen la visibilidad.",
            "opciones": [
                    "A) Está permitido siempre que utilicen materiales biodegradables y no tapen las señales de tráfico.",
                    "B) Está prohibido colgar, fijar o pintar propaganda electoral en elementos del equipamiento urbano.",
                    "C) Está permitido bajo licencia del Ayuntamiento correspondiente y el pago de derechos.",
                    "D) Solo se prohíbe en puentes vehiculares, siendo los puentes peatonales espacios de libre expresión."
            ],
            "respuesta_correcta": "B) Está prohibido colgar, fijar o pintar propaganda electoral en elementos del equipamiento urbano.",
            "justificacion_juridica": "Artículo 250, numeral 1, inciso a) de la LGIPE: \"No podrá colgarse, fijarse o pintarse en elementos del equipamiento urbano, carretero o ferroviario, ni en accidentes geográficos...\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La prohibición de colocar propaganda en equipamiento urbano (postes, semáforos, puentes) es categórica en la legislación electoral federal."
    },
    {
            "id": 75,
            "eje": "LGIPE",
            "tema": "Sustitución de Candidatos por Renuncia",
            "pregunta": "Faltando 25 días para la elección, el candidato propietario a Diputado Federal renuncia por motivos personales. El partido solicita de inmediato al INE su sustitución en las boletas electorales.",
            "opciones": [
                    "A) Se autoriza la sustitución en las boletas porque la solicitud se hace antes de los 15 días previos a la jornada.",
                    "B) El partido puede sustituir al candidato, pero no se imprimirán nuevas boletas porque no se solicitaron dentro del plazo aplicable, y los votos contarán para el sustituto.",
                    "C) La renuncia no procede faltando menos de 30 días, por lo que el suplente asume la candidatura y su nombre se imprime en las boletas.",
                    "D) La renuncia debe ser ratificada ante notario público o la Junta Distrital, y el Consejo General cancelará el registro sin derecho a sustitución."
            ],
            "respuesta_correcta": "B) El partido puede sustituir al candidato, pero no se imprimirán nuevas boletas porque no se solicitaron dentro del plazo aplicable, y los votos contarán para el sustituto.",
            "justificacion_juridica": "Artículo 241, numeral 1 de la LGIPE: \"Para la sustitución de candidatos, los partidos políticos y coaliciones lo solicitarán por escrito al Consejo General...\". Artículo 267: \"No habrá modificación a las boletas en caso de cancelación del registro o sustitución de uno o más candidatos, si éstas ya estuvieran impresas... En todo caso, los votos contarán para los partidos políticos y los candidatos que estuviesen legalmente registrados...\". (Nota: Las renuncias sólo proceden para sustitución si se presentan antes de los 20 días anteriores a la elección según Art. 241.1.b, pero la boleta no se cambia)",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Dentro de los 20 días anteriores a la elección, los partidos no pueden sustituir candidatos por renuncia (solo fallecimiento o inhabilitación); pero incluso si procediera en tiempo, las boletas impresas no se reimprimen."
    },
    {
            "id": 76,
            "eje": "LGIPE",
            "tema": "Requisitos de Capacitador Asistente Electoral (CAE)",
            "pregunta": "La Junta Distrital evalúa los expedientes de aspirantes a CAE. Un aspirante obtuvo la calificación más alta, pero confiesa haber militado en un partido político hasta hace un año y medio. Su expediente es aprobado por el Vocal de Capacitación.",
            "opciones": [
                    "A) Es correcto, la prohibición de militancia aplica únicamente para el año inmediato en que se realiza la elección.",
                    "B) Es ilegal; la ley exige no militar en ningún partido político ni haber participado activamente en alguna campaña electoral en el último año.",
                    "C) Es ilegal, la ley prohíbe la contratación si ha militado en algún partido en los últimos 3 años.",
                    "D) Es correcto si el aspirante firma una renuncia formal a su militancia ante la Junta Distrital y el OPLE."
            ],
            "respuesta_correcta": "B) Es ilegal; la ley exige no militar en ningún partido político ni haber participado activamente en alguna campaña electoral en el último año.",
            "justificacion_juridica": "Artículo 303, numeral 3, inciso g) de la LGIPE: \"No militar en ningún partido político, ni haber participado activamente en alguna campaña electoral en el último año\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "Para ser designado CAE o SE, el requisito de no militancia abarca el último año (12 meses) previo a su contratación."
    },
    {
            "id": 77,
            "eje": "LGIPE",
            "tema": "Resguardo de Credenciales para Votar",
            "pregunta": "Es 15 de marzo del año de la elección (después del cierre de campaña de actualización) y cientos de ciudadanos no han acudido a recoger su credencial. El Vocal del Registro Federal de Electores sugiere mantenerlas en los Módulos por si acuden más tarde.",
            "opciones": [
                    "A) Es correcto, las credenciales deben estar a disposición del ciudadano hasta el día previo a la jornada electoral.",
                    "B) Es ilegal; las credenciales que no sean extraídas por sus titulares deberán ser resguardadas en un lugar seguro y se pondrán a disposición hasta pasado el día de la elección.",
                    "C) Las credenciales no recogidas se anulan permanentemente y el ciudadano es dado de baja del Padrón Electoral.",
                    "D) Se entregan a los representantes de partido para que coadyuven en la localización y entrega a los ciudadanos."
            ],
            "respuesta_correcta": "B) Es ilegal; las credenciales que no sean extraídas por sus titulares deberán ser resguardadas en un lugar seguro y se pondrán a disposición hasta pasado el día de la elección.",
            "justificacion_juridica": "Artículo 136, numeral 6 de la LGIPE: \"Las credenciales para votar con fotografía que no sean extraídas por sus titulares en los plazos correspondientes, se resguardarán en el lugar que la Junta Local Ejecutiva acuerde... y se pondrán nuevamente a disposición... una vez concluida la jornada electoral\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "Toda credencial no recogida en el plazo de actualización debe resguardarse formalmente en bóveda o lugar seguro, imposibilitando su entrega durante el proceso electoral."
    },
    {
            "id": 78,
            "eje": "LGIPE",
            "tema": "Acreditación de Observadores Electorales",
            "pregunta": "Dos ciudadanas presentan su solicitud como observadoras electorales ante el Consejo Local en abril del año de la elección. El Vocal de Organización propone no acreditarlas porque omitieron incluir una fotografía tamaño infantil a color.",
            "opciones": [
                    "A) La propuesta es correcta; la falta de fotografía invalida el proceso de identificación oficial.",
                    "B) Es incorrecto negar el registro de inmediato; se debe requerir a las ciudadanas para que subsanen la omisión fotográfica.",
                    "C) Las solicitudes de observadores se presentan únicamente ante la Junta Distrital, por lo que presentarla en el Consejo Local ya era causal de improcedencia.",
                    "D) Los requisitos de ley para observadores son: solicitud, datos de identificación y escrito de no vínculos partidistas; la ley exige dos fotografías, por lo que el Consejo Local o Distrital debe requerir al ciudadano o facilitar la toma de la misma."
            ],
            "respuesta_correcta": "D) Los requisitos de ley para observadores son: solicitud, datos de identificación y escrito de no vínculos partidistas; la ley exige dos fotografías, por lo que el Consejo Local o Distrital debe requerir al ciudadano o facilitar la toma de la misma.",
            "justificacion_juridica": "Artículo 217, numeral 1, inciso d), fracción III de la LGIPE: (Requisitos) Escrito de solicitud, datos de identificación, manifestación de no ser militante y dos fotografías tamaño infantil. Si falta, debe haber requerimiento, pero el registro se aprueba por los consejos locales o distritales.",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La solicitud de observador electoral exige dos fotografías tamaño infantil; presentarla ante consejos locales o distritales es válido, y la omisión de un requisito debe prevenirse, no desecharse de plano."
    },
    {
            "id": 79,
            "eje": "LGIPE",
            "tema": "Representantes de Partido en Casilla - Número",
            "pregunta": "Un partido político nacional registra a tres representantes propietarios y tres suplentes ante una mesa directiva de casilla para la elección federal.",
            "opciones": [
                    "A) Es correcto, la ley permite hasta tres representantes por elección a nivel federal.",
                    "B) Es ilegal; los partidos políticos solo pueden acreditar a dos representantes propietarios y un suplente por cada casilla.",
                    "C) Es ilegal; la ley permite máximo a un representante propietario y un suplente en la mesa directiva de casilla cuando solo hay elección federal.",
                    "D) Es válido siempre y cuando se registren al menos 15 días antes ante el Consejo Distrital."
            ],
            "respuesta_correcta": "B) Es ilegal; los partidos políticos solo pueden acreditar a dos representantes propietarios y un suplente por cada casilla.",
            "justificacion_juridica": "Artículo 259, numeral 1 de la LGIPE: \"Los partidos políticos... tendrán derecho a nombrar dos representantes propietarios y un suplente, ante cada mesa directiva de casilla, y representantes generales propietarios\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La conformación máxima de representantes de casilla por partido es inamovible: 2 propietarios y 1 suplente para elección federal."
    },
    {
            "id": 80,
            "eje": "LGIPE",
            "tema": "Orden del Escrutinio y Cómputo",
            "pregunta": "En una casilla donde hubo elecciones para Presidente, Senadores y Diputados, el Presidente de la casilla ordena iniciar el escrutinio primero con las boletas de Diputados, ya que son más fáciles de clasificar.",
            "opciones": [
                    "A) Es correcto si hay consenso con los representantes de partido en la casilla.",
                    "B) Es ilegal; el escrutinio y cómputo de cada elección se debe hacer en un orden estricto: primero Presidente, luego Senadores, y al final Diputados.",
                    "C) Es ilegal; el orden normativo es Diputados, Senadores y Presidente, para asegurar de lo local a lo nacional.",
                    "D) Es una decisión discrecional del Secretario de la mesa directiva de casilla."
            ],
            "respuesta_correcta": "B) Es ilegal; el escrutinio y cómputo de cada elección se debe hacer en un orden estricto: primero Presidente, luego Senadores, y al final Diputados.",
            "justificacion_juridica": "Artículo 289, numeral 1 de la LGIPE: \"El escrutinio y cómputo de cada elección se realizará conforme a las reglas siguientes: a) Presidente de los Estados Unidos Mexicanos; b) Senadores, y c) Diputados\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "El orden del escrutinio en elecciones federales concurrentes es jerárquico descendente: Presidente, Senadores y Diputados, sin excepciones."
    },
    {
            "id": 81,
            "eje": "LGIPE",
            "tema": "Boletas Sobrantes en Casilla",
            "pregunta": "Concluido el horario de votación, el Secretario de la casilla toma las boletas que no fueron utilizadas por los electores y las introduce directamente a un sobre especial sin hacerles ninguna marca, argumentando que rayarlas ensucia el paquete.",
            "opciones": [
                    "A) El procedimiento es legal mientras se asiente el número de boletas sobrantes en el acta de escrutinio.",
                    "B) Es ilegal; el Secretario debe inutilizar las boletas sobrantes por medio de dos rayas diagonales con tinta antes de guardarlas.",
                    "C) Es ilegal; las boletas sobrantes deben romperse en dos partes y entregarse al CAE.",
                    "D) Es opcional; inutilizar las boletas es una recomendación del manual, no un mandato de la LGIPE."
            ],
            "respuesta_correcta": "B) Es ilegal; el Secretario debe inutilizar las boletas sobrantes por medio de dos rayas diagonales con tinta antes de guardarlas.",
            "justificacion_juridica": "Artículo 290, numeral 1, inciso a) de la LGIPE: \"El secretario de la mesa directiva de casilla contará las boletas sobrantes y las inutilizará por medio de dos rayas diagonales con tinta...\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "Las boletas sobrantes deben ser invariablemente canceladas con dos rayas diagonales de tinta por el Secretario de la casilla."
    },
    {
            "id": 82,
            "eje": "LGIPE",
            "tema": "Incidentes en Casilla - Firmas",
            "pregunta": "Ocurre un altercado en la fila de votación a las 11:00 am. El Secretario redacta el acta de incidentes, pero los representantes de los partidos políticos se niegan a firmarla argumentando que los hechos ocurrieron afuera, no adentro.",
            "opciones": [
                    "A) El acta pierde validez y debe anularse el folio.",
                    "B) El Presidente de la casilla debe obligar a los representantes a firmar, solicitando apoyo de la fuerza pública.",
                    "C) La falta de firma de los representantes no invalidará el acto, dejándose constancia de la negativa en el propio documento.",
                    "D) El acta de incidentes solo requiere la firma del Presidente y del ciudadano que provocó el altercado."
            ],
            "respuesta_correcta": "C) La falta de firma de los representantes no invalidará el acto, dejándose constancia de la negativa en el propio documento.",
            "justificacion_juridica": "Artículo 283, numeral 2 de la LGIPE: (Relacionado con la firma de actas en general por representantes) \"...la falta de firma de los representantes de los partidos políticos o, en su caso, de Candidatos Independientes no invalidará el acta, debiendo asentar tal circunstancia el secretario de la mesa directiva\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La negativa de firma de los representantes partidistas en actas de casilla no genera nulidad; únicamente obliga al Secretario a asentar dicha negativa."
    },
    {
            "id": 83,
            "eje": "LGIPE",
            "tema": "Causas de Fuerza Mayor - No Instalación de Casilla",
            "pregunta": "A las 10:30 a.m. del día de la elección, el Consejo Distrital reporta que, debido a un bloqueo carretero por manifestantes ajenos al proceso, es materialmente imposible que los funcionarios y el material lleguen a instalar la casilla 2450.",
            "opciones": [
                    "A) El Consejo Distrital tomará las medidas para que la casilla se instale en otro distrito colindante.",
                    "B) Se debe reportar a la Junta Local, quien declarará la elección del distrito como anulada preventivamente.",
                    "C) Los ciudadanos de esa sección pierden su derecho a votar y el incidente se turna a la FEPADE.",
                    "D) Se levanta el acta correspondiente por el Consejo Distrital indicando la causa justificada de no instalación."
            ],
            "respuesta_correcta": "D) Se levanta el acta correspondiente por el Consejo Distrital indicando la causa justificada de no instalación.",
            "justificacion_juridica": "Artículo 273, numeral 6 de la LGIPE: \"En caso de que no pudiera instalarse la casilla a las 11:00 horas, o en cualquier momento... el Consejo Distrital tomará las medidas... En su caso, el Consejo Distrital dejará constancia en actas de las causas de no instalación\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Ante la imposibilidad material de instalar una casilla por causas comprobadas de fuerza mayor, el Consejo Distrital solo puede certificar el hecho en acta; no anula de oficio la elección ni improvisa casillas fuera del territorio."
    },
    {
            "id": 84,
            "eje": "LGIPE",
            "tema": "Listas Nominales Definitivas",
            "pregunta": "El representante del partido \"Equidad\" ante el Consejo Distrital solicita al Vocal del Registro Federal de Electores que elimine a 10 ciudadanos de la Lista Nominal definitiva, argumentando que tiene pruebas de que ya fallecieron.",
            "opciones": [
                    "A) El Vocal debe proceder a la baja de inmediato para evitar usurpación de identidad en la jornada.",
                    "B) Las listas nominales definitivas son inalterables en ese punto del proceso electoral; la observación de fallecimiento debió realizarse en el plazo de exhibición de listas preliminares.",
                    "C) El Vocal debe entregar una fe de erratas al Presidente de casilla para que impida votar a esos 10 ciudadanos.",
                    "D) La depuración por defunción solo procede si el partido entrega las actas de defunción originales el día de la jornada electoral."
            ],
            "respuesta_correcta": "B) Las listas nominales definitivas son inalterables en ese punto del proceso electoral; la observación de fallecimiento debió realizarse en el plazo de exhibición de listas preliminares.",
            "justificacion_juridica": "Artículo 152, numeral 1 de la LGIPE: \"Aprobado el padrón electoral en los términos del artículo 149 de esta Ley y las listas nominales de electores... no podrán modificarse sino en virtud de resoluciones del Tribunal Electoral\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "Una vez declaradas definitivas, las Listas Nominales son inalterables administrativamente, salvo resolución jurisdiccional o trámite previsto en plazos."
    },
    {
            "id": 85,
            "eje": "LGIPE",
            "tema": "Votación de Representantes de Partido",
            "pregunta": "El día de la jornada, un representante de partido acreditado ante la casilla 300 Básica exige votar en ella, a pesar de que su domicilio y sección corresponden al distrito electoral contiguo en el mismo municipio.",
            "opciones": [
                    "A) Se le permite votar para todas las elecciones federales, inscribiendo su nombre al final de la Lista Nominal de esa casilla.",
                    "B) Se le niega el voto, ya que los representantes de partido solo pueden votar si pertenecen a la sección electoral de la casilla o, como excepción especial, si pertenecen al mismo distrito.",
                    "C) Se le permite votar únicamente para Presidente de la República y Senadores, ya que su sección pertenece a otro Distrito electoral.",
                    "D) El Presidente de casilla debe llamar al INE para darlo de alta en el SIJE como voto extraterritorial."
            ],
            "respuesta_correcta": "C) Se le permite votar únicamente para Presidente de la República y Senadores, ya que su sección pertenece a otro Distrito electoral.",
            "justificacion_juridica": "Artículo 279, numeral 5 de la LGIPE: \"Los representantes de los partidos políticos... podrán ejercer su derecho de voto en la casilla en la que estén acreditados... Si el representante está acreditado fuera de su distrito, sólo podrá votar por Presidente y Senadores o Gobernador\". (Nota: Si su credencial es de otro distrito, no vota por diputado de MR).",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Los representantes de partido que fungen en casillas fuera de su distrito originario sufren restricciones geográficas en su sufragio, no pudiendo votar para diputados de mayoría relativa."
    },
    {
            "id": 86,
            "eje": "LGIPE",
            "tema": "Debates Electorales",
            "pregunta": "El Consejo General del INE aprueba realizar un tercer debate obligatorio para los candidatos a la Presidencia de la República. El equipo de un candidato impugna alegando que la ley solo exige uno.",
            "opciones": [
                    "A) El equipo tiene razón; el INE solo tiene atribución legal para organizar un debate obligatorio.",
                    "B) El equipo se equivoca; el Consejo General organizará dos debates obligatorios entre todos los candidatos a la Presidencia de la República.",
                    "C) El equipo tiene razón; la realización de debates es enteramente voluntaria y no puede obligarse bajo ninguna circunstancia.",
                    "D) El equipo se equivoca; la ley exige mínimo cuatro debates presidenciales transmitidos en cadena nacional."
            ],
            "respuesta_correcta": "B) El equipo se equivoca; el Consejo General organizará dos debates obligatorios entre todos los candidatos a la Presidencia de la República.",
            "justificacion_juridica": "Artículo 218, numeral 1 de la LGIPE: \"El Consejo General organizará dos debates obligatorios entre todos los candidatos a la Presidencia de la República...\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "La LGIPE impone la organización ineludible de exactamente dos debates presidenciales obligatorios por parte del Consejo General."
    },
    {
            "id": 87,
            "eje": "LGIPE",
            "tema": "Votación sin Credencial para Votar",
            "pregunta": "Un ciudadano se presenta a la casilla a votar. Su nombre aparece en la Lista Nominal, pero no lleva su Credencial para Votar. Presenta un pasaporte vigente y una carta de la Junta Distrital certificando que sufrió un robo con violencia la noche anterior.",
            "opciones": [
                    "A) El Presidente de casilla debe permitir el voto bajo la causal de excepción por caso fortuito, reteniendo copia del pasaporte.",
                    "B) Se permite el voto porque aparece en la Lista Nominal y tiene identificación oficial vigente con fotografía.",
                    "C) Se le prohíbe sufragar; ningún ciudadano podrá votar sin exhibir su Credencial para Votar, salvo que presente copia certificada de una resolución del Tribunal Electoral.",
                    "D) Se le permite votar únicamente si los representantes de todos los partidos firman de conformidad en el acta de incidentes."
            ],
            "respuesta_correcta": "C) Se le prohíbe sufragar; ningún ciudadano podrá votar sin exhibir su Credencial para Votar, salvo que presente copia certificada de una resolución del Tribunal Electoral.",
            "justificacion_juridica": "Artículo 278, numeral 1 de la LGIPE: \"Los electores votarán en el orden en que se presenten ante la mesa directiva de casilla, debiendo mostrar su credencial para votar con fotografía o, en su caso, la resolución del Tribunal Electoral...\". Numeral 2: \"Los presidentes de casilla permitirán emitir su voto a aquellos ciudadanos que... presenten resolución favorable del Tribunal\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La Credencial para Votar es indispensable e insustituible por otras identificaciones oficiales (pasaporte, licencia); la única excepción válida es la copia certificada de una resolución jurisdiccional."
    },
    {
            "id": 88,
            "eje": "LGIPE",
            "tema": "Duración de las Campañas Electorales",
            "pregunta": "En un año donde solo se renueva la Cámara de Diputados, el Consejo General estipula que las campañas duren 90 días para que los candidatos a diputados tengan mayor exposición mediática.",
            "opciones": [
                    "A) Es correcto, la ley establece un mínimo de 90 días para cualquier campaña federal.",
                    "B) Es ilegal; las campañas electorales para diputados, cuando solamente se elige la Cámara de Diputados, tendrán una duración de 60 días.",
                    "C) Es ilegal; las campañas intermedias deben durar exactamente 45 días.",
                    "D) Es correcto siempre que los partidos políticos y el INE lo acuerden unánimemente en sesión."
            ],
            "respuesta_correcta": "B) Es ilegal; las campañas electorales para diputados, cuando solamente se elige la Cámara de Diputados, tendrán una duración de 60 días.",
            "justificacion_juridica": "Artículo 251, numeral 2 de la LGIPE: \"Las campañas electorales para diputados, en el año en que solamente se renueve la Cámara respectiva, tendrán una duración de sesenta días\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "El marco normativo es estricto en la duración de campañas: 90 días para elecciones con Presidente y 60 días para elecciones intermedias (sólo Diputados)."
    },
    {
            "id": 89,
            "eje": "LGIPE",
            "tema": "Destrucción de Credenciales Devueltas",
            "pregunta": "El Módulo de Atención Ciudadana reporta que ha acumulado 1,000 credenciales de formatos antiguos devueltas por los ciudadanos al recibir la nueva. El responsable del módulo decide triturarlas in situ con una máquina de oficina para liberar espacio.",
            "opciones": [
                    "A) Es correcto, porque el módulo tiene la obligación de resguardar el espacio y evitar el robo de formatos obsoletos.",
                    "B) Es ilegal; las credenciales devueltas por canje deben ser inutilizadas de inmediato, pero su destrucción y lectura final procede bajo el control de las comisiones distritales o locales de vigilancia.",
                    "C) Es ilegal; los formatos antiguos deben ser donados a las OPLEs para simulacros electorales.",
                    "D) Es legal siempre que envíe una memoria fotográfica de la destrucción al Vocal del RFE."
            ],
            "respuesta_correcta": "B) Es ilegal; las credenciales devueltas por canje deben ser inutilizadas de inmediato, pero su destrucción y lectura final procede bajo el control de las comisiones distritales o locales de vigilancia.",
            "justificacion_juridica": "Artículo 155, numeral 1 de la LGIPE: \"...El Instituto implementará mecanismos que permitan que aquellas Credenciales para Votar devueltas por los ciudadanos... sean inutilizadas en ese momento para evitar su mal uso. Su destrucción se realizará bajo el procedimiento que al efecto apruebe el Instituto, garantizando... lectura y verificación en presencia de las comisiones de vigilancia\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La destrucción del material registral (credenciales canjeadas) no es unilateral del módulo, requiere un protocolo formal auditado por las comisiones de vigilancia de los partidos."
    },
    {
            "id": 90,
            "eje": "LGIPE",
            "tema": "Fuerza Pública en la Casilla",
            "pregunta": "Un convoy de la policía estatal armada entra sin permiso a la casilla para \"revisar que todo esté en orden\". El Presidente de la casilla les exige retirarse.",
            "opciones": [
                    "A) El Presidente comete un delito porque la fuerza pública tiene libre tránsito el día de la jornada.",
                    "B) El Presidente actúa correctamente; ninguna autoridad ni fuerza armada puede entrar a la casilla sin solicitud expresa y justificada del Presidente de la mesa directiva.",
                    "C) El convoy solo puede entrar si es acompañado por un notario público.",
                    "D) La policía debe ser admitida solo si los representantes de partido presentan sospechas de fraude."
            ],
            "respuesta_correcta": "B) El Presidente actúa correctamente; ninguna autoridad ni fuerza armada puede entrar a la casilla sin solicitud expresa y justificada del Presidente de la mesa directiva.",
            "justificacion_juridica": "Artículo 281, numeral 1 de la LGIPE: \"El presidente de la mesa directiva de casilla podrá solicitar, en todo tiempo, el auxilio de las fuerzas de seguridad pública a fin de preservar el orden en la casilla y los alrededores...\". Numeral 3: \"...ninguna autoridad armada podrá acercarse a la casilla, salvo que el presidente... lo solicite\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "La inviolabilidad de la casilla está protegida por ley: ninguna corporación armada puede apersonarse sin la solicitud explícita del Presidente de la mesa directiva."
    },
    {
            "id": 91,
            "eje": "LGIPE",
            "tema": "Publicación de Encuestas Electorales - Veda",
            "pregunta": "Un periódico local publica una encuesta de salida el viernes previo al domingo de la jornada electoral, afirmando que su metodología es 100% científica y está registrada ante el INE.",
            "opciones": [
                    "A) La publicación es válida porque los resultados científicos tienen fuero periodístico.",
                    "B) La publicación es ilegal; durante los tres días previos a la elección y hasta el cierre de las casillas, queda estrictamente prohibido publicar resultados de encuestas o sondeos de preferencias.",
                    "C) La publicación es ilegal porque las encuestas de salida solo pueden publicarse a partir de las 12:00 del mediodía del domingo de la elección.",
                    "D) Es legal si el periódico omite los logotipos de los partidos políticos y usa seudónimos."
            ],
            "respuesta_correcta": "B) La publicación es ilegal; durante los tres días previos a la elección y hasta el cierre de las casillas, queda estrictamente prohibido publicar resultados de encuestas o sondeos de preferencias.",
            "justificacion_juridica": "Artículo 213, numeral 2 de la LGIPE: \"Durante los tres días previos a la elección y hasta la hora del cierre de las casillas, queda estrictamente prohibido publicar, difundir o dar a conocer por cualquier medio de comunicación, los resultados de las encuestas o sondeos de opinión...\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "Los tres días de veda electoral imponen un silencio absoluto sobre tendencias demoscópicas (encuestas o sondeos) en cualquier medio de difusión."
    },
    {
            "id": 92,
            "eje": "LGIPE",
            "tema": "Procedimiento Especial Sancionador - Remisión al TEPJF",
            "pregunta": "La Junta Distrital recibe una queja por ubicación de propaganda calumniosa en radio. Tras desahogar la audiencia de pruebas y alegatos, el Vocal Ejecutivo decide archivar el expediente al no encontrar dolo.",
            "opciones": [
                    "A) Es correcto; el Vocal Ejecutivo actúa como juez de primera instancia en el distrito.",
                    "B) Es ilegal; el Instituto solo investiga e integra el expediente del Procedimiento Especial Sancionador, y una vez celebrada la audiencia, debe remitirlo de inmediato a la Sala Regional Especializada del TEPJF para su resolución.",
                    "C) Es ilegal porque el archivo del expediente debe ser avalado por el Consejo General del INE.",
                    "D) Es legal si el quejoso se desiste de la denuncia antes de la clausura de la audiencia."
            ],
            "respuesta_correcta": "B) Es ilegal; el Instituto solo investiga e integra el expediente del Procedimiento Especial Sancionador, y una vez celebrada la audiencia, debe remitirlo de inmediato a la Sala Regional Especializada del TEPJF para su resolución.",
            "justificacion_juridica": "Artículo 473, numeral 1 de la LGIPE: \"Celebrada la audiencia, la Unidad Técnica de lo Contencioso Electoral de la Secretaría Ejecutiva o el vocal respectivo de la junta... deberá turnar de inmediato el expediente completo... a la Sala Regional Especializada del Tribunal Electoral\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "En el Procedimiento Especial Sancionador, el INE (central o desconcentrado) es únicamente instructor; la resolución del fondo pertenece constitucionalmente al Tribunal Electoral (TEPJF)."
    },
    {
            "id": 93,
            "eje": "LGIPE",
            "tema": "Nombramiento de Consejeros Distritales",
            "pregunta": "En noviembre del año anterior a la elección, el Consejo Local designa a los Consejeros Electorales Distritales para dos procesos electorales. Uno de los designados resultó ser Secretario del Ayuntamiento local apenas 6 meses antes.",
            "opciones": [
                    "A) La designación es válida porque el Secretario del Ayuntamiento es un cargo administrativo, no de elección popular.",
                    "B) La designación es inválida; para ser Consejero Distrital se requiere no haber sido funcionario público de primer nivel en los últimos cinco años.",
                    "C) La designación es inválida; uno de los requisitos es no tener mando superior o ser secretario de nivel municipal, estatal o federal, en el año anterior a la designación.",
                    "D) Es válido siempre y cuando el ciudadano solicite una dispensa firmada por el Gobernador del Estado."
            ],
            "respuesta_correcta": "C) La designación es inválida; uno de los requisitos es no tener mando superior o ser secretario de nivel municipal, estatal o federal, en el año anterior a la designación.",
            "justificacion_juridica": "Artículo 76, numeral 3 en relación con el 66 de la LGIPE: \"Para ser consejero electoral distrital se deberán reunir los mismos requisitos que para ser consejero local\". Art 66, numeral 1, inciso i): \"No ser ni haber sido... Secretario de Gobierno de los ayuntamientos... durante el año previo al día de su designación\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La imparcialidad del Consejo se blinda impidiendo la designación de altos funcionarios gubernamentales (ej. Secretarios de Ayuntamiento) si no se han separado un año antes de la designación."
    },
    {
            "id": 94,
            "eje": "LGIPE",
            "tema": "Casillas Extraordinarias",
            "pregunta": "En una sección electoral extensa, la cabecera seccional está separada por un río caudaloso de un asentamiento humano con 400 electores. La Junta Distrital propone instalar ahí una casilla adicional para garantizar el derecho al voto.",
            "opciones": [
                    "A) Se debe instalar una casilla contigua en el asentamiento humano.",
                    "B) Se debe instalar una casilla extraordinaria, al darse condiciones geográficas que dificultan el acceso a los electores para emitir su voto.",
                    "C) Se debe enviar una urna móvil (casilla itinerante) escoltada por el CAE a ese asentamiento.",
                    "D) No se hace nada, los electores deben usar sus propios medios para cruzar el río o no votar."
            ],
            "respuesta_correcta": "B) Se debe instalar una casilla extraordinaria, al darse condiciones geográficas que dificultan el acceso a los electores para emitir su voto.",
            "justificacion_juridica": "Artículo 253, numeral 3 de la LGIPE: \"Cuando las condiciones geográficas de infraestructura o socioculturales de una sección hagan difícil el acceso... podrá acordarse la instalación de varias casillas extraordinarias en lugares que ofrezcan fácil acceso a los electores\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La casilla extraordinaria es la figura legal diseñada específicamente para vencer barreras geográficas, socioculturales o de infraestructura dentro de una misma sección electoral."
    },
    {
            "id": 95,
            "eje": "LGIPE",
            "tema": "Atribuciones de la Presidencia del Consejo Distrital",
            "pregunta": "Durante una sesión conflictiva del Consejo Distrital, los representantes de partido impiden sistemáticamente el uso de la voz a los Consejeros Ciudadanos y bloquean la puerta del salón. El Presidente decide ordenar a la fuerza pública el desalojo de los representantes.",
            "opciones": [
                    "A) Es ilegal; el Presidente debe someter a votación del pleno cualquier solicitud de uso de la fuerza pública.",
                    "B) Es ilegal; el Presidente carece de mando de fuerza pública y debe suspender la sesión hasta que el INE central negocie con los partidos.",
                    "C) Es legal; el Presidente tiene la atribución exclusiva de proveer lo necesario para garantizar el orden en el local del Consejo y solicitar la fuerza pública si es requerido.",
                    "D) Es legal solo si interviene previamente un Agente del Ministerio Público en materia electoral."
            ],
            "respuesta_correcta": "C) Es legal; el Presidente tiene la atribución exclusiva de proveer lo necesario para garantizar el orden en el local del Consejo y solicitar la fuerza pública si es requerido.",
            "justificacion_juridica": "Artículo 78, numeral 1, inciso c) de la LGIPE: \"Proveer lo necesario para que se guarden el orden y la compostura en el local de la junta, y en el en que se celebren las sesiones del Consejo, en su caso, solicitar el auxilio de la fuerza pública\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "El Presidente del Consejo Distrital ostenta la facultad unipersonal e inmediata de garantizar el orden del recinto, pudiendo requerir a la fuerza pública sin necesidad de consulta plenaria."
    },

    # --- BLOQUE NUEVO: LGPP (10 casos) ---
    {
            "id": 96,
            "eje": "LGPP",
            "tema": "Constitución de Partidos - Asambleas Distritales",
            "pregunta": "Durante la asamblea para la constitución de un nuevo partido en una Junta Distrital, se registran 305 afiliados válidos. La representación del partido exige la expedición de la certificación al superar la base constitucional de 300 ciudadanos. Sin embargo, el padrón electoral verificado de ese distrito es de 135,000 electores.",
            "opciones": [
                    "A) La asamblea es válida porque 300 ciudadanos es el umbral único indispensable a nivel distrital.",
                    "B) La asamblea es inválida, ya que aunque se superan los 300 ciudadanos, no se cumple con el mínimo del 0.26% del padrón electoral distrital (351 ciudadanos).",
                    "C) La asamblea se declara en reserva y se otorga un plazo de 10 días para que el partido acredite los 46 ciudadanos faltantes mediante asambleas supletorias.",
                    "D) La asamblea es válida y el Vocal Ejecutivo debe expedir la constancia, pero la Junta de General Ejecutiva realizará un descuento proporcional en el cómputo final."
            ],
            "respuesta_correcta": "B) La asamblea es inválida, ya que aunque se superan los 300 ciudadanos, no se cumple con el mínimo del 0.26% del padrón electoral distrital (351 ciudadanos).",
            "justificacion_juridica": "Artículo 13, numeral 1, inciso a) de la LGPP: \"Que en la asamblea se cuente con la asistencia de cuando menos 300 afiliados, que no podrán ser menores al 0.26% del padrón electoral del distrito...\"",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Para que la asamblea distrital sea válida, se requiere cumplir concurrentemente con el mínimo absoluto (300) y el umbral relativo (0.26% del padrón distrital)."
    },
    {
            "id": 97,
            "eje": "LGPP",
            "tema": "Doble Afiliación en Partidos Políticos",
            "pregunta": "En los trabajos de verificación en sede distrital, la Vocalía del Registro Federal de Electores detecta que un ciudadano aparece en las listas de afiliados de un partido político ya con registro y, simultáneamente, en el padrón de una organización en vías de constitución. El ciudadano no ha emitido ninguna renuncia formal.",
            "opciones": [
                    "A) Se anula la afiliación en ambas organizaciones y se da de baja al ciudadano del proceso de constitución.",
                    "B) Prevalece la afiliación del partido que ya cuenta con registro nacional, desechando el registro de la organización en formación.",
                    "C) Prevalece la afiliación que resulte ser la más reciente, perdiendo efectos la inscripción anterior.",
                    "D) La autoridad electoral debe requerir al ciudadano mediante un citatorio para que manifieste su voluntad en un plazo de 3 días."
            ],
            "respuesta_correcta": "C) Prevalece la afiliación que resulte ser la más reciente, perdiendo efectos la inscripción anterior.",
            "justificacion_juridica": "Artículo 18, numeral 2 de la LGPP: \"En el caso de que un ciudadano aparezca en los padrones de afiliados de más de un partido político o de un partido político y una organización ciudadana, prevalecerá la más reciente, perdiendo efectos las anteriores.\"",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "En conflictos de doble afiliación, el criterio temporal de actuación es determinante: siempre prevalece el registro más reciente sin necesidad de desahogar audiencias."
    },
    {
            "id": 98,
            "eje": "LGPP",
            "tema": "Fiscalización - Informes de Precampaña",
            "pregunta": "Un aspirante a diputado federal concluye sus actividades de precampaña el día 10 de enero. Argumentando cuestiones logísticas y de acopio de facturas en una cabecera distrital alejada, su equipo financiero presenta el informe de gastos de precampaña ante el órgano competente el día 25 de enero.",
            "opciones": [
                    "A) El informe fue presentado en tiempo, ya que cuenta con 30 días posteriores al término de la precampaña.",
                    "B) El informe es extemporáneo, puesto que el plazo límite establecido por la normativa es dentro de los 10 días siguientes a la conclusión de las precampañas.",
                    "C) Es válido siempre y cuando se presente al menos 15 días antes de la sesión de registro de candidaturas de la Junta Distrital.",
                    "D) El informe es extemporáneo por 5 días, pero la Comisión de Fiscalización solo aplicará una multa atenuada si no excedió los topes de gastos."
            ],
            "respuesta_correcta": "B) El informe es extemporáneo, puesto que el plazo límite establecido por la normativa es dentro de los 10 días siguientes a la conclusión de las precampañas.",
            "justificacion_juridica": "Artículo 79, numeral 1, inciso a), fracción III de la LGPP: \"Los informes de precampaña... deberán ser presentados a más tardar dentro de los 10 días siguientes al de la conclusión de las precampañas.\"",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "El plazo de 10 días para la presentación de informes de precampaña es fatal, no susceptible de prórrogas logísticas."
    },
    {
            "id": 99,
            "eje": "LGPP",
            "tema": "Límites de Financiamiento Privado",
            "pregunta": "Durante el proceso electoral, el comité distrital de un partido recibe la donación de un simpatizante por un monto equivalente al 1.5% del tope de gasto para la elección presidencial inmediata anterior. El partido justifica que al ser una campaña federal en varios distritos, el monto global permite esta aportación.",
            "opciones": [
                    "A) La aportación es completamente legal, dado que el límite global para simpatizantes es del 20% del tope de gasto presidencial.",
                    "B) La aportación es ilegal, ya que el límite anual de aportaciones de simpatizantes, en lo individual, tiene como límite el 0.5% del tope de gasto para la elección presidencial inmediata anterior.",
                    "C) La aportación debe reclasificarse como auto-financiamiento para evitar la penalización por exceder el tope del 1% individual.",
                    "D) Se aprueba la aportación si es en especie, pero se rechaza si se trata de una transferencia en efectivo."
            ],
            "respuesta_correcta": "B) La aportación es ilegal, ya que el límite anual de aportaciones de simpatizantes, en lo individual, tiene como límite el 0.5% del tope de gasto para la elección presidencial inmediata anterior.",
            "justificacion_juridica": "Artículo 56, numeral 2, inciso d) de la LGPP: \"El límite anual de las aportaciones de simpatizantes, en lo individual, tendrá como límite el 0.5% del tope de gasto para la elección presidencial inmediata anterior.\"",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Independientemente del techo global del 20%, ninguna persona física o moral en su carácter de simpatizante puede aportar más del 0.5% individual."
    },
    {
            "id": 100,
            "eje": "LGPP",
            "tema": "Causales de Pérdida de Registro",
            "pregunta": "Concluidos los Cómputos Distritales de un proceso electoral federal ordinario, un Partido Político Nacional constata que obtuvo el 2.8% de la votación en la elección Presidencial, 2.9% en la elección de Senadores y 2.95% en la de Diputados. No obstante, en 15 elecciones locales concurrentes obtuvo más del 4%.",
            "opciones": [
                    "A) Conserva su registro al promediar más del 3% combinando los resultados de las elecciones federales y las elecciones concurrentes locales.",
                    "B) Pierde su registro nacional por no obtener por lo menos el 3% de la votación válida emitida en alguna de las elecciones federales ordinarias.",
                    "C) Mantiene su registro condicionado, asumiendo la figura de \"partido en prevención\" durante los siguientes tres años.",
                    "D) Conserva su registro nacional al alcanzar la votación mínima en la elección de Diputados si se restan los votos nulos y candidatos no registrados del padrón."
            ],
            "respuesta_correcta": "B) Pierde su registro nacional por no obtener por lo menos el 3% de la votación válida emitida en alguna de las elecciones federales ordinarias.",
            "justificacion_juridica": "Artículo 94, numeral 1, inciso b) de la LGPP: Son causas de pérdida de registro: \"No obtener en la elección ordinaria inmediata anterior, por lo menos el tres por ciento de la votación válida emitida en alguna de las elecciones para diputados, senadores o Presidente de los Estados Unidos Mexicanos.\"",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "El umbral del 3% de la votación válida emitida (VVE) debe lograrse en al menos una elección puramente federal; el éxito local no subsana la deficiencia federal para partidos nacionales."
    },
    {
            "id": 101,
            "eje": "LGPP",
            "tema": "Obligaciones de Financiamiento - Liderazgo de las Mujeres",
            "pregunta": "En su informe anual, un partido político comprueba que el equivalente al 3% de su financiamiento público se utilizó en el pago de pautas de redes sociales, inserciones en periódicos y propaganda impresa de sus candidatas mujeres durante el periodo exacto de las campañas electorales constitucionales.",
            "opciones": [
                    "A) La comprobación es válida porque se invirtió directamente en potenciar la imagen de mujeres en contiendas electorales.",
                    "B) La comprobación es inválida. El porcentaje destinado al liderazgo político de las mujeres debe provenir del financiamiento ordinario y erogarse en capacitación, promoción y desarrollo, no en gasto de campañas.",
                    "C) Es válido parcialmente; el Instituto contabilizará el 50% de estos gastos para el rubro de liderazgo y el otro 50% como gasto de campaña.",
                    "D) Es inválido porque el porcentaje legal destinado al liderazgo político de las mujeres debe ser del 5%, no del 3%."
            ],
            "respuesta_correcta": "B) La comprobación es inválida. El porcentaje destinado al liderazgo político de las mujeres debe provenir del financiamiento ordinario y erogarse en capacitación, promoción y desarrollo, no en gasto de campañas.",
            "justificacion_juridica": "Artículo 51, numeral 1, inciso a), fracción IV de la LGPP: \"Para la capacitación, promoción y el desarrollo del liderazgo político de las mujeres, cada partido político deberá destinar anualmente, el tres por ciento del financiamiento público ordinario.\"",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "El recurso destinado al liderazgo de las mujeres es una etiqueta inamovible del gasto ordinario, quedando prohibido su desvío hacia la promoción electoral de campaña."
    },
    {
            "id": 102,
            "eje": "LGPP",
            "tema": "Procedimiento de Liquidación y Prevención",
            "pregunta": "El Consejo General del INE ha determinado que un partido político nacional no alcanzó el umbral mínimo de votación. En consecuencia, entra en la fase de \"prevención\". El Vocal Ejecutivo de una de las entidades federativas con más bienes del partido propone designar inmediatamente a un auditor local para salvaguardar el patrimonio.",
            "opciones": [
                    "A) La designación procede para evitar el ocultamiento o dilapidación de bienes muebles e inmuebles del partido en esa entidad.",
                    "B) La designación es ilegal. El nombramiento del interventor responsable del control y vigilancia del patrimonio durante la prevención corresponde exclusivamente a la Comisión de Fiscalización.",
                    "C) Solo procede si el auditor local actúa bajo la coordinación y el visto bueno de la Contraloría Interna del propio partido político.",
                    "D) Es facultad de los Consejos Locales designar a los responsables patrimoniales en sus respectivas jurisdicciones."
            ],
            "respuesta_correcta": "B) La designación es ilegal. El nombramiento del interventor responsable del control y vigilancia del patrimonio durante la prevención corresponde exclusivamente a la Comisión de Fiscalización.",
            "justificacion_juridica": "Artículo 97, numeral 1, inciso a) de la LGPP: \"La Comisión de Fiscalización designará de inmediato a un interventor responsable del control y vigilancia directos del uso y destino de los recursos y bienes del partido...\"",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La fase de prevención y la designación de la intervención patrimonial recae como una atribución jerárquica y centralizada en la Comisión de Fiscalización del INE."
    },
    {
            "id": 103,
            "eje": "LGPP",
            "tema": "Justicia Intrapartidaria",
            "pregunta": "En plena etapa de selección de candidatos, un aspirante acude directamente al Tribunal Electoral del Poder Judicial de la Federación (y paralelamente presenta un escrito a la Junta Distrital) alegando que la dirigencia de su partido le negó el registro interno de forma arbitraria, saltándose los órganos de su propio instituto político para \"ahorrar tiempo\".",
            "opciones": [
                    "A) El TEPJF y la Junta Distrital deben atraer y resolver el asunto de manera expedita debido a la urgencia del proceso electoral.",
                    "B) Se debe desechar de plano, ya que es obligatorio que los militantes agoten primero los medios de justicia intrapartidaria que dictan los estatutos del partido antes de acudir al Tribunal.",
                    "C) El partido político será multado por la Junta Distrital y el candidato será registrado cautelarmente hasta que se resuelva el fondo.",
                    "D) El candidato pierde sus derechos políticos por intentar judicializar un proceso interno de autodeterminación partidaria."
            ],
            "respuesta_correcta": "B) Se debe desechar de plano, ya que es obligatorio que los militantes agoten primero los medios de justicia intrapartidaria que dictan los estatutos del partido antes de acudir al Tribunal.",
            "justificacion_juridica": "Artículo 43, numeral 1, inciso e) de la LGPP: Entre los requisitos de los estatutos está \"Establecer las instancias de resolución de conflictos internos... deberán agotar los medios partidistas de defensa... antes de acudir a las instancias jurisdiccionales electorales.\"",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "El principio de definitividad obliga a agotar sistemáticamente la justicia intrapartidaria (órgano colegiado del partido) antes de acceder a la justicia jurisdiccional electoral."
    },
    {
            "id": 104,
            "eje": "LGPP",
            "tema": "Financiamiento de Campaña - Fórmulas",
            "pregunta": "En un año donde solamente se renueva la Cámara de Diputados a nivel federal, el área de prerrogativas de un partido calcula su presupuesto para gastos de campaña. Solicitan que se les asigne un monto equivalente al 50% de su financiamiento público ordinario.",
            "opciones": [
                    "A) El cálculo es correcto; las prerrogativas de campaña siempre equivalen al 50% del financiamiento ordinario.",
                    "B) El cálculo es erróneo; en el año que se eligen solamente diputados federales, el monto para gastos de campaña equivale al 30% del financiamiento público ordinario.",
                    "C) El cálculo es incorrecto; deben recibir una bolsa que se distribuye conforme al número de electores por distrito de cada candidato.",
                    "D) El partido tiene derecho al 50% del ordinario más un bono de competitividad si son el partido mayoritario en la Cámara."
            ],
            "respuesta_correcta": "B) El cálculo es erróneo; en el año que se eligen solamente diputados federales, el monto para gastos de campaña equivale al 30% del financiamiento público ordinario.",
            "justificacion_juridica": "Artículo 51, numeral 1, inciso b), fracción II de la LGPP: \"En el año en que se elijan solamente diputados federales, el equivalente al treinta por ciento del financiamiento público que para el sostenimiento de sus actividades ordinarias permanentes le corresponda en ese año.\"",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La bolsa para gastos de campaña varía por el tipo de elección federal: 50% del gasto ordinario en años presidenciales y 30% en años de elección intermedia."
    },
    {
            "id": 105,
            "eje": "LGPP",
            "tema": "Coaliciones y Distribución de Votos",
            "pregunta": "Durante la sesión de escrutinio y cómputo del Consejo Distrital, los representantes de dos partidos que postularon al mismo candidato mediante la figura de Coalición exigen que los votos en los que el elector marcó los emblemas de ambos partidos aliados se distribuyan en un 50% para cada uno a fin de aumentar su votación nacional.",
            "opciones": [
                    "A) El Consejo Distrital debe acceder, ya que la legislación permite la transferencia equitativa de los votos marcados en más de un emblema coaligado.",
                    "B) Es improcedente; la ley prohíbe explícitamente a los partidos celebrar acuerdos para la distribución de votos. Cada partido registrará únicamente los votos cruzados en su propio emblema.",
                    "C) El Presidente del Consejo Distrital debe anular los votos que tengan múltiples marcas, aun cuando pertenezcan a la misma coalición.",
                    "D) Se autoriza la petición, pero los votos solo contarán para el candidato y no se reflejarán en las asignaciones de Representación Proporcional de los partidos."
            ],
            "respuesta_correcta": "B) Es improcedente; la ley prohíbe explícitamente a los partidos celebrar acuerdos para la distribución de votos. Cada partido registrará únicamente los votos cruzados en su propio emblema.",
            "justificacion_juridica": "Artículo 87, numeral 12 de la LGPP: \"Independientemente del tipo de elección, convenio y términos que en el mismo adopten los partidos coaligados, cada uno de ellos aparecerá con su propio emblema en la boleta electoral... Los votos se sumarán para el candidato de la coalición y contarán para cada uno de los partidos políticos para todos los efectos establecidos en esta Ley. En ningún caso se podrá transferir o distribuir votación mediante convenio de coalición.\"",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La figura de \"transferencia\" o \"distribución por convenio\" de votos en coaliciones está estrictamente prohibida; el voto vale para la representación de cada partido según la marcación individual del elector."
    },

    # --- BLOQUE NUEVO: LGSMIME (10 casos) ---
    {
            "id": 106,
            "eje": "LGSMIME",
            "tema": "Cómputo de Plazos durante Proceso Electoral",
            "pregunta": "Durante el mes de abril del año de la elección federal, la Junta Distrital notifica a un partido político una resolución a las 17:00 horas del día viernes. El representante legal presenta su Recurso de Revisión el día jueves de la semana siguiente a las 10:00 horas, argumentando que sábado y domingo son días inhábiles en la administración pública.",
            "opciones": [
                    "A) El recurso es presentado en tiempo, ya que por supletoriedad se aplica la Ley Federal de Procedimiento Administrativo que descuenta fines de semana.",
                    "B) El recurso es extemporáneo. Durante los procesos electorales todos los días y horas son hábiles, por lo que el plazo de 4 días venció el martes a las 24:00 horas.",
                    "C) El recurso es válido porque la Junta Distrital no laboró el fin de semana, interrumpiendo el cómputo del plazo legal.",
                    "D) El recurso se admite bajo protesta, y la Junta Local decidirá si aplica el criterio pro persona para justificar el retraso."
            ],
            "respuesta_correcta": "B) El recurso es extemporáneo. Durante los procesos electorales todos los días y horas son hábiles, por lo que el plazo de 4 días venció el martes a las 24:00 horas.",
            "justificacion_juridica": "Artículo 7, numeral 1 de la LGSMIME: \"Durante los procesos electorales todos los días y horas son hábiles. Los plazos se computarán de momento a momento y si están señalados por días, éstos se considerarán de veinticuatro horas\". En relación con el Art. 8 (plazo de 4 días).",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "En proceso electoral no existen días u horas inhábiles; el cómputo de los plazos es ininterrumpido y absoluto."
    },
    {
            "id": 107,
            "eje": "LGSMIME",
            "tema": "Efectos Suspensivos de los Medios de Impugnación",
            "pregunta": "Un partido político interpone un medio de impugnación contra el acuerdo del Consejo Distrital que aprueba la lista de ubicación de casillas. El partido exige al Vocal Ejecutivo que suspenda inmediatamente los trabajos preparatorios en esas ubicaciones hasta que el Tribunal resuelva.",
            "opciones": [
                    "A) El Vocal Ejecutivo debe conceder la suspensión provisional para evitar la consumación irreparable del acto.",
                    "B) Se debe suspender el acto únicamente si el partido deposita una fianza que garantice los posibles daños operativos al proceso electoral.",
                    "C) El acto no puede suspenderse. En ningún caso la interposición de los medios de impugnación en materia electoral produce efectos suspensivos.",
                    "D) El Consejo Distrital debe someter a votación la suspensión temporal del acuerdo impugnado."
            ],
            "respuesta_correcta": "C) El acto no puede suspenderse. En ningún caso la interposición de los medios de impugnación en materia electoral produce efectos suspensivos.",
            "justificacion_juridica": "Artículo 6, numeral 2 de la LGSMIME: \"En ningún caso la interposición de los medios de impugnación previstos en esta ley producirá efectos suspensivos sobre el acto o la resolución impugnado\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "El principio rector en el sistema de medios de impugnación electoral es la inexistencia de efectos suspensivos del acto reclamado."
    },
    {
            "id": 108,
            "eje": "LGSMIME",
            "tema": "Requisitos de la Demanda - Firma Autógrafa",
            "pregunta": "Faltando 10 minutos para que venza el plazo legal, el representante de un partido envía su escrito de demanda por correo electrónico institucional al Vocal Secretario de la Junta Distrital, indicando que presentará el original impreso con firma al día siguiente a primera hora.",
            "opciones": [
                    "A) El medio de impugnación se admite, dando por presentado el escrito en tiempo, previniendo al partido para que entregue el original en 24 horas.",
                    "B) El medio se desecha de plano. El envío por correo electrónico simple carece de firma autógrafa y la ley sanciona esta omisión con el desechamiento sin posibilidad de prevención.",
                    "C) El Vocal Secretario debe imprimir el correo, certificar la hora de recepción y dar trámite regular al medio de impugnación.",
                    "D) Se tiene por no interpuesto, a menos que el correo contenga la firma escaneada del representante legal."
            ],
            "respuesta_correcta": "B) El medio se desecha de plano. El envío por correo electrónico simple carece de firma autógrafa y la ley sanciona esta omisión con el desechamiento sin posibilidad de prevención.",
            "justificacion_juridica": "Artículo 9, numeral 1, inciso g) y numeral 3 de la LGSMIME: \"Hacer constar el nombre y la firma autógrafa del promovente... Cuando el medio de impugnación... incumpla cualquiera de los requisitos previstos por los incisos a) o g) del párrafo 1 de este artículo, se desechará de plano\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La ausencia de firma autógrafa original en el escrito de demanda al momento de su presentación genera el desechamiento de plano, sin mediar requerimiento previo."
    },
    {
            "id": 109,
            "eje": "LGSMIME",
            "tema": "Trámite de Medios - Publicidad y Terceros Interesados",
            "pregunta": "La Junta Distrital recibe un Recurso de Revisión un lunes a las 09:00 horas. El Vocal Secretario omite publicitarlo en los estrados argumentando que no afecta a terceros. Un candidato independiente se entera y se presenta el viernes a intentar comparecer como tercero interesado.",
            "opciones": [
                    "A) El Vocal actuó correctamente; la publicidad es optativa a juicio de la autoridad responsable.",
                    "B) El candidato independiente puede comparecer en cualquier momento antes de que se dicte resolución definitiva.",
                    "C) La autoridad responsable incurre en responsabilidad, pues debe hacer del conocimiento público la presentación mediante cédula en estrados durante un plazo de 72 horas para que comparezcan los terceros interesados.",
                    "D) El candidato no puede comparecer porque los terceros interesados solo existen en los Juicios de Inconformidad."
            ],
            "respuesta_correcta": "C) La autoridad responsable incurre en responsabilidad, pues debe hacer del conocimiento público la presentación mediante cédula en estrados durante un plazo de 72 horas para que comparezcan los terceros interesados.",
            "justificacion_juridica": "Artículo 17, numeral 1, inciso b) de la LGSMIME: \"La autoridad o el órgano partidista, según corresponda, que reciba un medio de impugnación... Deberá hacerlo del conocimiento público mediante cédula que durante un plazo de setenta y dos horas se fije en los estrados...\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La publicitación del medio de impugnación en estrados durante 72 horas es una obligación procesal ineludible de la autoridad receptora para salvaguardar el derecho de los terceros interesados."
    },
    {
            "id": 110,
            "eje": "LGSMIME",
            "tema": "Recurso de Revisión - Competencia de Resolución",
            "pregunta": "Durante la etapa de preparación de la elección, un partido impugna un acuerdo emitido por el Vocal Ejecutivo de la Junta Distrital 02. El partido interpone Recurso de Revisión y pide que lo resuelva inmediatamente la Sala Regional del Tribunal Electoral del Poder Judicial de la Federación.",
            "opciones": [
                    "A) Es procedente, el TEPJF es la única autoridad con competencia para anular actos de los Vocales Ejecutivos Distritales.",
                    "B) Es improcedente la petición de resolución por la Sala Regional. Durante el proceso electoral, en la etapa de preparación, los recursos de revisión contra actos de los órganos distritales son resueltos por la Junta Local Ejecutiva correspondiente.",
                    "C) El recurso debe ser resuelto por el propio Consejo Distrital en su próxima sesión ordinaria.",
                    "D) El recurso de revisión lo resuelve exclusivamente el Consejo General del INE en plenitud de jurisdicción."
            ],
            "respuesta_correcta": "B) Es improcedente la petición de resolución por la Sala Regional. Durante el proceso electoral, en la etapa de preparación, los recursos de revisión contra actos de los órganos distritales son resueltos por la Junta Local Ejecutiva correspondiente.",
            "justificacion_juridica": "Artículo 36, numeral 2 de la LGSMIME: \"Durante el proceso electoral, para la resolución de los recursos de revisión... Es competente para resolver los recursos de revisión interpuestos contra actos o resoluciones de los órganos distritales, la Junta Local Ejecutiva correspondiente\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La cadena impugnativa interna del INE determina que el Recurso de Revisión contra actos de órganos distritales lo resuelve su superior jerárquico inmediato: la Junta Local Ejecutiva."
    },
    {
            "id": 111,
            "eje": "LGSMIME",
            "tema": "Juicio de Inconformidad - Causales de Improcedencia y Oportunidad",
            "pregunta": "A las 18:30 horas del día de la Jornada Electoral, un partido político presenta ante el Consejo Distrital un Juicio de Inconformidad (JIN) solicitando la nulidad de la votación recibida en la casilla 1200 Básica, argumentando dolo en el cómputo por parte de los funcionarios de casilla.",
            "opciones": [
                    "A) La Junta Distrital debe admitirlo de inmediato para congelar el paquete electoral de dicha casilla.",
                    "B) El JIN es improcedente por prematuro. Este medio solo procede durante la etapa de resultados y declaraciones de validez, y la demanda debe presentarse dentro de los 4 días contados a partir del día siguiente de que concluya el cómputo distrital.",
                    "C) Es procedente tramitarlo como incidente en la casilla, y la autoridad responsable será el CAE asignado a la zona.",
                    "D) El partido debió interponer un Recurso de Apelación directamente ante la FEPADE."
            ],
            "respuesta_correcta": "B) El JIN es improcedente por prematuro. Este medio solo procede durante la etapa de resultados y declaraciones de validez, y la demanda debe presentarse dentro de los 4 días contados a partir del día siguiente de que concluya el cómputo distrital.",
            "justificacion_juridica": "Artículo 50, numeral 1 y Artículo 55, numeral 1, inciso b) de la LGSMIME: \"El juicio de inconformidad sólo procederá para impugnar las determinaciones de las autoridades electorales federales... en los términos del artículo 50... la demanda deberá presentarse dentro de los cuatro días contados a partir del día siguiente de que concluya la práctica de los cómputos distritales\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "El Juicio de Inconformidad (JIN) es inoperante durante la jornada electoral; su oportunidad procesal nace hasta el día siguiente en que concluyen formalmente los Cómputos Distritales."
    },
    {
            "id": 112,
            "eje": "LGSMIME",
            "tema": "Legitimación - Juicio para la Protección de los Derechos Político-Electorales (JDC)",
            "pregunta": "Un ciudadano se presenta a la Junta Distrital exigiendo promover un \"Recurso de Revisión\" porque el Módulo de Atención Ciudadana (MAC) le negó la expedición de su credencial para votar por haber realizado el trámite de forma extemporánea.",
            "opciones": [
                    "A) La Junta Distrital debe tramitar el Recurso de Revisión y turnarlo a la Junta Local.",
                    "B) La Junta debe reconducir el medio, ya que el ciudadano carece de legitimación para el Recurso de Revisión. El medio idóneo que puede promover el ciudadano por sí mismo y en forma individual para defender su derecho a votar es el Juicio para la Protección de los Derechos Político-Electorales (JDC).",
                    "C) El ciudadano debe afiliarse a un partido político para que éste presente el Recurso de Revisión a su nombre.",
                    "D) El escrito debe desecharse por notoriamente improcedente, al existir una imposibilidad material de imprimir la credencial."
            ],
            "respuesta_correcta": "B) La Junta debe reconducir el medio, ya que el ciudadano carece de legitimación para el Recurso de Revisión. El medio idóneo que puede promover el ciudadano por sí mismo y en forma individual para defender su derecho a votar es el Juicio para la Protección de los Derechos Político-Electorales (JDC).",
            "justificacion_juridica": "Artículo 79, numeral 1, inciso a) de la LGSMIME: \"El juicio para la protección de los derechos político-electorales, sólo procederá cuando el ciudadano por sí mismo y en forma individual, o a través de sus representantes legales, haga valer presuntas violaciones a sus derechos de votar y ser votado... Cuando habiendo cumplido con los requisitos y trámites... no obtenga oportunamente el documento que exija la ley electoral respectiva para ejercer el voto\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "Los ciudadanos no tienen legitimación para promover Recursos de Revisión; su vía jurisdiccional para defender el derecho a votar (ej. negativa de credencial) es el JDC."
    },
    {
            "id": 113,
            "eje": "LGSMIME",
            "tema": "Obligaciones de la Autoridad Responsable en el Trámite",
            "pregunta": "Al vencer el plazo de 72 horas de publicidad en estrados de un Recurso de Apelación interpuesto ante el Consejo Distrital, el Vocal Ejecutivo decide enviar inmediatamente el expediente a la Sala del TEPJF, pero omite anexar su Informe Circunstanciado argumentando carga de trabajo por el proceso electoral.",
            "opciones": [
                    "A) Es legal, el Informe Circunstanciado puede enviarse de manera posterior dentro de los siguientes 15 días.",
                    "B) Es ilegal; dentro de las 24 horas siguientes al vencimiento de las 72 horas, la autoridad responsable debe remitir el escrito original, el expediente completo y, obligatoriamente, el Informe Circunstanciado.",
                    "C) La Sala del TEPJF impondrá una multa al partido político por no exigir el Informe a la Junta Distrital.",
                    "D) El Informe Circunstanciado es un documento de cortesía institucional, su ausencia no afecta el proceso ni incumple la ley."
            ],
            "respuesta_correcta": "B) Es ilegal; dentro de las 24 horas siguientes al vencimiento de las 72 horas, la autoridad responsable debe remitir el escrito original, el expediente completo y, obligatoriamente, el Informe Circunstanciado.",
            "justificacion_juridica": "Artículo 18, numeral 1, inciso e) de la LGSMIME: \"Dentro de las veinticuatro horas siguientes al vencimiento del plazo a que se refiere el inciso b) del párrafo 1 del artículo anterior, la autoridad... deberá remitir... el informe circunstanciado\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "El Informe Circunstanciado no es optativo; es una obligación legal indelegable e ineludible que la autoridad responsable debe remitir al órgano resolutor junto con el expediente."
    },
    {
            "id": 114,
            "eje": "LGSMIME",
            "tema": "Causales de Desechamiento - Frivolidad y Agravios",
            "pregunta": "Un partido político interpone un recurso donde únicamente manifiesta \"El acuerdo de la Junta Distrital viola los artículos 1, 14 y 16 de la Constitución y esto daña a mi partido\", sin narrar un solo hecho concreto que generó la violación ni explicar la afectación jurídica material.",
            "opciones": [
                    "A) La autoridad resolutora debe suplir la deficiencia de la queja en su totalidad y construir los agravios a favor del partido.",
                    "B) Se previene al partido para que en 48 horas redacte detalladamente sus hechos y agravios.",
                    "C) El medio de impugnación se desecha de plano por no señalar hechos y agravios, constituyendo una demanda evidentemente frívola según la ley.",
                    "D) La Junta Distrital debe citar al representante partidista a una comparecencia oral para que explique verbalmente sus molestias."
            ],
            "respuesta_correcta": "C) El medio de impugnación se desecha de plano por no señalar hechos y agravios, constituyendo una demanda evidentemente frívola según la ley.",
            "justificacion_juridica": "Artículo 9, numeral 3 de la LGSMIME: \"Cuando el medio de impugnación no se formule por escrito ante la autoridad correspondiente, carezca de firma autógrafa... no señale hechos y agravios, o resulte evidentemente frívolo, se desecha de plano\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La ausencia total de hechos y formulación de agravios en la demanda electoral actualiza inmediatamente el desechamiento de plano por frivolidad procesal."
    },
    {
            "id": 115,
            "eje": "LGSMIME",
            "tema": "Notificaciones Personales y por Estrados",
            "pregunta": "Al interponer un Recurso de Revisión, un partido político de nueva creación no señala domicilio en su escrito de demanda para recibir notificaciones en la ciudad sede del Consejo Distrital. El Vocal Secretario se traslada a la capital del estado a notificarlo en sus oficinas estatales.",
            "opciones": [
                    "A) Es la actuación correcta para garantizar el derecho de audiencia e impartición de justicia.",
                    "B) Es incorrecto. Si el actor no señala domicilio en la ciudad sede de la autoridad competente, o el domicilio no resulta cierto, las notificaciones personales se harán por estrados.",
                    "C) La autoridad debe notificar por correo electrónico institucional de forma automática a la dirigencia nacional.",
                    "D) El recurso se desecha de plano inmediatamente por carecer de domicilio."
            ],
            "respuesta_correcta": "B) Es incorrecto. Si el actor no señala domicilio en la ciudad sede de la autoridad competente, o el domicilio no resulta cierto, las notificaciones personales se harán por estrados.",
            "justificacion_juridica": "Artículo 27, numeral 6 de la LGSMIME: \"Cuando los promoventes o comparecientes omitan señalar domicilio, éste no resulte cierto o se encuentre ubicado fuera de la ciudad en la que tenga su sede la autoridad que dicte las resoluciones... las notificaciones se practicarán por estrados\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La carga procesal de señalar un domicilio válido dentro de la ciudad sede de la autoridad recae en el promovente; su omisión se sanciona procesalmente practicando la notificación por estrados."
    },

    # --- BLOQUE NUEVO: DEMOCRACIA DIRECTA (TEORÍA) (10 casos) ---
    {
            "id": 116,
            "eje": "Democracia Directa (Teoría)",
            "tema": "Naturaleza de los Mecanismos de Participación",
            "pregunta": "Durante un curso de educación cívica impartido por la Vocalía de Capacitación, un ciudadano argumenta que al implementar el referéndum a nivel constitucional, el Estado adopta un modelo de \"Democracia Directa\" pura, sustituyendo la esencia del Congreso.",
            "opciones": [
                    "A) El ciudadano tiene razón; la introducción de consultas populares elimina de facto la naturaleza representativa del Estado moderno.",
                    "B) El ciudadano se equivoca; la teoría política clasifica estos mecanismos como instrumentos de \"democracia semidirecta\" al operar y complementar a un sistema predominantemente representativo.",
                    "C) El ciudadano se equivoca; el referéndum es un mecanismo de democracia indirecta que recae de manera exclusiva en las dirigencias de los partidos políticos.",
                    "D) El ciudadano tiene razón parcialmente, pero el modelo de democracia directa pura solo se activa si la participación ciudadana supera el 40% del padrón electoral."
            ],
            "respuesta_correcta": "B) El ciudadano se equivoca; la teoría política clasifica estos mecanismos como instrumentos de \"democracia semidirecta\" al operar y complementar a un sistema predominantemente representativo.",
            "justificacion_juridica": "Jean-François Prud'homme retoma a Maurice Duverger argumentando que el referéndum, la iniciativa popular y la revocación son más bien instrumentos de la \"democracia semidirecta\", dado que operan dentro de sistemas predominantemente representativos.",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "Los mecanismos de participación ciudadana modernos no sustituyen la representación institucional, sino que configuran un modelo \"semidirecto\" complementario."
    },
    {
            "id": 117,
            "eje": "Democracia Directa (Teoría)",
            "tema": "Distinción Conceptual: Plebiscito vs. Referéndum",
            "pregunta": "Un OPLE recibe dos solicitudes ciudadanas simultáneas: la primera exige someter a votación la aprobación de una nueva Ley de Aguas local emanada del Congreso; la segunda exige votar para decidir si un municipio limítrofe debe anexarse a su territorio por una cuestión de identidad y soberanía histórica.",
            "opciones": [
                    "A) Ambas son jurídicamente Iniciativas Populares, puesto que el elemento fundacional es la recolección previa de firmas ciudadanas.",
                    "B) La primera figura es un Plebiscito porque involucra legislación ordinaria, y la segunda es un Referéndum porque aborda divisiones territoriales.",
                    "C) La primera corresponde a un Referéndum (somete un acto de gobierno/ley a aprobación) y la segunda a un Plebiscito (decide sobre una propuesta que concierne intrínsecamente a la soberanía).",
                    "D) Ambas se tipifican exclusivamente como Consultas Populares Vinculantes, ya que la ciencia política moderna eliminó la distinción teórica entre ambas figuras."
            ],
            "respuesta_correcta": "C) La primera corresponde a un Referéndum (somete un acto de gobierno/ley a aprobación) y la segunda a un Plebiscito (decide sobre una propuesta que concierne intrínsecamente a la soberanía).",
            "justificacion_juridica": "El texto expone la distinción teórica: el referéndum consiste en la \"acción de someter algún acto importante de gobierno a la aprobación pública\" (frecuentemente textos normativos), mientras que el plebiscito \"sirve para que los ciudadanos decidan entre aceptar o rechazar una propuesta que concierne a la soberanía\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Teóricamente, el referéndum se asocia a la ratificación de textos normativos o actos de gobierno, mientras el plebiscito aborda cuestiones existenciales de soberanía o adhesión excepcional."
    },
    {
            "id": 118,
            "eje": "Democracia Directa (Teoría)",
            "tema": "Revocación de Mandato",
            "pregunta": "A la mitad del periodo constitucional de un gobernante, una coalición de ciudadanos acude ante la autoridad electoral con el umbral de firmas requerido para someter a votación ciudadana la continuidad o destitución del funcionario, argumentando pérdida de confianza e ineficacia administrativa.",
            "opciones": [
                    "A) Están ejerciendo un Referéndum Abrogatorio contra el nombramiento expedido por el Instituto Electoral.",
                    "B) Están ejerciendo una Iniciativa Popular focalizada para modificar transitoriamente el periodo constitucional del cargo en disputa.",
                    "C) Están ejerciendo una Revocación de Mandato, mecanismo conceptualizado como una variante invertida de la elección representativa para la remoción anticipada.",
                    "D) Están ejerciendo un Plebiscito Sancionador, figura diseñada en exclusiva para sancionar penalmente a los titulares del poder ejecutivo."
            ],
            "respuesta_correcta": "C) Están ejerciendo una Revocación de Mandato, mecanismo conceptualizado como una variante invertida de la elección representativa para la remoción anticipada.",
            "justificacion_juridica": "El Cuaderno de Divulgación define la revocación de mandato como una variante invertida de la elección de representantes: a partir de una petición popular, se somete a la aprobación de los votantes la permanencia en su cargo o la remoción de un representante electo antes del plazo determinado por la ley.",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La revocación de mandato es el único instrumento de la democracia semidirecta estructurado teóricamente como una elección invertida orientada a la destitución."
    },
    {
            "id": 119,
            "eje": "Democracia Directa (Teoría)",
            "tema": "Riesgos Estructurales de la Democracia Directa Pura",
            "pregunta": "En un debate organizado por el INE sobre gobernanza local, un panelista crítico de la democracia directa pura advierte sobre los peligros sistémicos de tomar las decisiones presupuestales de una macrópolis votando semanalmente a mano alzada en las plazas públicas, sin intermediación de los cabildos.",
            "opciones": [
                    "A) El panelista señala que la debilidad teórica principal es el elevado costo logístico de organizar e instalar asambleas territoriales de forma cotidiana.",
                    "B) El panelista advierte el riesgo inminente del asambleísmo: el peligro de que las decisiones respondan a la pasión, al espontaneísmo y carezcan de límites institucionales frente al poder de la mayoría.",
                    "C) El argumento del panelista es erróneo; la teoría política establece que la democracia directa pura es el único modelo que blinda y garantiza la protección de las minorías.",
                    "D) El riesgo principal advertido por la ciencia política es la infiltración inevitable de los partidos políticos en la logística de las asambleas vecinales."
            ],
            "respuesta_correcta": "B) El panelista advierte el riesgo inminente del asambleísmo: el peligro de que las decisiones respondan a la pasión, al espontaneísmo y carezcan de límites institucionales frente al poder de la mayoría.",
            "justificacion_juridica": "El autor advierte de los límites históricos de este modelo: \"En el primer caso, además, siempre existe el peligro de que las decisiones respondan a las pasiones y al espontaneísmo de los asambleístas. En ambos casos, no existen límites al poder de la mayoría\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "El déficit clásico de la asamblea directa radica en la vulnerabilidad ante el espontaneísmo pasional y la potencial \"tiranía de la mayoría\" sin filtros institucionales."
    },
    {
            "id": 120,
            "eje": "Democracia Directa (Teoría)",
            "tema": "El Pensamiento Filosófico de Rousseau y la Soberanía",
            "pregunta": "Durante una controversia sobre la legitimidad del Poder Legislativo, un ciudadano impugna conceptualmente la figura de los diputados argumentando que la voluntad general ciudadana jamás puede ser transferida válidamente a una tercera persona.",
            "opciones": [
                    "A) El ciudadano fundamenta su agravio en la teoría de Montesquieu sobre la división estricta y delegada de los poderes de la Unión.",
                    "B) El ciudadano apela al pensamiento de Jean-Jacques Rousseau, para quien la soberanía del pueblo no puede ser alienada, dado que el acto de delegación niega la esencia misma de dicha soberanía.",
                    "C) El ciudadano fundamenta su postura en el modelo del Senado de la República Romana, donde la representación carecía de peso jurídico frente a los plebeyos.",
                    "D) El ciudadano tergiversa el principio de representación proporcional, el cual exige constitucionalmente cuotas de participación directa."
            ],
            "respuesta_correcta": "B) El ciudadano apela al pensamiento de Jean-Jacques Rousseau, para quien la soberanía del pueblo no puede ser alienada, dado que el acto de delegación niega la esencia misma de dicha soberanía.",
            "justificacion_juridica": "El texto de Prud'homme explica el purismo de la soberanía en Rousseau: \"Para él, la soberanía del pueblo –que es la base del contrato social– no puede ser alienada, dado que el acto de delegación niega la esencia misma de la soberanía. El soberano no puede ser representado sino por sí mismo\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La concepción rousseauniana sostiene la inalienabilidad absoluta de la soberanía, deslegitimando filosóficamente cualquier forma de representación política delegada."
    },
    {
            "id": 121,
            "eje": "Democracia Directa (Teoría)",
            "tema": "Virtudes Deliberativas de la Democracia Representativa",
            "pregunta": "Frente a un movimiento social que exige disolver el Congreso para gobernar exclusivamente mediante aplicaciones digitales de votación ciudadana diaria, el órgano electoral publica un ensayo recordando el fundamento teórico que justifica la persistencia de la representación política moderna.",
            "opciones": [
                    "A) La representación se justifica operativamente para evitar el colapso financiero que implicaría el escrutinio tecnológico diario.",
                    "B) A diferencia del asambleísmo directo, la representación permite una política positiva que evita la polarización radical; fungiendo como filtro donde las minorías tienen voz y sus derechos están protegidos frente a mayorías absolutas.",
                    "C) La representación es un candado histórico diseñado para que los legisladores adquieran fuero y blinden al Estado contra demandas ciudadanas civiles.",
                    "D) El ensayo argumenta que la población moderna carece del nivel educativo necesario para comprender los textos legales, requiriendo tutores legislativos obligatorios."
            ],
            "respuesta_correcta": "B) A diferencia del asambleísmo directo, la representación permite una política positiva que evita la polarización radical; fungiendo como filtro donde las minorías tienen voz y sus derechos están protegidos frente a mayorías absolutas.",
            "justificacion_juridica": "Frente a la democracia directa, el autor señala: \"En contraste, se aprecian las virtudes de la democracia representativa. A diferencia de la democracia directa, la representación permite una política positiva que evita la polarización en la sociedad. Así, las minorías tienen voz y sus derechos están mejor protegidos\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "La representación política ejerce como un tamiz deliberativo que modera la polarización, salvaguardando institucionalmente la pluralidad y los derechos de las minorías."
    },
    {
            "id": 122,
            "eje": "Democracia Directa (Teoría)",
            "tema": "Mecanismos Proactivos: La Iniciativa Popular",
            "pregunta": "Mediante una red de alcance nacional, una organización no gubernamental logra recolectar el porcentaje legal de firmas requerido para someter de manera formal y obligatoria un proyecto de Reforma Ecológica Integral a la agenda de discusión del Congreso Federal.",
            "opciones": [
                    "A) La acción se tipifica como un Referéndum Consultivo Vinculante, ya que obliga a los legisladores a votar el proyecto en el pleno.",
                    "B) La acción se clasifica como un Plebiscito Legislativo de base ciudadana, al emanar directamente de la voluntad soberana ecologista.",
                    "C) Se trata del ejercicio de una Iniciativa Popular, el mecanismo semidirecto que faculta a la ciudadanía para proponer proyectos de ley y forzar su entrada al cauce parlamentario.",
                    "D) Es el ejercicio de la Revocación Normativa, un instrumento diseñado específicamente para paralizar estatutos vigentes que carezcan de respaldo social."
            ],
            "respuesta_correcta": "C) Se trata del ejercicio de una Iniciativa Popular, el mecanismo semidirecto que faculta a la ciudadanía para proponer proyectos de ley y forzar su entrada al cauce parlamentario.",
            "justificacion_juridica": "La iniciativa popular se enmarca teóricamente como el derecho que se confiere a los ciudadanos para hacer propuestas de ley o someter un proyecto legislativo estructurado a consideración de las asambleas representativas.",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "La iniciativa popular es el motor proactivo de la democracia semidirecta; empodera al ciudadano para irrumpir y fijar temas en la agenda legislativa oficial."
    },
    {
            "id": 123,
            "eje": "Democracia Directa (Teoría)",
            "tema": "Funcionalidad de los Instrumentos Semidirectos frente a la Parálisis",
            "pregunta": "Un Congreso caracterizado por su alta fragmentación partidista sufre un prolongado \"impasse\" (parálisis) legislativo, siendo incapaz de lograr mayorías para una reforma estructural. Para destrabar el proceso, se propone someter el núcleo de la reforma a una consulta popular abierta.",
            "opciones": [
                    "A) La propuesta es una usurpación anticonstitucional, ya que la ciencia política determina que las mayorías parlamentarias son insustituibles bajo cualquier circunstancia.",
                    "B) Teóricamente, las consultas populares cumplen la función de ofrecer salidas eficientes a impasses legislativos, flexibilizando la rigidez de la disciplina partidista para lograr decisiones legitimadas por la opinión pública.",
                    "C) La propuesta tiene un carácter puramente demoscópico (simbólico), dado que los instrumentos semidirectos no generan obligatoriedad sobre decisiones estructurales paralizadas.",
                    "D) Es un mecanismo exclusivo del Poder Ejecutivo para ejercer presión coercitiva sobre el Poder Judicial y forzar sentencias favorables al oficialismo."
            ],
            "respuesta_correcta": "B) Teóricamente, las consultas populares cumplen la función de ofrecer salidas eficientes a impasses legislativos, flexibilizando la rigidez de la disciplina partidista para lograr decisiones legitimadas por la opinión pública.",
            "justificacion_juridica": "Prud'homme destaca el valor utilitario contemporáneo de estos instrumentos: \"Permiten flexibilizar la rigidez de la disciplina partidaria. En muchas ocasiones ofrecen salidas eficientes a impasses legislativos. Constituyen instrumentos políticamente neutros, que producen resultados apoyados en la opinión pública\".",
            "punto_de_quiebre": "Nivel: Alta / Compleja.",
            "nota_de_oro": "Más allá de su esencia participativa, las consultas actúan como válvulas de escape institucionales capaces de disolver nudos de polarización y parálisis en los sistemas representativos."
    },
    {
            "id": 124,
            "eje": "Democracia Directa (Teoría)",
            "tema": "Orígenes Históricos de la Democracia Directa",
            "pregunta": "Durante la edición del material didáctico para Capacitadores Asistentes Electorales (CAE), se debe precisar el antecedente histórico más puro donde los ciudadanos (considerados libres y homogéneos) tomaban las decisiones públicas en asambleas directas.",
            "opciones": [
                    "A) El modelo original y más acabado de la participación ciudadana sin representantes se gestó en el Senado Romano durante el periodo de expansión republicana.",
                    "B) La democracia en su forma autogobernante más pura nació y alcanzó su apogeo en las ciudades-Estado de la Grecia clásica, específicamente en la Atenas del siglo V a.C. bajo el liderazgo de Pericles.",
                    "C) El concepto de asamblea soberana universal cobró vida operativa por primera vez durante la consolidación de la Revolución Francesa de 1789.",
                    "D) El modelo asambleísta puro tiene su origen dogmático en las colonias fundacionales de Nueva Inglaterra antes de la redacción de la Constitución de los Estados Unidos."
            ],
            "respuesta_correcta": "B) La democracia en su forma autogobernante más pura nació y alcanzó su apogeo en las ciudades-Estado de la Grecia clásica, específicamente en la Atenas del siglo V a.C. bajo el liderazgo de Pericles.",
            "justificacion_juridica": "El autor aborda la evolución de la participación señalando: \"La democracia nació en las ciudades-Estado de la Grecia clásica, en el siglo V antes de Cristo. Alcanzó su forma más acabada en la ciudad de Atenas, en la época de Pericles... fenómeno propio de una sociedad homogénea que favorecía las relaciones directas\".",
            "punto_de_quiebre": "Nivel: Baja / Compleja.",
            "nota_de_oro": "El paradigma fundacional de la democracia directa, entendido como autogobierno no representativo, descansa históricamente en la praxis asamblearia de la polis ateniense clásica."
    },
    {
            "id": 125,
            "eje": "Democracia Directa (Teoría)",
            "tema": "El Paradigma de la \"Democracia Autogobernante\"",
            "pregunta": "En un simposio sobre calidad ciudadana, un politólogo sostiene que el horizonte ideal a largo plazo de los movimientos sociales es alcanzar el estatus de \"democracia autogobernante\". Una consejera del INE replica requiriendo la precisión teórica de dicho concepto.",
            "opciones": [
                    "A) El concepto describe a un sistema en el que las autoridades electorales ejercen plena rectoría económica y presupuestal sin injerencia de las tesorerías ejecutivas.",
                    "B) Hace referencia a la doctrina jurídica del municipio libre, donde los ayuntamientos ostentan autonomía recaudatoria absoluta frente al pacto federal.",
                    "C) El concepto se refiere a la modalidad de gobierno donde el pueblo participa de manera continua en el ejercicio directo del poder; deliberando y decidiendo los asuntos públicos en asamblea sin alienar su voluntad en representantes.",
                    "D) El concepto alude a la conquista de los derechos cívicos que permite a cualquier ciudadano postularse por la vía independiente, sin necesidad de tutela partidista."
            ],
            "respuesta_correcta": "C) El concepto se refiere a la modalidad de gobierno donde el pueblo participa de manera continua en el ejercicio directo del poder; deliberando y decidiendo los asuntos públicos en asamblea sin alienar su voluntad en representantes.",
            "justificacion_juridica": "Jean-François Prud'homme define en el Cuaderno 15: \"La democracia directa se refiere a una forma de gobierno en la cual el pueblo participa de manera continua en el ejercicio directo del poder... Se trata de una democracia autogobernante. Esto significa que el pueblo, reunido en asamblea, delibera y decide en torno a los asuntos públicos\".",
            "punto_de_quiebre": "Nivel: Media / Compleja.",
            "nota_de_oro": "Teóricamente, la \"democracia autogobernante\" es la expresión sustantiva de la democracia directa pura: la retención e imperativo ejercicio del poder de decisión estatal por la asamblea ininterrumpida de ciudadanos."
    },

    # --- BLOQUE NUEVO: CONSULTA POPULAR (LFCPO) (4 casos) ---
    {
            "id": 126,
            "eje": "Consulta Popular (LFCPo)",
            "tema": "Iniciativa Ciudadana y Verificación del RFE",
            "pregunta": "Un grupo de ciudadanos presenta una solicitud de consulta popular el 15 de septiembre. Al realizar la verificación, el INE detecta que el listado cuenta con el 2.1% de ciudadanos inscritos en la lista nominal, pero tras la compulsa del Registro Federal de Electores, se identifica que un 0.2% de las firmas corresponden a ciudadanos dados de baja por pérdida de vigencia y duplicados. ¿Cuál es el procedimiento legal a seguir según la LFCPo?",
            "opciones": [
                    "A) La solicitud se desecha de inmediato por no cumplir con el umbral mínimo tras la depuración.",
                    "B) El INE otorga un plazo de 5 días naturales para que los promoventes subsanen las firmas inválidas.",
                    "C) El Presidente del Consejo General envía el informe detallado a la Cámara correspondiente; si no se alcanza el 2%, el Presidente de dicha Cámara la declara como asunto total y definitivamente concluido.",
                    "D) El RFE debe realizar una nueva compulsa física en los domicilios de los ciudadanos con firmas dudosas antes de emitir un dictamen final."
            ],
            "respuesta_correcta": "C) El Presidente del Consejo General envía el informe detallado a la Cámara correspondiente; si no se alcanza el 2%, el Presidente de dicha Cámara la declara como asunto total y definitivamente concluido.",
            "justificacion_juridica": "Artículo 28, Fracción V de la LFCPo: Si el informe indica que el número de ciudadanos es menor al 2%, el Presidente de la Cámara declarará la solicitud como asunto concluido sin admitir recurso alguno.",
            "punto_de_quiebre": "Nivel: Compleja.",
            "nota_de_oro": "El umbral del 2% es inamovible tras la verificación del RFE; no hay periodos de prevención para \"completar\" firmas faltantes."
    },
    {
            "id": 127,
            "eje": "Consulta Popular (LFCPo)",
            "tema": "Restricciones de la Consulta Popular",
            "pregunta": "Se pretende organizar una consulta popular para decidir sobre la permanencia de las fuerzas armadas en tareas de seguridad pública y la modificación del sistema impositivo para productos de lujo. La Suprema Corte de Justicia de la Nación (SCJN) debe emitir su fallo sobre la constitucionalidad de la materia. Según la ley, ¿cuál es el criterio de validez?",
            "opciones": [
                    "A) Es constitucional porque la seguridad pública es un tema de interés nacional.",
                    "B) Es inconstitucional porque la seguridad nacional y la materia fiscal/impositiva están explícitamente excluidas de consulta popular.",
                    "C) Es constitucional siempre y cuando la participación ciudadana supere el 40% de la lista nominal.",
                    "D) La materia de seguridad es válida, pero la fiscal debe ser aprobada previamente por el Congreso de la Unión."
            ],
            "respuesta_correcta": "B) Es inconstitucional porque la seguridad nacional y la materia fiscal/impositiva están explícitamente excluidas de consulta popular.",
            "justificacion_juridica": "Artículo 11, Fracciones III y IV de la LFCPo: No pueden ser objeto de consulta popular la seguridad nacional ni la materia fiscal e impositiva.",
            "punto_de_quiebre": "Nivel: Alta.",
            "nota_de_oro": "Temas de seguridad nacional, impuestos, derechos humanos y sistema electoral están blindados contra consultas populares."
    },
    {
            "id": 128,
            "eje": "Consulta Popular (LFCPo)",
            "tema": "Vinculatoriedad y Resultados",
            "pregunta": "Tras la jornada de consulta popular, el INE reporta que la opción \"SÍ\" obtuvo el 92% de los votos. Sin embargo, la participación total fue del 38.5% de los ciudadanos inscritos en la lista nominal. El Ejecutivo Federal argumenta que, debido al amplio margen de victoria, el resultado debe ser aplicado por el Congreso. ¿Cuál es el estatus legal de este resultado?",
            "opciones": [
                    "A) Es vinculante para los poderes Ejecutivo y Legislativo debido a la mayoría calificada del \"SÍ\".",
                    "B) No es vinculante, ya que la ley exige una participación de al menos el 40% de los ciudadanos inscritos en la lista nominal.",
                    "C) Es vinculante solo si el Tribunal Electoral valida la jornada pese a la baja participación.",
                    "D) El resultado es vinculante únicamente para el Poder Ejecutivo, pero no para el Legislativo."
            ],
            "respuesta_correcta": "B) No es vinculante, ya que la ley exige una participación de al menos el 40% de los ciudadanos inscritos en la lista nominal.",
            "justificacion_juridica": "Artículo 64 de la LFCPo: El resultado de la consulta popular tendrá efectos vinculantes para los poderes públicos cuando la participación total corresponda, al menos, al 40% de los ciudadanos inscritos en la lista nominal de electores.",
            "punto_de_quiebre": "Nivel: Compleja.",
            "nota_de_oro": "Sin el 40% de participación de la Lista Nominal, la consulta es meramente informativa, sin importar el margen de victoria."
    },
    {
            "id": 129,
            "eje": "Consulta Popular (LFCPo)",
            "tema": "Difusión y Restricciones de Propaganda",
            "pregunta": "Durante el periodo de difusión de una consulta popular, un gobierno estatal contrata tiempo en radio para informar sobre sus logros en infraestructura, argumentando que no se menciona la consulta. Simultáneamente, un partido político promueve el \"NO\" en sus tiempos oficiales. ¿Quién está violando la ley?",
            "opciones": [
                    "A) Ambos, ya que la propaganda gubernamental debe suspenderse y los partidos no pueden intervenir.",
                    "B) Solo el gobierno estatal, pues los partidos políticos tienen derecho a fijar postura en sus tiempos asignados.",
                    "C) Solo el partido político, porque el INE es la única autoridad autorizada para la difusión.",
                    "D) Ninguno, siempre y cuando no se utilicen recursos públicos para favorecer una opción."
            ],
            "respuesta_correcta": "A) Ambos, ya que la propaganda gubernamental debe suspenderse y los partidos no pueden intervenir.",
            "justificacion_juridica": "Artículos 40 y 41 de la LFCPo: Ninguna persona física o moral podrá contratar propaganda en radio y televisión dirigida a influir en la opinión. Además, durante el proceso de consulta debe suspenderse toda propaganda gubernamental.",
            "punto_de_quiebre": "Nivel: Alta.",
            "nota_de_oro": "El INE es la autoridad ÚNICA para la difusión de la consulta; partidos y gobiernos tienen prohibido contratar o usar tiempos para influir."
    },

    # --- BLOQUE NUEVO: DELITOS ELECTORALES (4 casos) ---
    {
            "id": 130,
            "eje": "Delitos Electorales",
            "tema": "Alteración del Registro Federal de Electores",
            "pregunta": "Un ciudadano acude a un Módulo de Atención Ciudadana (MAC) con documentos de identidad auténticos pero pertenecientes a otra persona, con el fin de obtener una credencial para votar con su propia fotografía pero con los datos del tercero. El sistema de biometría no detecta el duplicado de inmediato. Según el Artículo 13 de la LGMDE, ¿qué delito se está configurando y cuál es el sujeto activo?",
            "opciones": [
                    "A) Es una falta administrativa grave que debe ser turnada al Órgano Interno de Control del INE.",
                    "B) Se configura el delito de alteración al Registro Federal de Electores, y el sujeto activo es el ciudadano que proporciona datos falsos.",
                    "C) El delito solo se configura si el ciudadano logra recoger la credencial y votar con ella en una jornada electoral.",
                    "D) Es un delito de usurpación de funciones, sancionado exclusivamente si el ciudadano es un servidor público."
            ],
            "respuesta_correcta": "B) Se configura el delito de alteración al Registro Federal de Electores, y el sujeto activo es el ciudadano que proporciona datos falsos.",
            "justificacion_juridica": "Artículo 13, Fracción I de la LGMDE: Se impondrá de sesenta a doscientos días multa y prisión de tres a siete años a quien por sí o por interpósita persona participe en la alteración del Registro Federal de Electores, Padrón Electoral o Listado de Nominal, o participe en la expedición ilícita de una o más credenciales para votar.",
            "punto_de_quiebre": "Nivel: Compleja.",
            "nota_de_oro": "El delito se consume desde el momento en que se proporcionan datos falsos o se intenta la alteración, no requiere que el ciudadano logre votar."
    },
    {
            "id": 131,
            "eje": "Delitos Electorales",
            "tema": "Uso Indebido de Datos Personales (Servidores Públicos)",
            "pregunta": "Un funcionario de la Junta Distrital con acceso a la base de datos del Padrón Electoral extrae una lista de ciudadanos que no han recogido su credencial para proporcionarla a un partido político, con el fin de que estos realicen visitas domiciliarias de persuasión. ¿Qué agravante establece la ley en este caso?",
            "opciones": [
                    "A) No hay delito si el funcionario no recibió un pago económico por la información.",
                    "B) La pena se aumentará hasta en un tercio si el delito es cometido por un servidor público electoral.",
                    "C) La pena se aumenta hasta en una mitad si el responsable es un servidor público.",
                    "D) El funcionario solo puede ser destituido, pero no procesado penalmente si la información no fue publicada en medios."
            ],
            "respuesta_correcta": "C) La pena se aumenta hasta en una mitad si el responsable es un servidor público.",
            "justificacion_juridica": "Artículo 14 de la LGMDE: Al funcionario electoral que altere o participe en la expedición ilícita de credenciales o proporcione datos del Padrón, se le impondrá la pena que corresponda, la cual se aumentará hasta en una mitad.",
            "punto_de_quiebre": "Nivel: Alta.",
            "nota_de_oro": "Ser servidor público electoral es una agravante directa que eleva la pena un 50% sobre la base del delito común."
    },
    {
            "id": 132,
            "eje": "Delitos Electorales",
            "tema": "Coacción del Voto por Superiores Jerárquicos",
            "pregunta": "Un jefe de departamento en una dependencia gubernamental condiciona la permanencia en el empleo de sus subordinados a cambio de que estos le entreguen una fotografía de su boleta electoral marcada a favor de un candidato específico. ¿Qué artículo de la LGMDE sanciona específicamente esta conducta?",
            "opciones": [
                    "A) Artículo 7, por ser un delito cometido por cualquier ciudadano.",
                    "B) Artículo 11, por ser una conducta específica de servidores públicos que coaccionan subordinados.",
                    "C) Artículo 20, relativo a la violencia política de género.",
                    "D) Esta conducta no es delito si el empleado finalmente vota por quien él desea de forma secreta."
            ],
            "respuesta_correcta": "B) Artículo 11, por ser una conducta específica de servidores públicos que coaccionan subordinados.",
            "justificacion_juridica": "Artículo 11, Fracción I de la LGMDE: Se impondrá de doscientos a cuatrocientos días multa y prisión de dos a nueve años al servidor público que coaccione o amenace a sus subordinados para que voten y participen en eventos de proselitismo.",
            "punto_de_quiebre": "Nivel: Compleja.",
            "nota_de_oro": "La coacción jerárquica es un delito de \"ejecución instantánea\" mediante la amenaza, sin importar si el subordinado cede o no."
    },
    {
            "id": 133,
            "eje": "Delitos Electorales",
            "tema": "Retención de Credenciales para Votar",
            "pregunta": "Durante la jornada electoral, un representante de partido político retiene las credenciales de un grupo de ciudadanos bajo el argumento de que \"están verificando su autenticidad\", impidiéndoles pasar a las urnas. ¿Es esta una conducta sancionable para el representante?",
            "opciones": [
                    "A) No, los representantes de partido tienen facultades de vigilancia sobre la identidad de los votantes.",
                    "B) Sí, constituye un delito electoral la retención de una o más credenciales para votar sin causa legalmente justificada.",
                    "C) Solo es delito si el representante destruye físicamente las credenciales.",
                    "D) Solo se sanciona si el representante pertenece al mismo distrito donde se realiza la votación."
            ],
            "respuesta_correcta": "B) Sí, constituye un delito electoral la retención de una o más credenciales para votar sin causa legalmente justificada.",
            "justificacion_juridica": "Artículo 7, Fracción IV de la LGMDE: Se impondrá de cincuenta a cien días multa y prisión de seis meses a tres años a quien recoja en cualquier tiempo, sin causa prevista por la ley, una o más credenciales para votar de los ciudadanos.",
            "punto_de_quiebre": "Nivel: Alta.",
            "nota_de_oro": "Nadie, salvo el INE en casos de canje o mandato judicial, puede retener tu credencial para votar."
    },

    # --- BLOQUE NUEVO: REVOCACIÓN DE MANDATO (4 casos) ---
    {
            "id": 134,
            "eje": "Revocación de Mandato",
            "tema": "Requisitos de Dispersión Ciudadana",
            "pregunta": "Un grupo promovente entrega solicitudes para iniciar el proceso de revocación de mandato del Presidente de la República. Tras la verificación, el INE determina que se alcanzó el 3.1% de la lista nominal nacional. Sin embargo, al revisar la dispersión geográfica, se observa que solo en 16 entidades federativas se alcanzó el 3% de la lista nominal local, mientras que en las otras 16 el apoyo fue del 2.9%. ¿Es procedente la convocatoria?",
            "opciones": [
                    "A) Sí, porque el promedio nacional supera el 3% requerido por la Constitución.",
                    "B) No, porque la ley exige que el 3% de la lista nominal se alcance en al menos 17 entidades federativas.",
                    "C) Sí, siempre y cuando la diferencia en las entidades faltantes sea menor al 0.1%.",
                    "D) No, se requiere el 3% en las 32 entidades federativas para garantizar la representatividad."
            ],
            "respuesta_correcta": "B) No, porque la ley exige que el 3% de la lista nominal se alcance en al menos 17 entidades federativas.",
            "justificacion_juridica": "Artículo 7, Fracción I de la LFRM: La solicitud debe estar respaldada por al menos el 3% de los ciudadanos inscritos en la lista nominal, siempre y cuando la solicitud corresponda a por lo menos 17 entidades federativas y que representen, como mínimo, el 3% de la lista nominal de cada una de ellas.",
            "punto_de_quiebre": "Nivel: Alta.",
            "nota_de_oro": "Recuerda la regla 3-17-3: 3% nacional, en al menos 17 estados, con 3% local en cada uno."
    },
    {
            "id": 135,
            "eje": "Revocación de Mandato",
            "tema": "Verificación y Garantía de Audiencia",
            "pregunta": "Durante el proceso de verificación de firmas por parte del RFE, se detectan 50,000 registros de ciudadanos que fallecieron antes de la fecha de inicio de la captación de apoyos. Los promoventes alegan que no tuvieron acceso a la base de datos de defunciones y exigen que esas firmas se consideren válidas o se les permita sustituirlas. ¿Qué dictamina la LFRM?",
            "opciones": [
                    "A) Se permite la sustitución de firmas si se comprueba que el error no fue doloso.",
                    "B) Los registros de ciudadanos fallecidos o con derechos suspendidos se descuentan y no computan para el porcentaje requerido.",
                    "C) El INE debe otorgar una prórroga de 10 días para captar nuevas firmas en lugar de las invalidadas.",
                    "D) Si las firmas con inconsistencias superan el 5%, se cancela todo el proceso de revocación."
            ],
            "respuesta_correcta": "B) Los registros de ciudadanos fallecidos o con derechos suspendidos se descuentan y no computan para el porcentaje requerido.",
            "justificacion_juridica": "Artículo 24 de la LFRM: No se computarán para el porcentaje de apoyo ciudadano los registros de ciudadanos que hayan causado baja del padrón electoral o aquellos cuyos derechos políticos estén suspendidos.",
            "punto_de_quiebre": "Nivel: Compleja.",
            "nota_de_oro": "El RFE no \"sana\" firmas; registros inválidos (muertos, bajas, duplicados) se eliminan del conteo final sin derecho a sustitución."
    },
    {
            "id": 136,
            "eje": "Revocación de Mandato",
            "tema": "Vinculatoriedad del Proceso",
            "pregunta": "La jornada de revocación de mandato se lleva a cabo con éxito. Los resultados muestran que el 65% de los votantes optó por la revocación del mandato por pérdida de confianza. La participación ciudadana total fue del 41.2% de la lista nominal. ¿Cuáles son los efectos jurídicos de este resultado?",
            "opciones": [
                    "A) El resultado es vinculante y el Presidente debe separarse del cargo de inmediato.",
                    "B) El resultado es informativo pero no vinculante, ya que no se alcanzó el 50% de participación.",
                    "C) Es vinculante, pero requiere la ratificación del Congreso de la Unión por mayoría absoluta.",
                    "D) No es vinculante porque, aunque superó el 40%, se requiere que el Tribunal Electoral valide que no hubo injerencia de partidos."
            ],
            "respuesta_correcta": "A) El resultado es vinculante y el Presidente debe separarse del cargo de inmediato.",
            "justificacion_juridica": "Artículo 58 de la LFRM: Para que el proceso de revocación de mandato sea válido, deberá participar al menos el 40% de las personas inscritas en la lista nominal. La revocación solo procederá por mayoría absoluta.",
            "punto_de_quiebre": "Nivel: Alta.",
            "nota_de_oro": "Umbral de vinculatoriedad: participación > 40% y mayoría absoluta (> 50%) de los votos emitidos."
    },
    {
            "id": 137,
            "eje": "Revocación de Mandato",
            "tema": "Uso de Recursos Públicos y Propaganda",
            "pregunta": "Un partido político nacional utiliza sus tiempos asignados en radio y televisión para promover la participación en la revocación de mandato, invitando a votar por la opción de \"Que siga en el cargo\". Al mismo tiempo, el INE lanza su campaña institucional de promoción. ¿Cuál de estas conductas es legal?",
            "opciones": [
                    "A) Ambas son legales, ya que los partidos pueden fijar postura sobre temas de interés nacional.",
                    "B) Solo la campaña del INE es legal; los partidos políticos tienen prohibido utilizar sus tiempos en radio y TV para influir en la revocación.",
                    "C) Solo el partido es legal, porque el INE debe mantenerse neutral y no promover la participación.",
                    "D) Ninguna es legal, ya que durante el proceso debe haber silencio total de todas las instituciones y partidos."
            ],
            "respuesta_correcta": "B) Solo la campaña del INE es legal; los partidos políticos tienen prohibido utilizar sus tiempos en radio y TV para influir en la revocación.",
            "justificacion_juridica": "Artículo 32 de la LFRM: El INE es la única autoridad encargada de la difusión. Los partidos políticos no podrán utilizar los tiempos en radio y televisión que les correspondan para difundir propaganda relativa a la revocación de mandato.",
            "punto_de_quiebre": "Nivel: Compleja.",
            "nota_de_oro": "Diferencia clave con procesos electorales: en la revocación, los partidos son espectadores, no protagonistas de la difusión."
    }
]
