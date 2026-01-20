from statsmodels.tsa.arima.model import ARIMA
import pandas as pd
import warnings
warnings.filterwarnings("ignore")

class EstatisticaSeriesTemporais:
    """
    Módulo 12: Séries Temporais (ARIMA).
    """
    def prever_producao_arima(self, serie_historica_producao, passos=5):
        """
        Ajusta um modelo ARIMA simples (1,1,1) e faz previsão.
        """
        modelo = ARIMA(serie_historica_producao, order=(1,1,1))
        modelo_fit = modelo.fit()
        previsao = modelo_fit.forecast(steps=passos)
        return previsao, modelo_fit.aic
