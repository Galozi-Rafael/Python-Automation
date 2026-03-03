import pandas as pd

# Serviço para salvar dados em Excel
class ExcelService:

    def __init__(self, file_path):
        self.file_path = file_path

    # Salva lista de dicionários em Excel
    def save_to_excel(self, data, sheet_name="Sheet1"):

        if not data:
            print("Nenhum dado para salvar.")
            return
        
        # Converte lista de dicionários em DataFrame e salva em Excel
        df = pd.DataFrame(data)
        df.to_excel(self.file_path, sheet_name=sheet_name, index=False)

        # Log de sucesso
        print(f"Arquivo criado em {self.file_path} na planilha '{sheet_name}'.")