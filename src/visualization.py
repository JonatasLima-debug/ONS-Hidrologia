
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


# Configuração visual padrão dos gráficos
sns.set_theme(
    style="whitegrid",
    context="notebook",
    palette="deep"
)


# Função auxiliar para validar colunas
def _validar_colunas(df, colunas):
    colunas_ausentes = [
        coluna for coluna in colunas
        if coluna not in df.columns
    ]

    if colunas_ausentes:
        raise ValueError(
            f"Colunas não encontradas: {colunas_ausentes}"
        )


# 1. Gráfico de linhas
def plotar_linhas(
    df,
    variavel,
    reservatorio,
    ree=None,
    coluna_data="din_instante",
    titulo=None,
    figsize=(14, 5)
):
    """
    Gera um gráfico de linha para analisar a evolução temporal
    de uma variável de um reservatório.
    """

    colunas_necessarias = [
        variavel,
        coluna_data,
        "nom_reservatorio",
        "id_reservatorio"
    ]

    if ree is not None:
        colunas_necessarias.append("nom_ree")

    _validar_colunas(df, colunas_necessarias)

    if not pd.api.types.is_numeric_dtype(df[variavel]):
        raise TypeError(
            f"A variável '{variavel}' não é numérica."
        )

    if not pd.api.types.is_datetime64_any_dtype(df[coluna_data]):
        raise TypeError(
            f"A coluna '{coluna_data}' precisa estar em formato datetime."
        )

    dados = df[
        (df["nom_reservatorio"] == reservatorio) |
        (df["id_reservatorio"] == reservatorio)
    ].copy()

    if ree is not None:
        dados = dados[dados["nom_ree"] == ree]

    if dados.empty:
        raise ValueError(
            "Nenhum registro encontrado para os filtros informados."
        )

    dados = dados.dropna(subset=[coluna_data, variavel])

    if dados.empty:
        raise ValueError(
            "Não existem valores válidos para construir o gráfico."
        )

    if dados[coluna_data].duplicated().any():
        raise ValueError(
            "Existem datas duplicadas para o reservatório selecionado."
        )

    dados = dados.sort_values(coluna_data)

    if titulo is None:
        titulo = f"{variavel} - {reservatorio}"

    fig, ax = plt.subplots(figsize=figsize)

    sns.lineplot(
        data=dados,
        x=coluna_data,
        y=variavel,
        ax=ax,
        linewidth=1.5
    )

    ax.set_title(titulo, fontsize=14, fontweight="bold")
    ax.set_xlabel("Data")
    ax.set_ylabel(variavel)

    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()

    plt.tight_layout()
    plt.show()

    return ax


# 2. Gráfico de barras
def plotar_barras(
    df,
    x,
    y=None,
    titulo=None,
    xlabel=None,
    ylabel=None,
    figsize=(10, 5),
    orientacao="vertical"
):
    """
    Gera um gráfico de barras.

    Quando y não é informado, apresenta a frequência de cada categoria
    de x.

    Quando y é informado, apresenta a média de y para cada categoria de x.

    A orientação pode ser vertical ou horizontal.
    """

    colunas = [x]

    if y is not None:
        colunas.append(y)

    _validar_colunas(df, colunas)

    if orientacao not in ["vertical", "horizontal"]:
        raise ValueError(
            "A orientação deve ser 'vertical' ou 'horizontal'."
        )

    dados = df.dropna(subset=colunas).copy()

    if dados.empty:
        raise ValueError(
            "Não existem dados válidos para construir o gráfico."
        )

    if y is not None:
        if not pd.api.types.is_numeric_dtype(dados[y]):
            raise TypeError(
                f"A variável '{y}' precisa ser numérica."
            )

    if titulo is None:
        titulo = f"Distribuição de {x}"

    fig, ax = plt.subplots(figsize=figsize)

    if orientacao == "vertical":

        if y is None:
            sns.countplot(
                data=dados,
                x=x,
                ax=ax
            )
            ylabel = ylabel or "Frequência"

        else:
            sns.barplot(
                data=dados,
                x=x,
                y=y,
                errorbar=None,
                ax=ax
            )
            ylabel = ylabel or f"Média de {y}"

        ax.set_xlabel(xlabel or x)
        ax.set_ylabel(ylabel)
        ax.grid(True, axis="y", alpha=0.3)

    else:

        if y is None:
            sns.countplot(
                data=dados,
                y=x,
                ax=ax
            )
            xlabel = xlabel or "Frequência"

        else:
            sns.barplot(
                data=dados,
                x=y,
                y=x,
                errorbar=None,
                ax=ax
            )
            xlabel = xlabel or f"Média de {y}"

        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel or x)
        ax.grid(True, axis="x", alpha=0.3)

    ax.set_title(titulo, fontsize=14, fontweight="bold")

    plt.tight_layout()
    plt.show()

    return ax


