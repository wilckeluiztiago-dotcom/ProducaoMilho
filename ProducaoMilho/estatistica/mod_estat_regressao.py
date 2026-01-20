import statsmodels.api as sm

class EstatisticaRegressao:
    """
    Módulo 13: Regressão Linear Múltipla.
    """
    def ajustar_modelo_explicativo(self, df):
        """
        Tenta explicar Produtividade usando Chuva e Tecnologia (Ano como proxy de tendencia).
        y = Produtividade
        X = [Precipitacao, Ano, Custo(input)]
        """
        X = df[['precipitacao_media_mm', 'ano', 'custo_real_2024']]
        y = df['produtividade_kg_ha']
        
        X = sm.add_constant(X)
        modelo = sm.OLS(y, X).fit()
        return modelo
