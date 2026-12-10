
def evaluate_case(issue_type, order):
    """
    Applica le regole aziendali al problema segnalato
    e ai dati recuperati dall'ordine.
    """

    # CASO 1: ORDINE IN RITARDO
    if issue_type == "delay":

        if order["delay_confirmed"]:
            return {
                "action": "automatic_response",
                "message": (
                    f"Il tuo ordine è in ritardo di "
                    f"{order['delay_minutes']} minuti. "
                    "Ci scusiamo per il disagio!"
                ),
                "reason": "Ritardo verificato dal sistema."
            }

        return {
            "action": "escalation",
            "message": "La situazione richiede una verifica.",
            "reason": "Nessun ritardo verificato."
        }

    # CASO 2: PRODOTTO MANCANTE
    elif issue_type == "missing_product":

        return {
            "action": "ask_clarification",
            "message": "Puoi indicarci quale prodotto manca?",
            "reason": "La consegna dei singoli prodotti non è verificabile."
        }

    # CASO 3: ORDINE SEGNATO COME CONSEGNATO
    elif issue_type == "not_received":

        return {
            "action": "ask_clarification",
            "message": "Puoi fornirci qualche dettaglio in più sulla consegna?",
            "reason": "Il sistema indica consegnato, ma il cliente contesta la ricezione."
        }

    # CASO NON RICONOSCIUTO
    else:

        return {
            "action": "escalation",
            "message": "La richiesta sarà verificata dal nostro operatore.",
            "reason": "Categoria non gestita dal sistema."
        }