# 3. Boxplot
def plotar_boxplot(
    df,
    variavel,
    categoria=None,
    titulo=None,
    figsize=(10, 5)
):
    """
    Gera um boxplot para analisar a distribuição de uma variável.

    A categoria é opcional e permite comparar distribuições
    entre diferentes grupos.
    """

    colunas = [variavel]

    if categoria is not None:
        colunas.append(categoria)

    _validar_colunas(df, colunas)

    if not pd.api.types.is_numeric_dtype(df[variavel]):
        raise TypeError(
            f"A variável '{variavel}' precisa ser numérica."
        )

    dados = df.dropna(subset=colunas).copy()

    if dados.empty:
        raise ValueError(
            "Não existem dados válidos para construir o gráfico."
        )

    if titulo is None:
        titulo = f"Distribuição de {variavel}"

    fig, ax = plt.subplots(figsize=figsize)

    if categoria is None:
        sns.boxplot(
            data=dados,
            y=variavel,
            ax=ax
        )
    else:
        sns.boxplot(
            data=dados,
            x=categoria,
            y=variavel,
            ax=ax
        )

    ax.set_title(titulo, fontsize=14, fontweight="bold")
    ax.set_ylabel(variavel)

    if categoria is not None:
        ax.set_xlabel(categoria)
    else:
        ax.set_xlabel("")

    ax.grid(True, axis="y", alpha=0.3)

    plt.tight_layout()
    plt.show()

    return ax


# 4. Heatmap de correlação
def plotar_heatmap(
    df,
    variaveis=None,
    metodo="pearson",
    titulo="Matriz de correlação",
    figsize=(10, 8),
    anotacoes=True
):
    """
    Gera um heatmap para visualizar a correlação entre variáveis numéricas.

    Métodos disponíveis: pearson, spearman e kendall.
    """

    if variaveis is None:
        dados = df.select_dtypes(include="number")
    else:
        _validar_colunas(df, variaveis)
        dados = df[variaveis].copy()

        if not all(
            pd.api.types.is_numeric_dtype(dados[coluna])
            for coluna in dados.columns
        ):
            raise TypeError(
                "Todas as variáveis selecionadas precisam ser numéricas."
            )

    if dados.shape[1] < 2:
        raise ValueError(
            "São necessárias pelo menos duas variáveis numéricas."
        )

    correlacao = dados.corr(method=metodo)

    fig, ax = plt.subplots(figsize=figsize)

    sns.heatmap(
        correlacao,
        annot=anotacoes,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        vmin=-1,
        vmax=1,
        ax=ax
    )

    ax.set_title(titulo, fontsize=14, fontweight="bold")

    plt.tight_layout()
    plt.show()

    return ax


