[Français](README.md) | [English](README.en.md) | **Português**

# Análise de Preços de Veículos Usados

**Pergunta:** o que faz variar o preço anunciado de um veículo usado?

Análise exploratória de **51.525 anúncios** publicados entre maio de 2018 e abril de 2019, com um aplicativo web interativo.

**[Abrir o aplicativo](https://analise-dados-veiculos.onrender.com/?lang=pt)** (hospedagem gratuita: o primeiro carregamento pode levar alguns minutos)

## Resultados

### 1. O odômetro pesa muito no preço
O preço mediano cai de $ 20.500 (0 a 50.000 no odômetro) para $ 4.500 (mais de 200.000).

![Preço mediano por valor do odômetro](images/price_by_odometer_pt.png)

### 2. Truck e pickup são os mais caros
O preço mediano é de $ 15.300 e $ 14.400, contra cerca de $ 6.000 para um sedan.

![Preço mediano por tipo de veículo](images/price_by_type_pt.png)

### 3. Os 4x4 são anunciados mais caros
A diferença no preço mediano é de 116% para pickup, 72% para truck e 22% para SUV.

![Preço mediano dos 4x4 e dos demais veículos](images/price_by_4wd_pt.png)

## Preparação dos dados

| Problema | Decisão |
|---|---|
| 798 anúncios a $ 1, a maioria de veículos recentes | Provável preço fictício: só os preços de $ 500 a $ 100.000 entram nos gráficos acima (1.086 anúncios removidos, ou 2,1%) |
| `is_4wd` só contém 1 ou valor vazio | Vazio interpretado como "não é 4x4" |
| `model_year` e `cylinders` ausentes | Mediana por modelo |
| `odometer` ausente | Notebook: mediana por modelo e ano. Gráficos acima: anúncios sem odômetro ficam fora do primeiro gráfico |
| `paint_color` ausente | Categoria `unknown` |

## Limitações

- São preços pedidos, não preços de venda.
- As diferenças mostram associação, não causa. A idade e o estado dos veículos também influenciam.
- O arquivo não informa a moeda nem a unidade do odômetro.

## Ferramentas

Python, pandas, Plotly Express, Matplotlib, Streamlit, Jupyter Notebook

## Estrutura

```
app.py                       Aplicativo Streamlit
notebooks/EDA.ipynb          Limpeza e análise exploratória
scripts/generate_charts.py   Gráficos desta página
vehicles.csv                 Dados
```

## Execução

```bash
pip install -r requirements.txt matplotlib
streamlit run app.py
python scripts/generate_charts.py
```

---
Projeto de Jorge Manoel Serafim, realizado na formação em análise de dados da TripleTen.
