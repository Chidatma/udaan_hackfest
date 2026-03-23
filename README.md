# MedAssist — AI That Sits Between a Patient and Confusion
### IAR Udaan Hackathon 2026 

> Upload your prescription or discharge summary and instantly get a plain-language explanation, medication schedule, side effect alerts, and a follow-up checklist — all simplified directly from your document.

---

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![GenAI](https://img.shields.io/badge/AI-GenAI%20%7C%20RAG-green)
![Multimodal](https://img.shields.io/badge/Input-PDF%20%7C%20Image%20%7C%20Text-orange)
![Status](https://img.shields.io/badge/Status-Active-success)
![Hackathon](https://img.shields.io/badge/IAR%20Udaan-2026-purple)

---

## The Problem We're Solving

Every day, patients leave hospitals clutching a discharge summary full of medical jargon they cannot understand — and end up Googling symptoms at 2AM in a panic, often landing on **wrong and dangerous information**.

In India, where doctor consultations average under **2 minutes**, patients leave with zero clarity — and no tool exists today that bridges this gap for the common person.

> **Apollo Hospitals** and **Practo** are actively piloting this exact use case internally. **Abridge**, a US startup built on this idea, is currently valued at **$850M**.

---

## What MedBuddy Does

| Feature | Description |
|---|---|
| Plain-Language Diagnosis | Explains your condition like a friend would |
| Medication Schedule | Clean table: medicine, dosage, timing, days |
| Side Effect Alerts | Top 2–3 things to watch for, when to call doctor |
| Follow-Up Checklist | Tests, diet restrictions, activity limits as tick list |
| One-Line Summary | Shareable summary for a family member instantly |

---

## System Architecture

```mermaid
flowchart TD
    A[Patient Uploads Document\nPDF / Image / Text] --> B[Document Parser\nOCR + Extraction]
    B --> C[GenAI Processing Engine]
    C --> D[Plain-Language Translator]
    C --> E[Medication Table Extractor]
    C --> F[Side Effect Alert Generator]
    C --> G[Follow-Up Checklist Builder]
    D --> H[Final Output Dashboard]
    E --> H
    F --> H
    G --> H
    H --> I[Patient Receives\nSimplified Report]
```

---

## Data Flow

```mermaid
sequenceDiagram
    participant Patient
    participant MedBuddy
    participant OCR Engine
    participant GenAI

    Patient->>MedBuddy: Upload Prescription / Discharge Summary
    MedBuddy->>OCR Engine: Extract Raw Text from PDF/Image
    OCR Engine-->>MedBuddy: Structured Raw Text
    MedBuddy->>GenAI: Send Extracted Text + Simplification Prompt
    GenAI-->>MedBuddy: Structured JSON Output
    MedBuddy-->>Patient: Plain-Language Report + Medication Table + Checklist
```

---

## Input

- Prescription or hospital discharge summary — uploaded as **PDF, image, or plain text**
- *(Optional)* Patient's age — for personalizing the explanation
- *(Optional)* Preferred output language — **Hindi or English**

---

## Expected Output

### 1. Plain-Language Diagnosis
> *"You have been diagnosed with Type 2 Diabetes. This means your body is not managing sugar levels properly. It is manageable with medicines and small lifestyle changes."*

### 2. Medication Schedule

| Medicine | Dosage | Timing | Duration |
|---|---|---|---|
| Metformin 500mg | 1 tablet | After breakfast & dinner | 30 days |
| Amlodipine 5mg | 1 tablet | Morning | 30 days |
| Vitamin D3 | 1 capsule | Sunday only | 8 weeks |

### 3. Side Effect Alerts
- **Metformin** — May cause nausea initially. Call doctor if you feel persistent stomach pain.
- **Amlodipine** — May cause mild ankle swelling. Report immediately if you feel chest pain.

### 4. Follow-Up Checklist
- [ ] HbA1c blood test after 3 months
- [ ] Avoid sugar-heavy foods and fried items
- [ ] Walk 30 minutes daily
- [ ] BP check at home weekly

### 5. One-Line Family Summary
> *"Patient has diabetes and mild BP — medicines started, follow-up blood test in 3 months."*

---

## The Core Constraint

> **The AI must simplify without distorting.**

- Output must stay **100% faithful** to what the doctor actually wrote
- Cannot add extra medical advice or suggest alternative medicines
- Cannot pull in outside information not present in the document
- **Wrong dosage or timing = direct patient safety failure = immediate disqualification**

---

## Project Structure

```
medbuddy/
│
├── app.py                    # Streamlit web interface
├── main.py                   # Application entry point
│
├── parser/
│   ├── pdf_parser.py         # PDF text extraction
│   ├── image_parser.py       # OCR for image uploads
│   └── text_cleaner.py       # Raw text preprocessing
│
├── ai_engine/
│   ├── llm_helper.py         # GenAI API integration
│   ├── prompt_builder.py     # Structured prompt engineering
│   └── output_parser.py      # JSON response to structured output
│
├── modules/
│   ├── diagnosis_simplifier.py   # Plain-language diagnosis
│   ├── med_table_extractor.py    # Medication schedule builder
│   ├── side_effect_alerter.py    # Side effect extraction
│   └── checklist_builder.py     # Follow-up checklist generator
│
├── sample_docs/
│   ├── sample_prescription.pdf   # Test prescription
│   └── sample_discharge.pdf      # Test discharge summary
│
├── .env                      # Environment variables (API keys)
├── requirements.txt
└── README.md
```

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.9+ | Core Development |
| GenAI / LLM API | Document Simplification & Extraction |
| PyMuPDF / pdfplumber | PDF Parsing |
| Tesseract OCR / pytesseract | Image-to-Text Extraction |
| Streamlit | Web Interface |
| python-dotenv | Secure API Key Management |
| Prompt Engineering | Faithful Simplification |
| JSON | Structured Output Storage |

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/medbuddy.git
cd medbuddy
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

**Windows**
```
venv\Scripts\activate
```

**Mac/Linux**
```
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install streamlit openai pymupdf pytesseract python-dotenv pillow
```

---

## Environment Setup

Create a `.env` file in the root directory:

```
OPENAI_API_KEY=your_api_key_here
```

> Never upload `.env` to GitHub. Add it to `.gitignore`.

---

## Running the Application

### Terminal Mode

```bash
python main.py
```

### Streamlit Web Interface

```bash
streamlit run app.py
```

A browser window will open where you can upload a prescription and view all output sections instantly.

---

## Example Streamlit App (app.py)

```python
import streamlit as st
from parser.pdf_parser import extract_text
from ai_engine.llm_helper import process_document

st.title("MedBuddy — Understand Your Prescription")
st.caption("Upload your prescription or discharge summary for a plain-language breakdown.")

uploaded_file = st.file_uploader("Upload PDF or Image", type=["pdf", "png", "jpg", "jpeg"])
age = st.number_input("Your Age (Optional)", min_value=1, max_value=120, value=30)
language = st.selectbox("Preferred Language", ["English", "Hindi"])

if st.button("Simplify My Document"):
    if uploaded_file:
        with st.spinner("Reading your document..."):
            raw_text = extract_text(uploaded_file)
            result = process_document(raw_text, age=age, language=language)

        st.subheader("Diagnosis (Plain Language)")
        st.write(result["diagnosis"])

        st.subheader("Medication Schedule")
        st.table(result["medication_table"])

        st.subheader("Side Effect Alerts")
        st.warning(result["side_effects"])

        st.subheader("Follow-Up Checklist")
        for item in result["checklist"]:
            st.checkbox(item)

        st.subheader("Share With Family")
        st.info(result["one_line_summary"])
    else:
        st.warning("Please upload a document first.")
```

---

## How It Works

1. Patient uploads a **PDF, image, or plain text** document
2. OCR engine extracts raw text from the document
3. Text is cleaned and structured by the preprocessing pipeline
4. A carefully engineered prompt is sent to the **GenAI LLM**
5. LLM returns a structured JSON output — strictly based on the document only
6. Output is rendered as a **clean, readable report** on the interface

---

## Key Features

- Multimodal document input — PDF, image, plain text
- Plain-language diagnosis without medical distortion
- Structured medication table matching prescription exactly
- Side effect alerts with doctor-call triggers
- Follow-up checklist with diet, activity, and test items
- One-line family summary for instant sharing
- Hindi and English output support
- Streamlit web interface for live demo
- Secure API key handling via `.env`

---

## Live Demo Instructions

1. Run `streamlit run app.py`
2. Upload the included `sample_docs/sample_prescription.pdf`
3. Click **"Simplify My Document"**
4. View all five output sections generated instantly
5. Side-by-side view: original jargon vs plain-language explanation

---

## Use Cases

- Patients leaving hospital with zero clarity on their diagnosis
- Elderly patients who cannot understand medical terminology
- Family members trying to understand a loved one's prescription
- Rural patients without access to follow-up doctor consultations
- Healthcare NGOs providing patient education

---

## Future Improvements

- WhatsApp bot integration for instant document sharing
- Voice output in regional Indian languages
- Reminder notifications for medication timing
- Doctor verification layer for output accuracy review
- Analytics dashboard for healthcare providers
- Offline mode for low-connectivity areas

---

## Why MedBuddy Stands Out

- Solves a real, documented gap in Indian healthcare
- Faithful simplification — no hallucination, no outside advice
- Production-ready modular architecture
- Multimodal input handling (PDF + image + text)
- Direct patient safety guardrails built into the prompt layer
- Expandable to a full healthcare SaaS product

---

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push the branch
5. Open a Pull Request

---

## Hackathon Details

| Field | Details |
|---|---|
| Event | IAR Udaan Hackathon 2026 |
| Day | Day 1 — 1st Year Students |
| Problem Statement | #03 — MedBuddy |
| Theme | AI • GenAI • RAG |
| Month | March 2026 |

---

## About

Built for **IAR Udaan Hackathon 2026** — Day 1, Problem Statement #03.

> *"The AI That Sits Between a Patient and Confusion."*

---

⭐ If you found this project useful, consider giving it a star!