# 5. Gráfico de dispersão
def plotar_dispersao(
    df,
    x,
    y,
    hue=None,
    titulo=None,
    figsize=(9, 6)
):
    """
    Gera um gráfico de dispersão para analisar a relação
    entre duas variáveis numéricas.

    O parâmetro hue permite diferenciar grupos por categoria.
    """

    colunas = [x, y]

    if hue is not None:
        colunas.append(hue)

    _validar_colunas(df, colunas)

    for variavel in [x, y]:
        if not pd.api.types.is_numeric_dtype(df[variavel]):
            raise TypeError(
                f"A variável '{variavel}' precisa ser numérica."
            )

    dados = df.dropna(subset=colunas).copy()

    if dados.empty:
        raise ValueError(
            "Não existem dados válidos para construir o gráfico."
        )

    if titulo is None:
        titulo = f"Relação entre {x} e {y}"

    fig, ax = plt.subplots(figsize=figsize)

    sns.scatterplot(
        data=dados,
        x=x,
        y=y,
        hue=hue,
        alpha=0.6,
        ax=ax
    )

    ax.set_title(titulo, fontsize=14, fontweight="bold")
    ax.set_xlabel(x)
    ax.set_ylabel(y)

    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    return ax


# 6. Resumo de intervalos de valores ausentes
def resumir_intervalos_ausentes(
    df,
    variaveis,
    coluna_data="din_instante",
    coluna_id="id_reservatorio",
    coluna_nome="nom_reservatorio",
    coluna_tipo="tip_reservatorio"
):
    """
    Identifica sequências consecutivas de valores ausentes
    para cada reservatório e variável.

    Classificação temporal:
    - Pontual: intervalo com apenas um dia ausente.
    - Em bloco: intervalo com dois ou mais dias consecutivos.

    Retorna um DataFrame com um registro para cada intervalo.
    """

    colunas_necessarias = [
        coluna_data,
        coluna_id,
        coluna_nome,
        coluna_tipo
    ] + variaveis

    _validar_colunas(df, colunas_necessarias)

    if not pd.api.types.is_datetime64_any_dtype(df[coluna_data]):
        raise TypeError(
            f"A coluna '{coluna_data}' precisa estar em formato datetime."
        )

    if not variaveis:
        raise ValueError(
            "Informe pelo menos uma variável para analisar."
        )

    for variavel in variaveis:
        if not pd.api.types.is_numeric_dtype(df[variavel]):
            raise TypeError(
                f"A variável '{variavel}' precisa ser numérica."
            )

    if df[[coluna_data, coluna_id]].isna().any().any():
        raise ValueError(
            "Existem datas ou identificadores de reservatório ausentes."
        )

    if df.duplicated([coluna_id, coluna_data]).any():
        raise ValueError(
            "Existem datas duplicadas para algum reservatório."
        )

    colunas_resultado = [
        "id_reservatorio",
        "nom_reservatorio",
        "tip_reservatorio",
        "variavel",
        "data_inicio",
        "data_fim",
        "dias_ausentes",
        "padrao_temporal"
    ]

    resultados = []

    dados = df.sort_values(
        [coluna_id, coluna_data]
    ).copy()

    for (id_reservatorio, nome_reservatorio, tipo), grupo in (
        dados.groupby(
            [coluna_id, coluna_nome, coluna_tipo],
            dropna=False
        )
    ):

        grupo = grupo.sort_values(coluna_data).reset_index(drop=True)

        for variavel in variaveis:

            mascara = grupo[variavel].isna()

            # Identificar início de cada sequência de ausência.
            # Uma nova sequência começa quando:
            # - o valor anterior não era ausente; ou
            # - a diferença entre datas não é de exatamente um dia.

            diferenca_dias = grupo[coluna_data].diff().dt.days

            inicio_sequencia = (
                mascara
                & (
                    ~mascara.shift(fill_value=False)
                    | diferenca_dias.ne(1)
                )
            )

            identificador_sequencia = inicio_sequencia.cumsum()

            # Agrupar somente os registros ausentes
            ausentes = grupo.loc[mascara].copy()
            ausentes["_sequencia"] = identificador_sequencia[mascara]

            for _, intervalo in ausentes.groupby("_sequencia"):

                data_inicio = intervalo[coluna_data].min()
                data_fim = intervalo[coluna_data].max()
                dias_ausentes = len(intervalo)

                resultados.append({
                    "id_reservatorio": id_reservatorio,
                    "nom_reservatorio": nome_reservatorio,
                    "tip_reservatorio": tipo,
                    "variavel": variavel,
                    "data_inicio": data_inicio,
                    "data_fim": data_fim,
                    "dias_ausentes": dias_ausentes,
                    "padrao_temporal": (
                        "pontual"
                        if dias_ausentes == 1
                        else "em bloco"
                    )
                })

    return pd.DataFrame(
        resultados,
        columns=colunas_resultado
    )

