import pandas as pd
import numpy as np

class MacroCambio:
    """
    Módulo 4: Análise de Câmbio.
    """
    def analisar_correlacao_cambio_producao(self, df):
        """
        Analisa como o câmbio impacta a área plantada (incentivo exportação).
        """
        correlacao = df['dolar_medio'].corr(df['area_plantada_mil_ha'])
        return correlacao
    
    def projecao_simples_cambio(self, valor_atual):
        return valor_atual * 1.05  # Cenário conservador +5%
