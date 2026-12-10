# AI Customer Care – Order Support

## Descrizione

AI Customer Care è un prototipo dimostrativo di automazione intelligente per la gestione delle richieste di assistenza clienti di un ristorante.

Il progetto simula un sistema in cui un agente AI interpreta le richieste dei clienti, recupera i dati degli ordini e collabora con un motore di regole per individuare l'azione più appropriata.

L'obiettivo è dimostrare come l'intelligenza artificiale possa supportare un team di customer care, riducendo le attività ripetitive e mantenendo il controllo umano nei casi che richiedono verifiche.

## Funzionalità

- Classificazione delle richieste tramite AI.
- Estrazione del numero d'ordine dal messaggio.
- Recupero dei dati da un archivio JSON simulato.
- Valutazione delle richieste attraverso regole deterministiche.
- Generazione di risposte automatiche nei casi previsti.
- Richiesta di chiarimenti quando mancano informazioni.
- Escalation all'operatore in caso di anomalie o informazioni contraddittorie.

## Tecnologie utilizzate

- Python
- Streamlit
- Ollama
- Qwen3:8b
- JSON

## Architettura

- `app.py`: interfaccia utente.
- `orchestrator.py`: coordina il flusso di elaborazione.
- `agents/classifier.py`: classifica le richieste tramite AI.
- `logic/decision_engine.py`: applica le regole aziendali.
- `data/order_manager.py`: recupera i dati degli ordini.
- `data/orders.json`: contiene gli ordini simulati.

## Installazione

### Prerequisiti

- Python installato.
- Ollama installato e funzionante.

### 1. Clonare il repository

```bash
git clone URL_DEL_REPOSITORY
cd AI_Customer_Care
```

### 2. Creare un ambiente virtuale

```bash
python -m venv .venv
```

### 3. Attivare l'ambiente virtuale (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Installare le dipendenze

```powershell
python -m pip install -r requirements.txt
```

### 5. Scaricare il modello AI

```powershell
ollama pull qwen3:8b
```

### 6. Avviare l'applicazione

```powershell
python -m streamlit run app.py
```

Streamlit aprirà l'interfaccia nel browser.

## Limiti del prototipo

Questo progetto è una Proof of Concept (PoC), sviluppata a scopo dimostrativo.

- Gli ordini sono simulati e memorizzati in un file JSON.
- Non sono presenti integrazioni con sistemi gestionali reali.
- Non vengono eseguiti pagamenti, rimborsi o cancellazioni reali.
- Le decisioni automatiche sono limitate alle regole implementate.
- La classificazione AI richiede ulteriori test per valutarne l'affidabilità su casi più ampi.

## Obiettivo progettuale

Dimostrare un approccio ibrido in cui AI, automazione tradizionale e regole aziendali collaborano per gestire le richieste dei clienti, prevedendo l'intervento umano quando necessario.