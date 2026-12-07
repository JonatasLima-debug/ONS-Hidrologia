# Documentação das funções de visualização

Este documento reúne os parâmetros das funções disponíveis em
`src/visualization.py`, explica o que cada um controla e apresenta
exemplos de uso.

## Orientações gerais

As funções recebem um DataFrame do pandas, normalmente chamado `df`, e
geram o gráfico com Matplotlib e Seaborn.

-   **Parâmetros obrigatórios** precisam ser informados na chamada da
    função.
-   **Parâmetros opcionais** possuem um valor padrão e só precisam ser
    informados quando você quiser alterar esse comportamento.
-   `figsize` define o tamanho da figura no formato `(largura, altura)`,
    em polegadas.
-   `titulo` altera o título do gráfico.
-   As funções exibem o gráfico com `plt.show()` e retornam o objeto
    `ax` (eixo do Matplotlib), que pode ser usado para ajustes
    adicionais.

Antes de usar as funções em um notebook, importe o módulo:

``` python
import src.visualization as visualization
```

------------------------------------------------------------------------

## 1. `plotar_linhas()`

Gera um gráfico de linhas para observar a evolução de uma variável ao
longo do tempo para um reservatório.

### Parâmetros

  ----------------------------------------------------------------------------------
  Parâmetro                 Obrigatório? Padrão             Significado
  ---------------- --------------------- ------------------ ------------------------
  `df`                               Sim ---                DataFrame que contém os
                                                            dados.

  `variavel`                         Sim ---                Nome da coluna numérica
                                                            que será representada no
                                                            eixo Y. Ex.:
                                                            `"val_volumeutilcon"`.

  `reservatorio`                     Sim ---                Nome ou identificador do
                                                            reservatório que será
                                                            filtrado. A função
                                                            compara o valor
                                                            informado com
                                                            `nom_reservatorio` e
                                                            `id_reservatorio`.

  `ree`                              Não `None`             Filtra adicionalmente os
                                                            registros pela REE,
                                                            usando a coluna
                                                            `nom_ree`. Informe o
                                                            nome da REE, se desejar
                                                            esse filtro.

  `coluna_data`                      Não `"din_instante"`   Nome da coluna que
                                                            contém as
                                                            datas/horários. Precisa
                                                            estar em formato
                                                            datetime.

  `titulo`                           Não `None`             Título personalizado. Se
                                                            omitido, é criado a
                                                            partir do nome da
                                                            variável e do
                                                            reservatório.

  `figsize`                          Não `(14, 5)`          Dimensões da figura:
                                                            largura e altura, em
                                                            polegadas.
  ----------------------------------------------------------------------------------

### Exemplo

``` python
ax = visualization.plotar_linhas(
    df=df,
    variavel="val_volumeutilcon",
    reservatorio="ITAPEBI",
    ree="NORDESTE",
    titulo="Evolução do Volume Útil - ITAPEBI",
    figsize=(14, 5)
)
```

**Quando usar:** para acompanhar mudanças de uma variável ao longo do
tempo, identificar tendências, oscilações, períodos sem variação e
possíveis rupturas na série.

**Atenção:** a função gera um gráfico para um único reservatório. Ela
verifica se existem datas duplicadas para o reservatório filtrado e
apresenta erro caso encontre duplicatas.

------------------------------------------------------------------------

## 2. `plotar_barras()`

Gera um gráfico de barras. Seu comportamento depende de `y`:

-   Se `y=None`, mostra a **frequência** de cada categoria de `x`.
-   Se `y` for informado, mostra a **média de `y`** para cada categoria
    de `x`.

### Parâmetros

  ----------------------------------------------------------------------------------
  Parâmetro                 Obrigatório? Padrão           Significado
  ---------------- --------------------- ---------------- --------------------------
  `df`                               Sim ---              DataFrame que contém os
                                                          dados.

  `x`                                Sim ---              Coluna que define as
                                                          categorias agrupadas no
                                                          gráfico.

  `y`                                Não `None`           Coluna numérica cuja média
                                                          será calculada para cada
                                                          categoria de `x`. Se
                                                          omitida, a função conta os
                                                          registros de cada
                                                          categoria.

  `titulo`                           Não `None`           Título personalizado. Se
                                                          omitido, usa
                                                          `"Distribuição de {x}"`.

  `xlabel`                           Não `None`           Texto personalizado do
                                                          eixo X.

  `ylabel`                           Não `None`           Texto personalizado do
                                                          eixo Y.

  `figsize`                          Não `(10, 5)`        Dimensões da figura:
                                                          largura e altura, em
                                                          polegadas.

  `orientacao`                       Não `"vertical"`     Orientação das barras.
                                                          Aceita `"vertical"` ou
                                                          `"horizontal"`.
  ----------------------------------------------------------------------------------

