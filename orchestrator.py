from agents.classifier import classify_message
from data.order_manager import get_order_by_id
from logic.decision_engine import evaluate_case

def process_customer_request(message):

    # 1. Classificazione del messaggio
    classification = classify_message(message)

    order_id = classification["order_id"]
    issue_type = classification["issue_type"]

    # 2. Verifica categoria del problema
    if issue_type == "unknown":
        return {
            "action": "ask_clarification",
            "message": "Potresti descriverci meglio il problema riscontrato?",
            "reason": "Tipologia della richiesta non identificata."
        }

    # 3. Verifica presenza ID ordine
    if not order_id:
        return {
            "action": "ask_clarification",
            "message": "Potresti indicarci il numero del tuo ordine?",
            "reason": "ID ordine non fornito dal cliente."
    }

    # 4. Recupero dei dati dell'ordine
    order = get_order_by_id(order_id)

    if order is None:
        return {
            "action": "escalation",
            "message": "La richiesta sarà verificata dal nostro operatore.",
            "reason": "Ordine non trovato nel sistema."
        }

    # 5. Verifica possibili informazioni contraddittorie
    if classification["customer_says_delivered"] and order["status"] != "delivered":
        return {
            "action": "escalation",
            "message": "La situazione richiede una verifica da parte del nostro operatore.",
            "reason": "Le informazioni comunicate dal cliente non coincidono con lo stato registrato dell'ordine."
        }

    
    # 6. Valutazione delle regole aziendali
    decision = evaluate_case(issue_type, order)

    return decision