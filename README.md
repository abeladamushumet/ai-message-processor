# AI Message Processor

An offline, rule-based pipeline for processing customer support messages: classify messages, analyze sentiment, and generate professional auto-replies. Lightweight and easy to run locally using a Streamlit demo or a batch pipeline.

**Key features**
- **Offline processing:** No external APIs or pretrained models required — runs with simple keyword-based rules.
- **Message pipeline:** Load messages → classify → sentiment → suggested auto-reply.
- **Quick demo:** Interactive Streamlit app located at `app/app.py`.
- **Batch processing:** CSV-based pipeline in `src/main.py` that exports results to CSV.

**Table of contents**
- [Project](#project)
- [Features](#features)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Data](#data)
- [Project Structure](#project-structure)


## Project

`ai-message-processor` is a compact repository intended for teams that want a simple, transparent automated message-processing pipeline. It demonstrates how to:

- Classify customer messages into categories (e.g., Complaint, Refund/Return, Delivery Question).
- Perform a lightweight sentiment analysis (Positive / Negative / Neutral).
- Produce short, professional auto-replies tailored by category and sentiment.

The system is intentionally deterministic and explainable — keyword-driven logic makes behavior easy to inspect and adapt.

## Features

- Rule-based categorization (`src/categorize.py`) using keyword lists.
- Simple sentiment matcher (`src/sentiment.py`) for offline sentiment flags.
- Auto-reply templates (`src/autoreply.py`) that produce professional responses.
- CSV loader and batch pipeline (`src/data_loader.py`, `src/main.py`) for processing datasets.
- Streamlit demo app (`app/app.py`) for interactive testing.

## Getting Started

Prerequisites
- **Python 3.8+**
- Git (optional, to clone the repo)

Install dependencies (PowerShell):

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If you prefer a virtual environment (recommended):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt
```

## Usage

Run the interactive Streamlit demo (recommended for quick exploration):

```powershell
streamlit run app/app.py
```

Open the URL printed by Streamlit (usually `http://localhost:8501`) and paste a customer message to see category, sentiment, and suggested auto-reply.

Batch pipeline (CSV input → CSV output)

The project includes a batch runner that reads messages from `data/customer_support_tickets.csv` and writes results to `data/customer_support_results.csv`.

Run the pipeline from the repository root:

```powershell
python -m src.main
```

Or execute the module directly:

```powershell
python src/main.py
```

Both commands will load the default dataset (if present) and print a short preview of the first few processed messages.

## Data

- Example input file: `data/customer_support_tickets.csv`.
- Expected message column: **`Ticket Description`** (this is configurable by editing `src/data_loader.py`).
- Output file: `data/customer_support_results.csv` — columns added: `Category`, `Sentiment`, and `Auto_Reply`.

Tip: If your CSV uses a different column name for the message text, either rename it to `Ticket Description` or update the `text_column` argument in `src/data_loader.py` / `src/main.py`.

## Project Structure

- `app/` — Streamlit demo (`app/app.py`).
- `src/` — core pipeline modules:
	- `data_loader.py` — CSV loader and basic cleaning.
	- `categorize.py` — rule-based categorizer (keyword lists in `CATEGORIES`).
	- `sentiment.py` — keyword matched sentiment analysis.
	- `autoreply.py` — template-based reply generator.
	- `main.py` — batch pipeline that orchestrates loading, processing, and exporting results.
- `data/` — example datasets and generated outputs.


---

Thank you for using `ai-message-processor` — a simple, auditable way to automate first-line customer message handling.