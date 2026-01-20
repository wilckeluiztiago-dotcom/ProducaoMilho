import pandas as pd
import os

class ArmazenadorDados:
    """
    Módulo 3: Armazenamento local.
    """
    
    def __init__(self, output_dir='output_data'):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
            
    def salvar_csv(self, df, nome_arquivo):
        path = os.path.join(self.output_dir, f"{nome_arquivo}.csv")
        df.to_csv(path, index=False)
        print(f"[INFO] Dados salvos em {path}")

    def carregar_csv(self, nome_arquivo):
        path = os.path.join(self.output_dir, f"{nome_arquivo}.csv")
        if os.path.exists(path):
            return pd.read_csv(path)
        return None
