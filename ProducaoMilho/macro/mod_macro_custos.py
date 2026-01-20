class MacroCustos:
    """
    Módulo 6: Custos de Produção.
    """
    def calcular_margem_bruta(self, df, preco_saca_medio=60.0):
        # Producao (ton) * 1000 / 60kg = sacas
        # Receita = sacas * preco
        # Custo = custo_ha * area
        
        df['sacas_totais'] = (df['producao_mil_ton'] * 1000 * 1000) / 60
        df['receita_estimada_milhoes'] = (df['sacas_totais'] * preco_saca_medio) / 1e6
        df['custo_total_milhoes'] = (df['custo_producao_hectare_brl'] * df['area_plantada_mil_ha'] * 1000) / 1e6
        df['lucro_bruto_milhoes'] = df['receita_estimada_milhoes'] - df['custo_total_milhoes']
        return df
