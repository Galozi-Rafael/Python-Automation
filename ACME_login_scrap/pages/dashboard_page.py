# DashboardPage representa a página de dashboard após o login
class DashboardPage:

    def __init__(self, page):
        self.page = page

    # Verifica se a dashboard foi carregada
    def is_loaded(self):
        # Espera a URL correta
        return "app.html" in self.page.url
    
    # Verifica se a seção de transações recentes está visível
    def has_recent_transactions(self):
        return self.page.get_by_text("Recent Transactions").is_visible()