#6. Plotar ausênicas temporais
def plotar_ausencias_temporais(
    df: pd.DataFrame,
    variavel: str,
    coluna_id: str = "id_reservatorio",
    coluna_nome: str = "nom_reservatorio",
    coluna_data: str = "din_instante",
    figsize: tuple = (16, 10)
):
    """
    Gera um mapa de calor das ausências de uma variável ao longo do tempo.

    Cada linha representa um reservatório e cada coluna representa uma data.
    Células destacadas indicam valores ausentes.
    """

    # Validar existência das colunas
    colunas = [coluna_id, coluna_nome, coluna_data, variavel]
    _validar_colunas(df, colunas)

    # Validar tipos de dados
    if not pd.api.types.is_numeric_dtype(df[variavel]):
        raise TypeError(f"A variável '{variavel}' precisa ser numérica.")

    if not pd.api.types.is_datetime64_any_dtype(df[coluna_data]):
        raise TypeError(
            f"A coluna '{coluna_data}' precisa estar no formato datetime."
        )

    # Verificar identificadores e datas ausentes
    if df[[coluna_id, coluna_data]].isna().any().any():
        raise ValueError("Existem identificadores ou datas ausentes.")

    # Verificar duplicidade de registros por reservatório e data
    if df.duplicated(subset=[coluna_id, coluna_data]).any():
        raise ValueError(
            "Existem registros duplicados para o mesmo reservatório e data."
        )

    # Criar identificação legível para cada reservatório
    dados = df.copy()

    dados["_reservatorio"] = (
        dados[coluna_id].astype(str)
        + " - "
        + dados[coluna_nome].astype(str)
    )

    # Construir matriz: reservatórios x datas
    matriz = dados.pivot(
        index="_reservatorio",
        columns=coluna_data,
        values=variavel
    )

    # Ordenar reservatórios e datas
    matriz = matriz.sort_index().sort_index(axis=1)

    # Converter valores em indicadores de ausência:
    # 1 = ausente; 0 = presente
    matriz_ausencias = matriz.isna().astype(int)

    # Criar figura: reservar espaço vertical suficiente para os rótulos.
    # Com muitos reservatórios, uma figura mais alta evita a sobreposição
    # dos nomes no eixo Y.
    altura = max(8, len(matriz_ausencias) * 0.22)

    fig, ax = plt.subplots(
        figsize=(figsize[0], altura)
    )

    sns.heatmap(
        matriz_ausencias,
        cmap="Reds",
        vmin=0,
        vmax=1,
        cbar_kws={
            "label": "Valor ausente",
            "ticks": [0.25, 0.75]
        },
        yticklabels=True,
        xticklabels=False,
        ax=ax
    )

    # Ajustar legenda da barra de cores
    colorbar = ax.collections[0].colorbar
    colorbar.set_ticklabels(["Presente", "Ausente"])

    # Marcar o início de cada mês no eixo horizontal
    datas = matriz_ausencias.columns

    posicoes_meses = [
        i + 0.5
        for i, data in enumerate(datas)
        if data.day == 1
    ]

    rotulos_meses = [
        data.strftime("%m/%Y")
        for data in datas
        if data.day == 1
    ]

    ax.set_xticks(posicoes_meses)
    ax.set_xticklabels(
        rotulos_meses,
        rotation=45,
        ha="right"
    )

    # Títulos e rótulos
    ax.set_title(
        f"Ausências temporais — {variavel}",
        fontsize=14,
        pad=15
    )

    ax.set_xlabel("Data")
    ax.set_ylabel("Reservatório")

    # Reduzir a fonte dos nomes para melhorar a leitura.
    ax.tick_params(axis="y", labelsize=7, pad=2)
    ax.tick_params(axis="x", labelsize=9)

    fig.tight_layout()

    return fig, ax
