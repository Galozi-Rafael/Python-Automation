import pandas as pd
import time
from playwright.sync_api import sync_playwright

# Lê os dados do Excel
arquivo = "challenge.xlsx"
df = pd.read_excel(arquivo)
dados = df.to_dict(orient="records")

# Inicia o Playwright e interage com a página
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    
    page = browser.new_page()

    page.goto("https://rpachallenge.com")

    page.get_by_role("button", name="Start").click()

    # Preenche os campos com os dados do Excel
    for dado in dados:
        for campo, valor in dado.items():

            seletor = f"//label[text()='{campo.strip()}']/following-sibling::input"

            page.fill(seletor, str(valor))

        page.click("input[type='submit']")
    
    
    # Aguarda o resultado
    page.wait_for_selector("text=Success")

    # Tira screenshot
    page.screenshot(path="resultado_final.png", full_page=True)

    browser.close()
        
