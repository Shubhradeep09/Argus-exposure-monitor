# Argus
Early warning for exposed company data.

1. Install Python 3.10+ and open this folder in VS Code.
2. `python -m pip install -r requirements.txt`
3. `python -m streamlit run dashboard.py` (run it from inside this folder)
4. Tests: `python -m pytest`

`python run.py --demo` checks the matching rules on a fake file and only prints the result.

Fill in the form and press **Scan now** to check real sources.
GitHub search needs a `GITHUB_TOKEN` environment variable. Never write the token into the code.

Not built yet: domain ownership proof, login, email alerts (the address is checked but not used),
scheduled scans, dark web and Telegram collection.
Keep the site on your own computer until ownership proof and login exist.
Only monitor organisations that have given permission.
