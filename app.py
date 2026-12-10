import streamlit as st
from orchestrator import process_customer_request

st.set_page_config(
    page_title="AI Customer Care",
    page_icon="🍕",
    layout="centered"
)

st.title("AI Customer Care – Order Support")

st.write(
    "Sistema dimostrativo di automazione intelligente "
    "per la gestione delle richieste dei clienti di un ristorante."
)

st.subheader("Nuova richiesta cliente")

customer_message = st.text_area(
    "Inserisci il messaggio del cliente:",
    placeholder="Esempio: Il mio ordine ORD001 è in ritardo...",
    height=120
)


analyze_button = st.button("Analizza richiesta")
if analyze_button:

    if customer_message.strip():

        result = process_customer_request(customer_message)
        st.subheader("Risultato dell'analisi")

        action_labels = {
            "automatic_response": "Risposta automatica",
            "ask_clarification": "Richiesta di chiarimento",
            "escalation": "Intervento operatore"
        }

        display_action = action_labels.get(
            result["action"],
            result["action"]
        )

        st.write("**Azione:**", display_action)
        st.write("**Messaggio:**", result["message"])
        st.write("**Motivazione:**", result["reason"])

    else:
        st.warning("Inserisci un messaggio prima di procedere.")
               


