import numpy as np

class EstatisticaProdutividade:
    """
    Módulo 15: Análise de Yield e Gap de Produtividade.
    """
    def calcular_tendencia_genetica(self, df):
        """
        Calcula o ganho médio anual de produtividade (viés de tendência linear).
        """
        x = df['ano']
        y = df['produtividade_kg_ha']
        coef = np.polyfit(x, y, 1)
        ganho_anual_kg_ha = coef[0]
        return ganho_anual_kg_ha
