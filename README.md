# AI Customer Care – Order Support

## 1. Descrizione del progetto

AI Customer Care è un prototipo dimostrativo (Proof of Concept) di automazione intelligente per la gestione delle richieste di assistenza clienti di un ristorante.

Il progetto simula un flusso di lavoro in cui un agente AI interpreta il messaggio del cliente, individua la tipologia del problema ed estrae il numero dell'ordine. Un sistema di orchestrazione recupera quindi i dati disponibili e li sottopone a un motore di regole deterministiche, che individua l'azione da proporre.

L'obiettivo è dimostrare come AI, automazione tradizionale e regole aziendali possano collaborare per supportare un team di customer care, riducendo le attività ripetitive e mantenendo il controllo umano nei casi che richiedono verifiche.

## 2. Funzionalità implementate

Il prototipo comprende:

- Classificazione delle richieste tramite un modello AI locale.
- Estrazione del numero d'ordine dal messaggio del cliente.
- Riconoscimento di alcune tipologie di problema: ritardo, prodotto mancante, ordine non ricevuto e richiesta non riconosciuta.
- Recupero dei dati dell'ordine da un archivio JSON simulato.
- Applicazione di regole aziendali attraverso un Decision Engine.
- Visualizzazione di una risposta automatica quando il ritardo è confermato.
- Richiesta di chiarimenti quando mancano informazioni.
- Escalation all'operatore quando l'ordine non viene trovato o emergono informazioni contraddittorie.

## 3. Architettura del sistema

Il progetto è organizzato in componenti con responsabilità separate.

| File | Responsabilità |
|---|---|
| `app.py` | Interfaccia utente realizzata con Streamlit. |
| `orchestrator.py` | Coordina il flusso di elaborazione e collega i diversi componenti. |
| `agents/classifier.py` | Utilizza il modello AI per classificare il messaggio ed estrarre le informazioni. |
| `logic/decision_engine.py` | Applica le regole aziendali e determina l'azione prevista. |
| `data/order_manager.py` | Recupera un ordine tramite il suo identificativo. |
| `data/orders.json` | Contiene i dati degli ordini simulati. |

### Flusso di elaborazione

1. Il cliente inserisce una richiesta nell'interfaccia.
2. Il classificatore AI interpreta il messaggio ed estrae le informazioni disponibili.
3. L'orchestratore verifica la presenza della categoria e dell'identificativo dell'ordine.
4. Il sistema recupera i dati dell'ordine dall'archivio JSON.
5. L'orchestratore effettua un controllo su una specifica possibile contraddizione tra quanto dichiarato dal cliente e lo stato dell'ordine.
6. Il Decision Engine applica le regole previste.
7. L'interfaccia mostra l'esito: risposta automatica, richiesta di chiarimento oppure intervento dell'operatore.

## 4. Tecnologie utilizzate

- **Python** – logica applicativa e orchestrazione.
- **Streamlit** – interfaccia utente.
- **Ollama** – esecuzione locale del modello AI.
- **Qwen3:8b** – classificazione e interpretazione dei messaggi.
- **JSON** – archivio dimostrativo degli ordini.

## 5. Installazione e avvio

### Prerequisiti

- Python installato.
- Ollama installato e funzionante.
- Modello `qwen3:8b` disponibile tramite Ollama.

Il progetto è stato sviluppato e testato con Python 3.14.11.

### 5.1 Clonare il repository

```bash
git clone https://github.com/Zeifer90/AI_Customer_Care.git
cd AI_Customer_Care
```

### 5.2 Creare un ambiente virtuale

```powershell
python -m venv .venv
```

### 5.3 Attivare l'ambiente virtuale (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5.4 Installare le dipendenze

```powershell
python -m pip install -r requirements.txt
```

### 5.5 Scaricare il modello AI

```powershell
ollama pull qwen3:8b
```

Assicurarsi che Ollama sia in esecuzione prima di utilizzare l'applicazione.

### 5.6 Avviare l'applicazione

```powershell
python -m streamlit run app.py
```

Streamlit renderà disponibile l'interfaccia nel browser.

## 6. Test effettuati

Durante lo sviluppo sono stati verificati diversi scenari:

| Scenario | Risultato atteso |
|---|---|
| Ordine ORD001 con ritardo confermato | Risposta automatica con indicazione del ritardo. |
| Ordine inesistente (ORD999) | Escalation all'operatore. |
| Richiesta senza numero d'ordine | Richiesta di chiarimento. |
| Messaggio con problema non identificato | Richiesta di ulteriori informazioni. |
| Prodotto mancante | Richiesta di chiarimento. |
| Informazioni contraddittorie sullo stato di consegna | Escalation all'operatore. |
| Messaggio vuoto nell'interfaccia | Avviso che richiede l'inserimento di un messaggio. |

I test sono stati eseguiti manualmente su scenari dimostrativi. Non rappresentano una valutazione statistica dell'accuratezza del modello AI.

## 7. Limiti attuali del prototipo

Il progetto è una Proof of Concept a scopo dimostrativo e non è progettato per essere utilizzato in un ambiente produttivo.

- Gli ordini sono simulati e memorizzati in un file JSON.
- Non sono presenti integrazioni con gestionali, sistemi di consegna o CRM reali.
- Le risposte automatiche vengono mostrate nell'interfaccia, ma non inviate realmente ai clienti.
- L'escalation viene rappresentata come risultato dell'elaborazione: non viene creato un ticket in un sistema esterno.
- Non vengono eseguiti pagamenti, rimborsi o cancellazioni reali.
- La gestione delle contraddizioni è limitata a uno specifico controllo sullo stato di consegna.
- La classificazione AI richiede ulteriori test su un insieme più ampio di messaggi per valutarne l'affidabilità.

## 8. Obiettivo progettuale

Il progetto nasce per esplorare un approccio ibrido alla gestione del customer care:

- **AI:** interpretazione dei messaggi e classificazione delle richieste.
- **Automazione:** recupero dei dati e coordinamento delle operazioni.
- **Decision Engine:** applicazione di regole aziendali esplicite e verificabili.
- **Supervisione umana:** gestione dei casi incerti, delle anomalie e delle situazioni che richiedono una decisione dell'operatore.

L'obiettivo non è sostituire completamente il personale di assistenza, ma individuare le attività ripetitive che possono essere automatizzate in sicurezza e lasciare alle persone la gestione dei casi più complessi.
