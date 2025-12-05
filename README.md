# Projeto ETL com Python e Pandas

Projeto completo de ETL (Extração, Transformação e Carga) utilizando dados de telecomunicações, com foco em limpeza, tratamento de valores ausentes e padronização de dados.

## Descrição

Este projeto demonstra o processo completo de ETL aplicado a um dataset de telecomunicações, incluindo:
- **Extração:** Leitura de arquivos CSV e Excel
- **Transformação:** Limpeza, tratamento de valores ausentes, conversão de tipos e tratamento de outliers
- **Carga:** Geração de um dataset final pronto para análise exploratória ou modelagem

## Tecnologias

- Python 3
- Pandas
- NumPy
- Jupyter Notebook

## Dataset

O dataset contém informações de sessões de telecomunicações com 55 colunas, incluindo:
- Identificadores de sessão (Bearer Id, IMSI, MSISDN, IMEI)
- Dados temporais (Start, End, Duration)
- Métricas de rede (RTT, Throughput, TCP Retransmission)
- Consumo de dados por aplicação (YouTube, Netflix, Gaming, Social Media, etc.)

## Funcionalidades

### 1. Carregamento e Inspeção
- Importação de dados CSV com tratamento de valores ausentes
- Análise exploratória inicial (shape, info, describe)
- Comparação com dicionário de dados

### 2. Limpeza de Dados
- Identificação e análise de valores ausentes
- Remoção de colunas com mais de 30% de missing values
- Renomeação de colunas para padronização

### 3. Tratamento de Valores Ausentes
- **Backward Fill:** Preenchimento reverso para colunas TCP
- **Forward Fill:** Preenchimento progressivo para métricas RTT
- **Imputação com valores:** Categoria "unknown" para variáveis categóricas
- **Remoção de linhas:** Drop de registros com dados críticos faltantes

### 4. Conversão de Tipos
- Conversão de datas (datetime)
- Padronização de strings
- Conversão de IDs para inteiros
- Validação de consistência entre colunas

### 5. Tratamento de Outliers
- Detecção usando método IQR (Interquartile Range)
- Substituição de outliers pelos valores das cercas (fences)
- Análise de skewness e distribuição

## Como executar

1. Clone o repositório
2. Instale as dependências:
   ```bash
   pip install pandas numpy jupyter
   ```
3. Configure o caminho dos módulos personalizados em `sys.path`
4. Execute o notebook:
   ```bash
   jupyter notebook Projeto01.ipynb
   ```

## Estrutura do Projeto

```
projeto-etl-telecomunicacoes/
│
├── Projeto01.ipynb              # Notebook principal
├── dataset.csv                  # Dataset original
├── Dicionario.xlsx              # Dicionário de dados
├── dataset_clean.csv            # Dataset processado
│
└── modulos/
    ├── estrategias.py           # Funções de tratamento
    ├── estrategia2_corrigido.py # Funções de conversão
    └── estrategia3.py           # Classe TrataOutlier
```

## Módulos Personalizados

### estrategias.py
- `func_calc_percentual_valores_ausentes()` - Calcula % total de missing values
- `func_calc_percentual_valores_ausentes_coluna()` - Análise por coluna
- `func_calc_percentual_valores_ausentes_linha()` - Análise por linha
- `fix_missing_bfill()` - Backward fill
- `fix_missing_ffill()` - Forward fill
- `fix_missing_value()` - Imputação com valor específico
- `drop_rows_with_missing_values()` - Remove linhas com NaN
- `drop_columns()` - Remove colunas
- `drop_duplicates()` - Remove duplicatas
- `multiply_by_factor()` - Multiplicação por fator

### estrategia2_corrigido.py
- `convert_to_datetime()` - Conversão para datetime
- `convert_to_string()` - Conversão para string
- `convert_to_int()` - Conversão para inteiro

### estrategia3.py
- Classe `TrataOutlier`:
  - `get_overview()` - Visão geral de outliers
  - `replace_outliers_with_fences()` - Substitui outliers

## Resultados do ETL

### Dados Iniciais
- **Linhas:** 150.001
- **Colunas:** 55
- **Missing values:** 12.72%

### Dados Finais
- **Linhas:** 146.887
- **Colunas:** 46
- **Missing values:** 0%
- **Outliers tratados:** Sim

### Transformações Principais
1. Removidas 8 colunas com >30% missing values
2. Tratados valores ausentes em 33 colunas
3. Removidas 3.114 linhas com dados críticos faltantes
4. Eliminados outliers em 37 colunas numéricas
5. Convertidos tipos de dados para otimização

## Insights do Processo

- **Coluna de Duração:** Identificada inconsistência entre `Dur(s)` e `Dur(ms)` - mantida apenas `Dur(ms)` por maior precisão
- **Outliers:** Colunas de throughput e percentuais apresentaram alto índice de outliers (>10%)
- **Dados Categóricos:** Handset Manufacturer e Handset Type tiveram 6.37% de valores ausentes tratados com "unknown"

## Próximos Passos

- [ ] Análise exploratória avançada
- [ ] Engenharia de features
- [ ] Modelagem preditiva
- [ ] Visualizações e dashboards
- [ ] Análise de séries temporais

## Autor

Alef Felipe dos Santos Silva

- Email: aleffelipe760@gmail.com
- LinkedIn: [Adicione seu link do LinkedIn aqui]