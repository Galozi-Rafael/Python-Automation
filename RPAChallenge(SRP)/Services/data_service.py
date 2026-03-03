import pandas as pd

# DataService é responsável por carregar os dados do Excel e fornecer os registros para o preenchimento do formulário
class DataService:
    def __init__(self, data_path):
        self.data_path = data_path
        self.dataframe = None

    # Carrega os dados do Excel e armazena em um DataFrame
    def load_data(self):
        self.dataframe = pd.read_excel(self.data_path)
        return self.dataframe

    # Retorna os registros do DataFrame como uma lista de dicionários, onde cada dicionário representa um registro    
    def get_records(self):
        if self.dataframe is not None:
            return self.dataframe.to_dict(orient='records')
        else:
            raise Exception("Data not loaded. Call load_data() first.")