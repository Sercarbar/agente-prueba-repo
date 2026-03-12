import json
import os

def main():
    # El agente lee lo que tu orquestador le envía
    input_path = "/app/input/input.json"
    
    if os.path.exists(input_path):
        with open(input_path, 'r') as f:
            data = json.load(f)
            tema = data.get("tema", "desconocido")
    else:
        tema = "no recibí datos"

    # El agente hace su "trabajo" (aquí podrías poner la lógica de IA)
    resultado = {
        "status": "completado",
        "mensaje": f"Hola, soy un agente de prueba. He procesado el tema: {tema}",
        "agente_id": "001"
    }

    # El orquestador captura lo que se imprima (stdout)
    print(json.dumps(resultado))

if __name__ == "__main__":
    main()