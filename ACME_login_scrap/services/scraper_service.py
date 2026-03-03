# Serviço de scraping para extrair dados de tabelas HTML
class ScraperService:

    def __init__(self, page):
        self.page = page

    # Scrape tabela HTML e retorna lista de dicionários
    def scrape_table(self, table_selector="table"):

        # Espera tabela existir
        self.page.wait_for_selector(table_selector)

        # Captura cabeçalhos
        headers_locator = self.page.locator(f"{table_selector} thead th")

        headers = [
            headers_locator.nth(i).inner_text().strip()
            for i in range(headers_locator.count())
        ]

        # Captura linhas do corpo
        rows_locator = self.page.locator(f"{table_selector} tbody tr")

        data = []

        for i in range(rows_locator.count()):
            row = rows_locator.nth(i)
            cells = row.locator("td")

            row_data = {}

            for j in range(cells.count()):
                header = headers[j] if j < len(headers) else f"Column_{j}"
                row_data[header] = cells.nth(j).inner_text().strip()

            data.append(row_data)

        return data