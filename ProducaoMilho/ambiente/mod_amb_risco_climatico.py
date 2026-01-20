import numpy as np

class AmbienteRiscoClimatico:
    """
    Módulo 11: Risco Climático.
    """
    def calcular_risco_frustracao(self, precipitacao_esperada, precipitacao_ideal=600):
        """
        Probabilidade de frustração baseada em déficit hídrico (modelo exponencial simples).
        """
        if precipitacao_esperada >= precipitacao_ideal:
            return 0.05 # Risco basal
        
        deficit = precipitacao_ideal - precipitacao_esperada
        risco = 1 - np.exp(-0.005 * deficit)
        return min(risco, 1.0)
