import time
from Services.browser_service import BrowserService
from Services.data_service import DataService
def main():

    # Carrega os dados do Excel
    data_service = DataService("challenge.xlsx")
    data_service.load_data()
    records = data_service.get_records()
    
    # Inicia o navegador e navega para o site
    browser_service = BrowserService(headless=True)
    browser_service.start_browser()
    browser_service.navigate_to("https://www.rpachallenge.com/")

    # Clica no botão "Start"
    browser_service.click_button("Start")

    # Preenche o formulário com os dados do Excel
    for record in records:

        for field, value in record.items():

            field_clean = field.strip()

            selector = f"//label[normalize-space(text())='{field_clean}']/following-sibling::input"

            browser_service.fill_input(selector, value)
        
        # Clica no botão "Submit"
        browser_service.click_button("Submit")
        
        # Espera um pouco para garantir que o próximo registro seja processado
        time.sleep(1)
    
    # Espera um pouco para garantir que o resultado final seja carregado
    time.sleep(1)  

    # Tira um screenshot do resultado final
    browser_service.take_screenshot("resultado_final.png", full_page=True)
    
    # Fecha o navegador
    browser_service.close_browser()

if __name__ == "__main__":
    main()