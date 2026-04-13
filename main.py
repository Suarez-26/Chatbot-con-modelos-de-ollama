import ollama

print("Chatbot iniciado (escribe 'salir' para terminar)\n")

historial = [
    {"role": "system", "content": "Eres un asistente amigable que responde siempre en español."}
]
while True:
    user_input = input("Tú: ")

    if user_input.lower() == "salir":
        break

    historial.append({"role": "user", "content": user_input})

    response = ollama.chat(
        model='deepseek-r1:7b',
        messages=historial
    )

    respuesta = response['message']['content']
    print("Bot: ", respuesta)

    historial.append({"role": "assistant", "content": respuesta})