### Exemplo A --- contar registros por categoria

``` python
ax = visualization.plotar_barras(
    df=df,
    x="nom_ree",
    titulo="Quantidade de registros por REE",
    xlabel="REE",
    ylabel="Quantidade de registros",
    orientacao="horizontal",
    figsize=(10, 7)
)
```

### Exemplo B --- comparar a média de uma variável por categoria

``` python
ax = visualization.plotar_barras(
    df=df,
    x="nom_ree",
    y="val_volumeutilcon",
    titulo="Volume útil médio por REE",
    xlabel="Volume útil médio",
    ylabel="REE",
    orientacao="horizontal",
    figsize=(10, 7)
)
```

**Quando usar:** para comparar quantidades entre categorias ou comparar
a média de uma variável numérica entre grupos.

**Atenção:** quando `y` é informado, a função calcula a média; ela não
apresenta a soma nem os valores individuais. Se houver muitas
categorias, prefira a orientação horizontal e avalie se o gráfico
continua legível.

------------------------------------------------------------------------

## 3. `plotar_boxplot()`

Gera um boxplot para visualizar a distribuição de uma variável numérica.
Pode apresentar uma distribuição geral ou comparar a distribuição entre
categorias.

### Parâmetros

  -----------------------------------------------------------------------------------------
  Parâmetro                 Obrigatório? Padrão           Significado
  ---------------- --------------------- ---------------- ---------------------------------
  `df`                               Sim ---              DataFrame que contém os dados.

  `variavel`                         Sim ---              Coluna numérica cuja distribuição
                                                          será analisada.

  `categoria`                        Não `None`           Coluna categórica usada para
                                                          separar a distribuição em grupos.
                                                          Se omitida, é exibido um único
                                                          boxplot com todos os registros
                                                          válidos.

  `titulo`                           Não `None`           Título personalizado. Se omitido,
                                                          usa
                                                          `"Distribuição de {variavel}"`.

  `figsize`                          Não `(10, 5)`        Dimensões da figura: largura e
                                                          altura, em polegadas.
  -----------------------------------------------------------------------------------------

### Exemplo A --- distribuição geral

``` python
ax = visualization.plotar_boxplot(
    df=df,
    variavel="val_volumeutilcon",
    titulo="Distribuição do Volume Útil dos Reservatórios",
    figsize=(10, 6)
)
```

### Exemplo B --- comparar grupos

``` python
ax = visualization.plotar_boxplot(
    df=df,
    variavel="val_volumeutilcon",
    categoria="nom_ree",
    titulo="Distribuição do Volume Útil por REE",
    figsize=(12, 6)
)
```

**Como interpretar:** a linha dentro da caixa representa a mediana; a
caixa representa o intervalo entre o primeiro e o terceiro quartis; os
pontos fora dos limites dos bigodes podem indicar observações extremas
segundo a regra do boxplot.

**Quando usar:** para observar dispersão, assimetria, diferenças entre
grupos e possíveis valores extremos. Um ponto sinalizado como extremo
pelo boxplot não deve ser automaticamente considerado erro.

------------------------------------------------------------------------

## 4. `plotar_heatmap()`

Gera um mapa de calor da matriz de correlação entre variáveis numéricas.

### Parâmetros

  ----------------------------------------------------------------------------------
  Parâmetro                 Obrigatório? Padrão                     Significado
  ---------------- --------------------- -------------------------- ----------------
  `df`                               Sim ---                        DataFrame que
                                                                    contém os dados.

  `variaveis`                        Não `None`                     Lista com os
                                                                    nomes das
                                                                    colunas que
                                                                    participarão da
                                                                    correlação. Se
                                                                    omitida, a
                                                                    função seleciona
                                                                    todas as colunas
                                                                    numéricas do
                                                                    DataFrame.

  `metodo`                           Não `"pearson"`                Método de
                                                                    correlação.
                                                                    Aceita
                                                                    `"pearson"`,
                                                                    `"spearman"` ou
                                                                    `"kendall"`.

  `titulo`                           Não `"Matriz de correlação"`   Título exibido
                                                                    no gráfico.

  `figsize`                          Não `(10, 8)`                  Dimensões da
                                                                    figura: largura
                                                                    e altura, em
                                                                    polegadas.

  `anotacoes`                        Não `True`                     Define se os
                                                                    coeficientes
                                                                    numéricos serão
                                                                    escritos dentro
                                                                    das células do
                                                                    mapa.
  ----------------------------------------------------------------------------------

### Exemplo

``` python
ax = visualization.plotar_heatmap(
    df=df,
    variaveis=[
        "val_nivelmontante",
        "val_niveljusante",
        "val_volumeutilcon",
        "val_vazaoafluente",
        "val_vazaodefluente"
    ],
    metodo="pearson",
    titulo="Correlação entre Variáveis Hidrológicas",
    figsize=(10, 8),
    anotacoes=True
)
```

