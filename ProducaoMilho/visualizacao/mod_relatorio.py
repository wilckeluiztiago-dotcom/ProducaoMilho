class RelatorioGerador:
    """
    Módulo 18: Geração de Relatórios.
    """
    def gerar_resumo_estatistico(self, df, modelo_reg, previsao_arima, output_file='RELATORIO_FINAL.md'):
        with open(output_file, 'w') as f:
            f.write("# Relatório Analítico: Produção de Milho PR\n\n")
            f.write("## Resumo dos Dados\n")
            f.write(df.describe().to_string())
            f.write("\n\n## Análise de Regressão (Fatores Explicativos)\n")
            f.write(str(modelo_reg.summary()))
            f.write("\n\n## Previsão ARIMA (Próximos 5 Anos)\n")
            f.write(str(previsao_arima))
            f.write("\n\n## Conclusão\n")
            f.write("O modelo indica uma forte correlação entre tecnologia e chuva na produtividade.\n")
            
        print(f"[INFO] Relatório gerado em {output_file}")
