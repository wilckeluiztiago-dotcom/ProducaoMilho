import numpy as np
import scipy.stats as stats

class AmbientePrecipitacao:
    """
    Módulo 8: Análise de Precipitação.
    """
    def ajustar_distribuicao_chuva(self, dados_precipitacao):
        """
        Ajusta uma distribuição Gamma aos dados históricos de chuva.
        """
        shape, loc, scale = stats.gamma.fit(dados_precipitacao)
        return shape, loc, scale
    
    def calcular_spi(self, dados_precipitacao):
        """
        Standardized Precipitation Index (Simplificado).
        """
        media = np.mean(dados_precipitacao)
        std = np.std(dados_precipitacao)
        spi = (dados_precipitacao - media) / std
        return spi
