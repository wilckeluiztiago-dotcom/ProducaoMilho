# Modelo Matemático da Produção de Milho no Paraná

**Autor:** Luiz Tiago Wilcke  
**Versão:** 1.0  
**Linguagem:** Python  

## Visão Geral
Este projeto implementa um sistema modular de modelagem matemática e estatística para analisar a produção de milho no estado do Paraná. O sistema integra dados climáticos, inputs macroeconômicos e estatística avançada para entender os vetores de produtividade e prever safras futuras.

## Estrutura do Projeto (18 Módulos)
O sistema é dividido em 5 camadas principais:

1. **Camada de Dados (`data/`)**: Coleta, processamento e armazenamento de dados reais (CONAB, INMET).
2. **Camada Macroeconômica (`macro/`)**: Análise de câmbio, inflação, custos e mercado externo (CBOT).
3. **Camada Ambiental (`ambiente/`)**: Precipitação, temperatura (GDD), solo e risco climático.
4. **Camada Estatística (`estatistica/`)**: Séries temporais (ARIMA), Regressão Linear Múltipla, Estatística Espacial e de Volatilidade.
5. **Visualização (`visualizacao/`)**: Geração de gráficos e relatórios automatizados.

## Fundamentação Matemática

### 1. Modelo de Regressão Linear Múltipla
A produtividade ($Y_{prod}$) é modelada como função da precipitação ($X_{chuva}$), tecnologia ($X_{ano}$) e custos ($X_{custo}$):

$$ Y_{prod} = \beta_0 + \beta_1 X_{chuva} + \beta_2 X_{ano} + \beta_3 X_{custo} + \epsilon $$

### 2. Índice Padronizado de Precipitação (SPI Simplificado)
Para analisar seca ou excesso de chuvas:

$$ SPI = \frac{X_i - \mu}{\sigma} $$

Onde $\mu$ é a média histórica e $\sigma$ o desvio padrão.

### 3. Growing Degree Days (GDD)
Acúmulo térmico para desenvolvimento da planta:

$$ GDD = \sum \max \left( \frac{T_{max} + T_{min}}{2} - T_{base}, 0 \right) $$

### 4. Modelo ARIMA (AutoRegressive Integrated Moving Average)
Para previsão de safra futura ($Y_t$):

$$ Y_t = c + \phi_1 Y_{t-1} + \dots + \phi_p Y_{t-p} + \theta_1 \epsilon_{t-1} + \dots + \theta_q \epsilon_{t-q} + \epsilon_t $$

## Como Executar

1. Instale as dependências:
   ```bash
   pip install pandas numpy matplotlib seaborn statsmodels scipy
   ```

2. Execute o script principal:
   ```bash
   python main.py
   ```

3. Verifique os resultados:
   - Gráficos gerados na pasta `output_plots/`
   - Relatório estatístico em `RELATORIO_FINAL.md`
   - Dados consolidados em `output_data/dataset_consolidado_milho_pr.csv`

## Dados Utilizados
Os dados baseiam-se nas séries históricas da **CONAB (Companhia Nacional de Abastecimento)** para área e produção, e médias climatológicas do **INMET** para o estado do Paraná.

---
*Desenvolvido por Luiz Tiago Wilcke, com foco em Estatística Avançada e Modelagem Agrícola.*
