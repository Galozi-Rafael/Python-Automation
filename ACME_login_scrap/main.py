from services.browser_service import BrowserService
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from services.scraper_service import ScraperService
from services.excel_service import ExcelService
import time

def main():
   # Inicia navegador
    browser_service = BrowserService(headless=False)
    browser_service.start_browser()

    try:
        # Instancia páginas
        login_page = LoginPage(browser_service.page)
        dashboard_page = DashboardPage(browser_service.page)

        # Navega para login
        login_page.navigate()

        # Faz login
        login_page.fill_username("Admin")
        login_page.fill_password("12345")
        login_page.click_sign_in()

        # Verifica se entrou na dashboard
        if dashboard_page.is_loaded():
            print("Login realizado com sucesso!")

            #  Scraping da tabela
            scraper = ScraperService(browser_service.page)
            transactions = scraper.scrape_table("table")

            print(f"{len(transactions)} registros encontrados.")

            # Salva em Excel
            excel = ExcelService("transactions.xlsx")
            excel.save_to_excel(transactions)

        else:
            print("Login falhou.")
            return

        time.sleep(3)

    finally:
        #  Fecha navegador sempre
        browser_service.close_browser()

if __name__ == "__main__":
    main()