import pandas as pd
import numpy as np

class ProcessadorDados:
    """
    Módulo 2: Processamento e tratamento de dados.
    """
    
    def unificar_datasets(self, df_prod, df_clima, df_macro):
        """
        Realiza o merge dos datasets por ano.
        """
        df_merged = pd.merge(df_prod, df_clima, on='ano')
        df_merged = pd.merge(df_merged, df_macro, on='ano')
        return df_merged

    def calcular_variaveis_derivadas(self, df):
        """
        Cria variáveis importantes para modelagem:
        - Produtividade (kg/ha)
        - Custo em Dólar
        - Receita Estimada (Proxy simples)
        """
        # Producao e Area estão ambas em milhares. A razão é direta ton/ha.
        # Ex: 13500 mil ton / 2200 mil ha = 6.13 ton/ha
        # * 1000 -> kg/ha
        df['produtividade_kg_ha'] = (df['producao_mil_ton'] / df['area_plantada_mil_ha']) * 1000
        df['custo_usd_ha'] = df['custo_producao_hectare_brl'] / df['dolar_medio']
        
        # Log-transformation para estabilizar variância em séries temporais
        df['log_producao'] = np.log(df['producao_mil_ton'])
        
        return df
    
    def limpar_outliers(self, df):
        """
        Remove ou trata outliers estatísticos (embora em agronegócio quebras sejam reais e importantes).
        Mantemos, mas flagamos.
        """
        df['flag_quebra'] = df['produtividade_kg_ha'] < df['produtividade_kg_ha'].mean() - df['produtividade_kg_ha'].std()
        return df
