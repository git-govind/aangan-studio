# Aangan Studio

A Bangalore-focused interior design studio launch page built with Streamlit. The gallery is design inspiration, not a portfolio of completed projects.

## Run locally

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The enquiry form creates a downloadable project brief. To offer an email draft as well, set `AANGAN_CONTACT_EMAIL` to the studio's real email address before starting the app:

```powershell
$env:AANGAN_CONTACT_EMAIL = "hello@example.com"
python -m streamlit run app.py
```

The visitor must send the draft themselves; the app does not send or store enquiries. Images and fonts load from external providers and require an internet connection. Replace the studio name, imagery, and contact address with approved launch assets before publishing.
