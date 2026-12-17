# Yoga Trainer Landing Page

## Included
- `app.py` — Streamlit landing page
- `requirements.txt` — Python dependencies
- `images/` — generated yoga-themed visuals and logo

## Before deploying
Open `app.py` and replace the sample business details at the top:
- WhatsApp number (digits only, include country code)
- Instagram, Facebook and YouTube URLs
- Trainer name, business name, location, phone and email
- Update service descriptions, pricing and schedule if needed

## Run locally
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Deploy with GitHub + Streamlit Community Cloud
1. Create a GitHub repository and upload `app.py`, `requirements.txt`, and the complete `images` folder.
2. In Streamlit Community Cloud, choose **Create app**.
3. Select your repository, branch (usually `main`) and main file path `app.py`.
4. Click **Deploy**. Each push to the connected branch can trigger an update.

Keep `app.py`, `requirements.txt`, and `images/` at the repository root as arranged in this ZIP.
