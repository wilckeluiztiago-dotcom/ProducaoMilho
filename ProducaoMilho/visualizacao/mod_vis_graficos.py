import matplotlib.pyplot as plt
import seaborn as sns
import os

class Visualizador:
    """
    Módulo 17: Geração de Gráficos.
    """
    def __init__(self, output_dir='output_plots'):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
        # Estilo "clean" porém profissional
        plt.style.use('bmh')

    def plotar_evolucao_producao(self, df):
        plt.figure(figsize=(10, 6))
        plt.plot(df['ano'], df['producao_mil_ton'], marker='o', label='Produção (mil ton)', color='green')
        plt.title('Evolução da Produção de Milho no Paraná')
        plt.xlabel('Ano')
        plt.ylabel('Produção (mil ton)')
        plt.grid(True)
        plt.legend()
        plt.savefig(os.path.join(self.output_dir, 'evolucao_producao.png'))
        plt.close()

    def plotar_regressao_chuva_produtividade(self, df):
        plt.figure(figsize=(10, 6))
        sns.regplot(x=df['precipitacao_media_mm'], y=df['produtividade_kg_ha'], color='blue')
        plt.title('Correlação: Chuva vs Produtividade')
        plt.xlabel('Precipitação Média (mm)')
        plt.ylabel('Produtividade (kg/ha)')
        plt.savefig(os.path.join(self.output_dir, 'correlacao_chuva_prod.png'))
        plt.close()

    def plotar_custo_vs_receita(self, df):
        plt.figure(figsize=(10, 6))
        bar_width = 0.35
        index = df['ano']
        plt.bar(index, df['receita_estimada_milhoes'], bar_width, label='Receita Estimada', color='blue', alpha=0.6)
        plt.bar(index + bar_width, df['custo_total_milhoes'], bar_width, label='Custo Total', color='red', alpha=0.6)
        plt.title('Comparativo Financeiro Estimado')
        plt.xlabel('Ano')
        plt.ylabel('Milhões de Reais')
        plt.legend()
        plt.savefig(os.path.join(self.output_dir, 'financeiro.png'))
        plt.close()
