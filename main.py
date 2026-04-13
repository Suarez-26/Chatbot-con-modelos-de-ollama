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

# chatbot sencillo con modelo de ollama en local
# con ejecusiokn solo en la terminal 

# para ejecutar el chatbot se debe tener ollama instalado y corriendo
# y se debe tener el modelo deepseek-r1:7b descargado
# para descargar el modelo se debe ejecutar el comando: ollama pull deepseek-r1:7b

# modelo utilizado: deepseek-r1:7b

