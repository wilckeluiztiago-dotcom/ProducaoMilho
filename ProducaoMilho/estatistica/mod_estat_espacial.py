import numpy as np

class EstatisticaEspacial:
    """
    Módulo 14: Estatística Espacial (Simulada).
    """
    def simular_variabilidade_regional(self, producao_total):
        """
        Distribui a produção total entre mesorregiões do PR baseada em pesos históricos.
        """
        pesos = {
            "Oeste": 0.35, # Cascavel/Toledo
            "Norte": 0.25, # Londrina/Maringá
            "Sudoeste": 0.20,
            "Campos Gerais": 0.15,
            "Outros": 0.05
        }
        
        regional = {}
        for regiao, peso in pesos.items():
            regional[regiao] = producao_total * peso
            
        return regional
