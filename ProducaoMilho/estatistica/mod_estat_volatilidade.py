import numpy as np

class EstatisticaVolatilidade:
    """
    Módulo 16: Volatilidade e Incerteza.
    """
    def calcular_var_historico(self, retornos_produtividade, nivel_confianca=0.95):
        """
        Value at Risk (VaR) histórico da produtividade (risco de quebra).
        """
        if len(retornos_produtividade) == 0:
            return 0
        return np.percentile(retornos_produtividade, (1 - nivel_confianca) * 100)
    
    def cv_produtividade(self, df):
        """
        Coeficiente de Variação.
        """
        return (df['produtividade_kg_ha'].std() / df['produtividade_kg_ha'].mean()) * 100
