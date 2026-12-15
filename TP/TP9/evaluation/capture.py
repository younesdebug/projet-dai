"""Capture de l'interface réelle après une réponse de l'API locale."""
import os
import time

import httpx
from playwright.sync_api import sync_playwright

for _ in range(60):
    try:
        if all(httpx.get(url).is_success for url in (
            "http://127.0.0.1:8000/health", "http://127.0.0.1:8501/_stcore/health"
        )):
            break
    except httpx.RequestError:
        pass
    time.sleep(1)

with sync_playwright() as navigateur:
    chrome = navigateur.chromium.launch()
    page = chrome.new_page(viewport={"width": 1400, "height": 1000}, locale="fr-FR")
    page.goto("http://127.0.0.1:8501")
    page.get_by_label("Clé API").fill(os.environ["MAINTAI_API_KEY"])
    page.get_by_role("tab", name="Assistant").click()
    page.get_by_label("Votre question sur une machine ou une procédure").fill(
        "Que faire si la vibration dépasse 15 mm/s ?"
    )
    page.get_by_role("button", name="Demander").click()
    page.get_by_text("Sources :", exact=False).wait_for(timeout=150000)
    page.get_by_role("tabpanel", name="Assistant").screenshot(path="docs/assistant.png")
    chrome.close()
