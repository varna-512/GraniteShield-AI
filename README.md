# 🛡️ GraniteShield AI
### IBM Granite–Powered Intelligent Phishing Detection System

> **A lightweight AI cybersecurity prototype that analyzes suspicious emails, messages, and URLs, then explains the risk in plain language.**

GraniteShield AI combines **rule-based phishing indicators** with contextual analysis from an **IBM Granite foundation model through IBM watsonx.ai**. It is designed to help users recognize suspicious communication and make safer decisions.

---

## Project at a Glance

| Item | Details |
|---|---|
| Project name | GraniteShield AI |
| Domain | Artificial Intelligence + Cybersecurity |
| Problem addressed | Phishing emails, messages, and deceptive URLs |
| Main AI | **IBM Granite** (`ibm/granite-4-h-small`, configurable) |
| AI platform | **IBM watsonx.ai** |
| Runtime inference | watsonx.ai REST API |
| Application/UI | Streamlit |
| Language | Python |
| Supporting libraries | Requests, python-dotenv (plus dependencies listed in `requirements.txt`) |
| Storage | No application database; no message-history feature |
| Project type | Educational prototype / decision-support tool |

## What the Application Does

1. User pastes an email, message, or URL into the Streamlit interface.
2. Local heuristic checks look for observable signals, such as urgency language, credential requests, or unusual URL structure.
3. The submitted content is sent to the configured IBM Granite model through watsonx.ai for contextual analysis.
4. The application presents a risk assessment, model explanation, confidence label, detected indicators, and safety recommendations.

### Results shown

- **Risk assessment:** Likely phishing / Suspicious / Likely legitimate (as supported by the app's response handling)
- **Granite explanation:** A natural-language rationale
- **Confidence:** A model-provided label; not a calibrated probability
- **Observable indicators:** Signals found by the local detector
- **Safety recommendations:** Practical precautions

## Technology Stack — What Each Technology Is Used For

| Technology | Role in GraniteShield AI |
|---|---|
| **Python** | Main programming language and application logic |
| **Streamlit** | Builds the interactive web UI and displays analysis results |
| **IBM Granite** | Foundation model that interprets the submitted content and generates the assessment/explanation |
| **IBM watsonx.ai** | IBM platform used to access and run Granite inference |
| **watsonx.ai REST API** | Connects the Python application to the hosted model |
| **Requests** | Sends HTTP requests to the IBM inference API |
| **python-dotenv** | Loads API key, project ID, endpoint, and API version from `.env` |
| **Regex / heuristic rules** | Detects simple observable indicators locally |
| **VS Code** | Development environment (optional; not required to run the app) |
| **IBM Bob** | AI development assistant that may help build/debug the project; **Bob is not the runtime model inside the app** |

### IBM technology distinction

- **IBM Granite + IBM watsonx.ai:** Used by the running application to analyze submitted content.
- **IBM Bob:** A development assistant used to help write or improve code. It is not the model called by the application's inference client.

## Architecture

```text
                    USER
                     |
                     v
          Streamlit Interface (app.py)
          Paste email / message / URL
                     |
          +----------+-----------+
          |                      |
          v                      v
 Local Heuristic Checks     IBM Granite Client
   (detector.py)           (granite_client.py)
          |                      |
          |                      v
          |             IBM watsonx.ai REST API
          |                      |
          |                      v
          |              IBM Granite Model
          |                      |
          +----------+-----------+
                     |
                     v
       Results and risk assessment in UI
       • Risk label
       • Explanation
       • Confidence label
       • Observable indicators
       • Safety recommendations
```

## Current Project Files

```text
GraniteShield_AI/
├── .venv/              # Local Python virtual environment (do not commit)
├── __pycache__/        # Python cache (do not commit)
├── .env                # Your private credentials (do not share/commit)
├── .env.example        # Safe template for configuration
├── .gitignore          # Excludes secrets and generated files
├── app.py              # Streamlit interface and application flow
├── detector.py         # Local rule-based/heuristic indicator detection
├── granite_client.py   # IBM watsonx.ai / Granite API integration
├── README.md           # Project documentation
└── requirements.txt    # Python package dependencies
```

## Setup (Windows / PowerShell)

### 1. Open the project directory

Open the GraniteShield_AI folder in VS Code. The commands below assume the terminal is in that folder.

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If the virtual environment already exists, just activate it.

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure IBM credentials

Create a file named **`.env`** in the project root by copying `.env.example`, then fill in your own values. Do not paste your API key into source code or commit `.env`.

```env
IBM_CLOUD_API_KEY=replace_with_your_ibm_cloud_api_key
WATSONX_PROJECT_ID=replace_with_your_watsonx_project_id
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_API_VERSION=2025-02-06
```

**Configuration notes**
- `IBM_CLOUD_API_KEY`: IBM Cloud API key used to authenticate.
- `WATSONX_PROJECT_ID`: ID of your watsonx.ai project (not its display name).
- `WATSONX_URL`: regional endpoint; this value is for Dallas (`us-south`). Use the endpoint for the region where your service/project is provisioned.
- `WATSONX_API_VERSION`: API version expected by the client code.
- Model ID is configured in the app sidebar as `ibm/granite-4-h-small` in the current setup.

### 5. Run the app

```powershell
python -m streamlit run app.py
```

Open the local Streamlit address shown in the terminal (usually `http://localhost:8501`).

## Testing the App

Use **synthetic sample messages only** for demonstrations. Test at least:
- A clearly phishing-like message with urgency, credential request, and suspicious URL
- A routine college meeting invitation
- A neutral assignment reminder
- A borderline message that lacks enough evidence

Record the actual output and screenshots for your project demonstration. The expected label is not guaranteed because model output can vary.

## Privacy and Security

- The app is designed without an application database or an email-history feature.
- The application does not intentionally retain submitted messages as a history.
- **Submitted text is transmitted to IBM watsonx.ai for model inference.** IBM's applicable service terms and data-handling policies govern that processing.
- Do not submit real passwords, OTPs, private account details, confidential institutional data, or sensitive personal information.
- Keep `.env` private. Never commit or share API keys. If a key is exposed, revoke it and create a replacement.

## Limitations

- AI results can be wrong; legitimate messages may be flagged and phishing messages may be missed.
- A model-generated confidence label is not necessarily a statistical probability.
- Local URL heuristics inspect patterns; they do not establish website reputation or prove that a destination is malicious.
- This is an educational prototype and should not replace email security controls, threat-intelligence services, or expert review.
- Do not claim accuracy, precision, recall, or F1-score unless these have been measured on a labeled test dataset.

## Future Scope

- Evaluate against a labeled phishing/legitimate dataset and report precision, recall, F1-score, and confusion matrix.
- Add URL reputation lookup through a trusted threat-intelligence service.
- Add safe email-file parsing and additional observable indicators.
- Improve structured model output validation and error handling.
- Add optional reporting/export while preserving privacy-by-design.

## Project Summary

**GraniteShield AI demonstrates how IBM Granite, accessed through IBM watsonx.ai, can be integrated into a Python and Streamlit application to support phishing awareness.** It combines explainable local indicators with AI-generated contextual analysis and user-facing safety guidance. It is an integration-oriented prototype, not a claim of a new phishing-detection algorithm.

## Disclaimer

GraniteShield AI is for educational and demonstration purposes. A “Likely legitimate” result does not guarantee that a message or URL is safe. Verify senders and destinations independently using trusted channels.
