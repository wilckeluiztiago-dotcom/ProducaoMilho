import pandas as pd

class MacroInflacao:
    """
    Módulo 5: Inflação e correção de valores.
    """
    def deflacionar_custos(self, df):
        # Simplificação: IPCA médio anual fictício para deflacionar (base 2024)
        # Na prática usaria uma série real do IBGE.
        ipca_acumulado = {
             2010: 2.30, 2011: 2.15, 2012: 2.05, 2013: 1.95, 2014: 1.85, 
             2015: 1.70, 2016: 1.55, 2017: 1.50, 2018: 1.45, 2019: 1.40,
             2020: 1.30, 2021: 1.20, 2022: 1.12, 2023: 1.05, 2024: 1.00, 2025: 0.95
        }
        
        df['fator_deflator'] = df['ano'].map(ipca_acumulado)
        df['custo_real_2024'] = df['custo_producao_hectare_brl'] * df['fator_deflator']
        return df
