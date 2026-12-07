from google import genai


def get_ai_response(request, chunks):
    context = "\n".join(map(lambda c: c[0], chunks))

    prompt = f"""
    Сгенерируй ответ на запрос, основываясь только на переданном контексте.
    
    Контекст:
    {context}
    
    Запрос:
    {request}
    """

    client = genai.Client(api_key="AQ.Ab8RN6JNnAl-RKqabtvaD8SZmzfmN9AoZguv-_15lsb5fcTI2A")

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt
    )

    return response.text
