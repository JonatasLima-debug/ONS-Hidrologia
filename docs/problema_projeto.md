# Definição do problema

## Contexto

O conjunto de dados utilizado neste projeto contém informações hidrológicas de reservatórios do Sistema Interligado Nacional (SIN), disponibilizadas pelo Operador Nacional do Sistema Elétrico (ONS).

Entre as variáveis disponíveis estão informações relacionadas aos níveis dos reservatórios, volumes, vazões afluentes, vazões turbinadas, vazões vertidas e outras medidas hidrológicas.

O objetivo é identificar um problema de Ciência de Dados que possa ser estudado utilizando essas informações e que seja adequado à aplicação posterior de técnicas de Machine Learning.

## Possíveis problemas

### 1. Previsão da vazão afluente

A variável `val_vazaoafluente` representa a vazão de água que chega ao reservatório.

Um possível problema consiste em utilizar os valores históricos e outras informações disponíveis para prever a vazão afluente futura de um reservatório.

**Tipo de problema:** regressão.

**Possível objetivo:** prever a vazão afluente do próximo período utilizando informações históricas.

**Vantagens:**

* possui relação direta com a dinâmica hidrológica dos reservatórios;
* permite trabalhar com séries temporais;
* possibilita a criação de variáveis defasadas (lags) e estatísticas móveis;
* apresenta potencial para aplicação de modelos de regressão.

**Cuidados:**

* os dados possuem natureza temporal, portanto a divisão entre treino e teste não deve ser aleatória;
* é necessário evitar o uso de informações futuras na criação das variáveis preditoras;
* a distribuição da vazão pode variar entre diferentes reservatórios.

### 2. Previsão do nível montante

A variável `val_nivelmontante` representa o nível da água a montante do reservatório.

Um possível problema seria prever o nível futuro do reservatório utilizando seu histórico e outras variáveis disponíveis.

**Tipo de problema:** regressão.

**Vantagens:**

* possui comportamento temporal;
* pode apresentar dependência com o volume armazenado e as vazões;
* permite estudar relações entre diferentes variáveis hidrológicas.

**Cuidados:**

* algumas variáveis disponíveis podem estar diretamente relacionadas ao nível futuro, causando vazamento de informação;
* é necessário avaliar a qualidade e a variabilidade dos dados por reservatório.

### 3. Previsão do volume útil

A variável `val_volumeutilcon` representa o volume útil do reservatório.

Um possível problema seria prever a evolução futura do volume útil a partir de informações históricas.

**Tipo de problema:** regressão.

**Vantagens:**

* possui comportamento temporal;
* está diretamente relacionado à disponibilidade de água armazenada;
* permite analisar a influência das vazões de entrada e saída.

**Cuidados:**

* o volume possui forte dependência temporal;
* variáveis de vazão observadas no mesmo período podem introduzir informações que não estariam disponíveis no momento da previsão;
* diferenças de capacidade entre os reservatórios devem ser consideradas.

### 4. Previsão da vazão turbinada

A variável `val_vazaoturbinada` representa a vazão utilizada pelas turbinas das usinas.

Um possível problema seria prever a vazão turbinada futura utilizando o histórico de operação e as condições hidrológicas.

**Tipo de problema:** regressão.

**Cuidados:**

* a variável pode depender de decisões operacionais e não apenas de condições hidrológicas;
* fatores externos não presentes no dataset podem influenciar a operação das usinas;
* o modelo pode ter dificuldade para representar decisões operacionais que não estejam registradas nas variáveis disponíveis.

### 5. Previsão da vazão vertida

A variável `val_vazaovertida` representa a vazão liberada pelo vertedouro.

Pode-se investigar a possibilidade de prever a ocorrência ou magnitude de vertimento.

**Tipo de problema:** classificação ou regressão.

**Cuidados:**

* a variável pode apresentar muitos valores iguais a zero;
* para classificação, seria necessário definir claramente a ocorrência de vertimento;
* para regressão, a concentração de valores em zero pode dificultar o treinamento de modelos convencionais.

## Comparação

| Problema        | Variável-alvo        | Tipo                    | Principal vantagem                       | Principal dificuldade                              |
| --------------- | -------------------- | ----------------------- | ---------------------------------------- | -------------------------------------------------- |
| Vazão afluente  | `val_vazaoafluente`  | Regressão               | Forte relação com a dinâmica hidrológica | Série temporal e variabilidade entre reservatórios |
| Nível montante  | `val_nivelmontante`  | Regressão               | Variável temporal e hidrológica          | Possível vazamento de informação                   |
| Volume útil     | `val_volumeutilcon`  | Regressão               | Relacionado à disponibilidade hídrica    | Forte dependência temporal                         |
| Vazão turbinada | `val_vazaoturbinada` | Regressão               | Permite estudar operação das usinas      | Influência de decisões operacionais                |
| Vazão vertida   | `val_vazaovertida`   | Classificação/Regressão | Permite estudar eventos de vertimento    | Grande quantidade potencial de zeros               |

## Problema escolhido

Como problema principal do projeto, será investigada a **previsão da vazão afluente dos reservatórios**.

A variável-alvo será:

```text
val_vazaoafluente
```

O problema será tratado inicialmente como uma tarefa de **regressão temporal**, buscando estimar valores futuros da vazão afluente a partir de informações históricas disponíveis.

A definição final das variáveis preditoras será realizada após a análise exploratória dos dados. Essa etapa será importante para identificar padrões temporais, valores ausentes, distribuição das variáveis, diferenças entre reservatórios e possíveis relações entre as variáveis.

## Metodologia prevista

Por se tratar de dados temporais, os conjuntos de treinamento, validação e teste deverão respeitar a ordem cronológica dos registros.

Também serão avaliadas variáveis derivadas, como:

* valores defasados da vazão afluente;
* médias móveis;
* medidas temporais;
* outras variáveis disponíveis no dataset que possam estar disponíveis no momento da previsão.

Será necessário evitar vazamento de informação, garantindo que nenhuma variável utilizada como entrada contenha informações posteriores ao instante em que a previsão seria realizada.
