import json
from ollama import chat

MODEL = "qwen3:8b"

def classify_message(message):
    response = chat(
        model=MODEL,
        format="json",
        messages=[
            {
                "role": "system",
                "content": (
                    "Sei un classificatore per il customer care di un ristorante. "
                    "Devi identificare il problema segnalato dal cliente. "
                    "Le categorie possibili sono: delay, missing_product, "
                    "not_received, unknown. "
                    "Devi estrarre l'ID ordine se presente, senza inventarlo. "
                    "Devi anche verificare se il cliente dichiara esplicitamente "
                    "che l'ordine è già stato consegnato. "
                    "Se il cliente lo dichiara, customer_says_delivered deve essere true, "
                    "altrimenti false. "
                    "Restituisci esclusivamente un JSON con le chiavi "
                    "order_id, issue_type e customer_says_delivered. "
                    "Se manca l'ID ordine, usa null."
                )
            },
            {
                "role": "user",
                "content": message
            }
        ]
    )

    return json.loads(response.message.content)
   
