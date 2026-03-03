from playwright.sync_api import sync_playwright

# BrwoserService é responsável por gerenciar a instância do navegador e fornecer métodos para interagir com a página web.
class BrowserService:
    def __init__(self, headless=True):
        self.headless = headless
        self.browser = None
        self.page = None

    # Inicia o navegador e cria uma nova página
    def start_browser(self):
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=self.headless)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

    # Navega para a URL especificada
    def navigate_to(self, url):
        if not self.page:
            raise Exception("Browser not started. Call start_browser() first.")
        self.page.goto(url)

    # Clica em um botão com o nome especificado
    def click_button(self, button_name):
        if not self.page:
            raise Exception("Browser not started. Call start_browser() first.")
        self.page.get_by_role("button", name=button_name).click()

    # Preenche um campo de input com o valor especificado, usando um seletor XPath para localizar o campo
    def fill_input(self, selector, value):
        if not self.page:
            raise Exception("Browser not started. Call start_browser() first.")
        self.page.fill(selector, str(value))

    # Espera até que um elemento com o seletor especificado esteja presente na página
    def wait_for_selector(self, selector):
        if not self.page:
            raise Exception("Browser not started. Call start_browser() first.")
        self.page.wait_for_selector(selector)

    # Tira um screenshot da página atual e salva no caminho especificado. Se full_page for True, captura a página inteira.
    def take_screenshot(self, path, full_page=False):
        if not self.page:
            raise Exception("Browser not started. Call start_browser() first.")
        self.page.screenshot(path=path, full_page=full_page)

    # Fecha o navegador e para o Playwright
    def close_browser(self):
        if self.browser:
            self.browser.close()
            self.playwright.stop()