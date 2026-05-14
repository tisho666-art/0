# Módulo de Negocio: Motor de Evaluación y Lógica

def calculate_score(respuestas_correctas: int, casos_totales: int) -> float:
    """Calcula el puntaje en escala de 0 a 100."""
    if casos_totales == 0:
        return 0.0
    return round((respuestas_correctas / casos_totales) * 100, 1)

def get_performance_level(score: float) -> tuple:
    """
    Retorna el nivel de competencia y un color hex para la UI, 
    basado en el perfil del Servicio Profesional Electoral Nacional.
    """
    if score < 60:
        return ("🔴 Insuficiente", "#FF4B4B")
    elif 60 <= score < 80:
        return ("🟠 En Desarrollo", "#FFA500")
    elif 80 <= score < 95:
        return ("🟢 Competente", "#4CAF50")
    else:
        return ("🏆 Experto (Perfil SPEN Ideal)", "#FFD700")

def get_nota_de_oro(is_correct: bool, nota_oro: str) -> str:
    """Devuelve la Nota de Oro (Micro-learning) si la respuesta es incorrecta."""
    if not is_correct and nota_oro:
        return f"💡 **Nota de Oro (Micro-Learning):**\n\n{nota_oro}"
    return ""
