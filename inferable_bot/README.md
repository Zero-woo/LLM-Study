# Infer bot
- 요구사항
    - 고객 메시지의 메시지를 3가지 종류로 분류
        - 구매(purchase), 문의(inquiry), 불만(complaint)
    - 의도에 맞게 답변을 지정, 문의(inquiry)에 대해서는 자연스럽게 답변
- 기술 정의
    - Frontend: Streamlit
    - Backend: Fastapi
    - LLM: gpt-4o-mini (Open AI)

# Orchestrator bot
- 요구사항
    - 고객 메시지의 메시지를 3가지 종류로 분류
        - 구매(purchase), 문의(inquiry), 불만(complaint)
    - 의도에 맞게 답변을 지정, 문의(inquiry)에 대해서는 자연스럽게 답변
        - 문의 처리시 고객의 정보를 답변에 반영해야함
        - 문의 처리는 고객센터의 가이드를 바탕으로 답변을 수행해야 한다
- 기술 정의
    - Frontend: Streamlit
    - Backend: Fastapi
    - LLM: gpt-4o-mini (Open AI)
