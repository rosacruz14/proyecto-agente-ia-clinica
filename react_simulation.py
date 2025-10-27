import os
from openai import OpenAI
from dotenv import load_dotenv
import re

# Carga las variables de entorno (tu clave de API) desde el archivo.env
load_dotenv()

# Inicializa el cliente de OpenAI
client = OpenAI(api_key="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")

def llm_call(prompt_history):
    """Función para hacer una llamada al LLM."""
    try:
        response = client.chat.completions.create(
            model="gpt-4o",  # O el modelo que prefieras
            messages=prompt_history,
            temperature=0,
            max_tokens=500,
        )
        # --- SECCIÓN CORREGIDA ---
        # Se accede al primer elemento de la lista 'choices' con [0]
        return response.choices[0].message.content
    except Exception as e:
        return f"Error en la llamada a la API: {e}"

# --- Herramientas Simuladas ---
# En un agente real, estas funciones interactuarían con APIs externas.
# Aquí, solo devuelven respuestas predefinidas para simular la interacción.

def search(query: str) -> str:
    """Simula una búsqueda en la web."""
    print(f"--- Buscando en la web: '{query}' ---")
    if "capital de francia" in query.lower():
        return "La capital de Francia es París."
    elif "tiempo" in query.lower() and "parís" in query.lower():
        return "El tiempo en París es soleado, 25°C."
    else:
        return "No encontré información sobre eso."

def finish(answer: str) -> str:
    """Simula la acción final de dar una respuesta."""
    return f"Respuesta final: {answer}"

# --- Bucle Principal de ReAct ---

# 1. Definimos la pregunta inicial del usuario.
user_question = "¿Cuál es la capital de Francia y qué tiempo hace allí ahora mismo?"
print(f"Pregunta del usuario: {user_question}\n")

# 2. Creamos el historial de la conversación, empezando con el prompt del sistema.
# --- SECCIÓN CORREGIDA ---
# La estructura de la lista y el diccionario ahora está correctamente formateada.
prompt_history = [
    {
        "role": "system",
        "content": """Eres un agente asistente que responde preguntas utilizando un ciclo de Pensamiento-Acción-Observación (ReAct).
Tu tarea es responder a la pregunta del usuario.

Sigue este formato estrictamente:

Pensamiento: [Tu razonamiento interno y plan de acción para decidir qué herramienta usar o si ya puedes responder]
Acción: [Una de las siguientes acciones: search("término de búsqueda") o finish("respuesta final completa")]
"""
    },
    {
        "role": "user",
        "content": user_question
    }
]

# 3. Iniciamos el bucle de Pensamiento -> Acción -> Observación.
max_steps = 5
for i in range(max_steps):
    print(f"--- Paso {i+1} ---")
    
    # Llama al LLM para obtener el siguiente Pensamiento y Acción
    llm_response = llm_call(prompt_history)
    print(llm_response) # Imprime la respuesta del LLM (Pensamiento y Acción)

    # Añade la respuesta del agente al historial
    prompt_history.append({"role": "assistant", "content": llm_response})

    # 4. Analiza la respuesta del LLM para extraer la Acción
    # Esta regex busca: Acción: nombre_accion("argumento con o sin comillas")
    action_match = re.search(r'Acción:\s*(\w+)\("?(.*?)"?\)', llm_response, re.DOTALL)
    
    if not action_match:
        print("Error: No se pudo encontrar una acción válida en la respuesta del LLM.")
        break

    action_name = action_match.group(1).strip()
    action_arg = action_match.group(2).strip()

    # 5. Ejecuta la Acción y obtén una Observación
    if action_name == "finish":
        print(f"\n--- Tarea completada ---")
        print(finish(action_arg))
        break
    
    elif action_name == "search":
        observation = search(action_arg)
        print(f"Observación: {observation}\n")
        # Añade la observación al historial para el siguiente ciclo
        prompt_history.append({"role": "user", "content": f"Observación: {observation}"})
    
    else:
        print(f"Error: Acción desconocida '{action_name}'.")
        break
else:
    print("\n--- Se alcanzó el número máximo de pasos ---")