# ONS-Hidrologia

Projeto de Ciência de Dados utilizando dados hidrológicos disponibilizados pelo Operador Nacional do Sistema Elétrico (ONS).

## Estrutura do projeto

```text
ONS-Hidrologia/
├── data/
│   └── raw/
├── docs/
├── notebooks/
├── reports/
├── src/
├── .gitignore
└── README.md
```

## Dados

Os dados utilizados neste projeto são provenientes do conjunto **Dados Hidrológicos - Reservatórios**, disponibilizado pelo ONS.

**Fonte:** Operador Nacional do Sistema Elétrico (ONS)
**Portal:** https://dados.ons.org.br/dataset/dados-hidrologicos-res
**Arquivo utilizado:** `DADOS_HIDROLOGICOS_RES_2025.csv`
**Data de download:** 2026-10-06
**Tamanho do arquivo:** 9.995.563 bytes
**SHA-256:** `D7BC25521369621D6120131B2ADF06AC3D335B18AD7145A140BF401654DC0D0F`
**Licença:** Creative Commons Atribuição

### Como obter os dados

O arquivo CSV deve ser baixado diretamente do portal oficial do ONS e colocado em:

```text
data/raw/
```

O arquivo bruto não é versionado no Git devido ao seu tamanho e está incluído no `.gitignore`.

Após o download, deve-se verificar se o arquivo corresponde ao seguinte SHA-256:

```text
D7BC25521369621D6120131B2ADF06AC3D335B18AD7145A140BF401654DC0D0F
```

## Tratamento dos dados

Os dados brutos não são modificados manualmente. A leitura, validação e preparação dos dados são realizadas por meio dos notebooks do projeto.

O arquivo de 2025 possui:

* 63.877 registros;
* 25 colunas;
* dados de 01/01/2025 a 31/12/2025;
* 175 reservatórios.

## Licença e atribuição

Os dados são disponibilizados pelo Operador Nacional do Sistema Elétrico (ONS) sob a licença **Creative Commons Atribuição**.

Fonte dos dados: ONS — Dados Hidrológicos - Reservatórios. Os dados foram obtidos do portal oficial e processados para fins acadêmicos neste projeto.

## Ambiente de desenvolvimento

O projeto utiliza um ambiente virtual Python (`.venv`) para manter suas dependências isoladas do ambiente global da máquina.

Versões utilizadas:

- Python 3.12.4
- pandas 3.0.6
- NumPy 2.5.3
- Jupyter 1.1.1

As dependências do projeto estão registradas no arquivo `requirements.txt`.