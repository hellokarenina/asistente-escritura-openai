from openai import OpenAI
from dotenv import load_dotenv
import os

# Cargar variables del archivo .env
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("No se encontró la API key. Revisa tu archivo .env")
    exit()

client = OpenAI(api_key=api_key)

def ask_openai(prompt):
    try:
        response = client.responses.create(
            model="gpt-5.4-mini",
            input=prompt
        )
        return response.output_text
    except Exception as e:
        return f"Ocurrió un error al conectar con OpenAI: {e}"

def main():
    print("Asistente de escritura automática")
    print("1. Corregir gramática")
    print("2. Mejorar estilo")
    print("3. Generar texto desde una idea")

    option = input("Elige una opción (1, 2 o 3): ").strip()

    if option == "1":
        user_text = input("Escribe el texto que quieres corregir:\n")
        prompt = f"Corrige la gramática y ortografía del siguiente texto en español, sin cambiar su significado:\n\n{user_text}"
    elif option == "2":
        user_text = input("Escribe el texto que quieres mejorar:\n")
        prompt = f"Mejora el estilo del siguiente texto en español para que suene más claro, natural y profesional:\n\n{user_text}"
    elif option == "3":
        user_text = input("Escribe la idea o tema del texto:\n")
        prompt = f"Genera un texto en español, bien redactado, a partir de la siguiente idea:\n\n{user_text}"
    else:
        print("Opción no válida.")
        return

    print("\nProcesando...\n")
    result = ask_openai(prompt)
    print("Resultado:\n")
    print(result)

if __name__ == "__main__":
    main()