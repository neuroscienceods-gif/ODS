from app.schemas import DemoScreeningRequest, DemoScreeningResponse

DISCLAIMER = (
    "Demonstração educativa: não é AUDIT, DAST-10 ou instrumento clínico validado. "
    "Não fornece diagnóstico e não substitui avaliação profissional."
)

def evaluate_demo_answers(payload: DemoScreeningRequest) -> DemoScreeningResponse:
    total = sum(payload.answers)
    if total <= 1:
        signal, message = "baixo", "Poucos sinais positivos neste questionário demonstrativo."
    elif total <= 3:
        signal, message = "moderado", "Alguns pontos podem merecer atenção e conversa com um profissional."
    else:
        signal, message = "alto", "Há vários pontos de atenção. Considere procurar orientação profissional."
    return DemoScreeningResponse(
        assessment_type="questionario_educativo_demonstrativo",
        signal=signal,
        affirmative_answers=total,
        message=message,
        next_steps=[
            "Reflita sobre como o consumo pode afetar sua saúde e sua rotina.",
            "Converse com alguém de confiança, sem medo de julgamentos.",
            "Procure uma UBS ou CAPS AD para orientação profissional, se desejar ou precisar."
        ],
        disclaimer=DISCLAIMER,
    )
