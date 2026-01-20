import sys
import os
import warnings
warnings.filterwarnings("ignore")

# Adiciona diretórios ao path
sys.path.append(os.getcwd())

from data.mod_coleta_dados import ColetorDados
from data.mod_processamento_dados import ProcessadorDados
from data.mod_armazenamento import ArmazenadorDados

from macro.mod_macro_cambio import MacroCambio
from macro.mod_macro_inflacao import MacroInflacao
from macro.mod_macro_custos import MacroCustos
from macro.mod_macro_mercado_externo import MacroMercadoExterno

from ambiente.mod_amb_precipitacao import AmbientePrecipitacao
from ambiente.mod_amb_temperatura import AmbienteTemperatura
from ambiente.mod_amb_solo import AmbienteSolo
from ambiente.mod_amb_risco_climatico import AmbienteRiscoClimatico

from estatistica.mod_estat_series_temporais import EstatisticaSeriesTemporais
from estatistica.mod_estat_regressao import EstatisticaRegressao
from estatistica.mod_estat_espacial import EstatisticaEspacial
from estatistica.mod_estat_produtividade import EstatisticaProdutividade
from estatistica.mod_estat_volatilidade import EstatisticaVolatilidade

from visualizacao.mod_vis_graficos import Visualizador
from visualizacao.mod_relatorio import RelatorioGerador

def main():
    print("=== Iniciando Modelo Matemático de Produção de Milho (Paraná) ===")
    
    # 1. Coleta
    coletor = ColetorDados()
    df_prod = coletor.obter_dados_producao()
    df_clima = coletor.obter_dados_climaticos_resumo()
    df_macro = coletor.obter_dados_macroeconomicos()
    
    # 2. Processamento
    processador = ProcessadorDados()
    df = processador.unificar_datasets(df_prod, df_clima, df_macro)
    df = processador.calcular_variaveis_derivadas(df)
    
    # Macro updates (Inflação e Custos)
    macro_inf = MacroInflacao()
    df = macro_inf.deflacionar_custos(df)
    
    macro_custos = MacroCustos()
    df = macro_custos.calcular_margem_bruta(df)
    
    # 3. Análises Ambientais
    amb_rain = AmbientePrecipitacao()
    spi = amb_rain.calcular_spi(df['precipitacao_media_mm'])
    df['spi_chuva'] = spi
    
    amb_temp = AmbienteTemperatura()
    df['gdd_estimado'] = df['temperatura_media_c'].apply(lambda x: amb_temp.estimar_gdd_safra(x))
    
    # 4. Estatística
    estat_reg = EstatisticaRegressao()
    modelo_regressao = estat_reg.ajustar_modelo_explicativo(df)
    
    estat_ts = EstatisticaSeriesTemporais()
    previsao, aic = estat_ts.prever_producao_arima(df['producao_mil_ton'])
    
    estat_prod = EstatisticaProdutividade()
    ganho_genetico = estat_prod.calcular_tendencia_genetica(df)
    print(f"Ganho genético estimado: {ganho_genetico:.2f} kg/ha/ano")
    
    estat_espacial = EstatisticaEspacial()
    dist_regional = estat_espacial.simular_variabilidade_regional(df['producao_mil_ton'].iloc[-1])
    print("Distribuição Regional (Última Safra):", dist_regional)
    
    # 5. Visualização e Relatório
    visualizador = Visualizador()
    visualizador.plotar_evolucao_producao(df)
    visualizador.plotar_regressao_chuva_produtividade(df)
    visualizador.plotar_custo_vs_receita(df)
    
    relatorio = RelatorioGerador()
    relatorio.gerar_resumo_estatistico(df, modelo_regressao, previsao)
    
    # Salvar dados finais
    armazenador = ArmazenadorDados()
    armazenador.salvar_csv(df, 'dataset_consolidado_milho_pr')
    
    print("=== Execução Concluída com Sucesso ===")

if __name__ == "__main__":
    main()