### Métodos de correlação

-   **Pearson:** mede a associação linear entre duas variáveis. É
    sensível a valores extremos.
-   **Spearman:** calcula a associação com base nas posições (ranks) dos
    valores; pode identificar relações monotônicas que não sejam
    lineares.
-   **Kendall:** também avalia associação ordinal, usando concordância
    entre pares de observações.

Os coeficientes variam de `-1` a `1`:

-   Próximo de `1`: associação positiva.
-   Próximo de `-1`: associação negativa.
-   Próximo de `0`: pouca ou nenhuma associação segundo o método
    utilizado.

**Quando usar:** para explorar relações entre variáveis numéricas e
identificar pares que merecem investigação.

**Atenção:** correlação não demonstra causalidade. Se o DataFrame reunir
vários reservatórios, diferenças de escala e comportamento entre eles
podem influenciar as correlações. Interprete o resultado considerando
como os dados foram agrupados.

------------------------------------------------------------------------

## 5. `plotar_dispersao()`

Gera um gráfico de dispersão para observar a relação entre duas
variáveis numéricas. Opcionalmente, usa uma terceira coluna para
diferenciar grupos por cor.

### Parâmetros

  --------------------------------------------------------------------------------------
  Parâmetro                 Obrigatório? Padrão           Significado
  ---------------- --------------------- ---------------- ------------------------------
  `df`                               Sim ---              DataFrame que contém os dados.

  `x`                                Sim ---              Coluna numérica representada
                                                          no eixo X.

  `y`                                Sim ---              Coluna numérica representada
                                                          no eixo Y.

  `hue`                              Não `None`           Coluna categórica usada para
                                                          diferenciar grupos por cores.

  `titulo`                           Não `None`           Título personalizado. Se
                                                          omitido, usa
                                                          `"Relação entre {x} e {y}"`.

  `figsize`                          Não `(9, 6)`         Dimensões da figura: largura e
                                                          altura, em polegadas.
  --------------------------------------------------------------------------------------

### Exemplo A --- relação entre duas variáveis

``` python
ax = visualization.plotar_dispersao(
    df=df,
    x="val_volumeutilcon",
    y="val_vazaoafluente",
    titulo="Relação entre Volume Útil e Vazão Afluente",
    figsize=(10, 6)
)
```

### Exemplo B --- diferenciar grupos por cor

``` python
ax = visualization.plotar_dispersao(
    df=df,
    x="val_volumeutilcon",
    y="val_vazaoafluente",
    hue="nom_ree",
    titulo="Volume Útil e Vazão Afluente por REE",
    figsize=(10, 6)
)
```

**Quando usar:** para observar associação entre duas variáveis,
agrupamentos, padrões, dispersão e possíveis observações isoladas.

**Atenção:** se os dados de muitos reservatórios forem reunidos,
diferenças de escala entre eles podem dominar o gráfico. Para investigar
um reservatório específico, filtre o DataFrame antes de chamar a função:

``` python
df_itapebi = df[df["nom_reservatorio"] == "ITAPEBI"]

ax = visualization.plotar_dispersao(
    df=df_itapebi,
    x="val_volumeutilcon",
    y="val_vazaoafluente",
    titulo="Volume Útil e Vazão Afluente - ITAPEBI"
)
```

------------------------------------------------------------------------

## Resumo rápido: qual função escolher?

  -----------------------------------------------------------------------
  Objetivo da análise                 Função
  ----------------------------------- -----------------------------------
  Acompanhar uma variável ao longo do `plotar_linhas()`
  tempo para um reservatório          

  Contar registros por categoria ou   `plotar_barras()`
  comparar médias entre categorias    

  Analisar a distribuição de uma      `plotar_boxplot()`
  variável ou comparar distribuições  
  entre grupos                        

  Examinar correlações entre várias   `plotar_heatmap()`
  variáveis numéricas                 

  Investigar a relação entre duas     `plotar_dispersao()`
  variáveis numéricas                 
  -----------------------------------------------------------------------

## Observações sobre validações

As funções realizam algumas verificações antes de gerar os gráficos:

-   Confirmam se as colunas solicitadas existem no DataFrame.
-   Verificam se as variáveis que precisam ser numéricas possuem tipo
    numérico.
-   Removem, para a construção do gráfico, as linhas que possuem valores
    ausentes nas colunas utilizadas.
-   Em `plotar_linhas()`, verificam se a coluna temporal está em formato
    datetime e se há datas duplicadas após o filtro do reservatório.

Essas operações servem à visualização. A remoção de linhas com valores
ausentes ocorre em uma cópia dos dados dentro da função e não altera o
DataFrame original.
