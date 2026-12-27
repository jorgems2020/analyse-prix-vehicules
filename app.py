import pandas as pd
import plotly.express as px
import streamlit as st

# Textos do aplicativo em cada idioma
LANGUAGES = {'fr': 'Français', 'en': 'English', 'pt': 'Português'}

TEXTS = {
    'fr': {
        'title': "Analyse des prix de véhicules d'occasion",
        'intro': 'Choisissez un graphique dans le menu de gauche.',
        'hist_button': 'Histogramme des prix',
        'hist_title': 'Distribution des prix des véhicules',
        'scatter_button': 'Nuage de points',
        'scatter_title': 'Relation entre le compteur et le prix',
        'price': 'Prix',
        'count': 'Nombre de véhicules',
        'odometer': 'Compteur',
    },
    'en': {
        'title': 'Used Vehicle Price Analysis',
        'intro': 'Choose a chart from the menu on the left.',
        'hist_button': 'Price histogram',
        'hist_title': 'Distribution of vehicle prices',
        'scatter_button': 'Scatter plot',
        'scatter_title': 'Relationship between odometer and price',
        'price': 'Price',
        'count': 'Number of vehicles',
        'odometer': 'Odometer',
    },
    'pt': {
        'title': 'Análise de Preços de Veículos Usados',
        'intro': 'Escolha um gráfico no menu à esquerda.',
        'hist_button': 'Histograma de Preço',
        'hist_title': 'Distribuição do Preço dos Veículos',
        'scatter_button': 'Gráfico de Dispersão',
        'scatter_title': 'Relação entre Odômetro e Preço',
        'price': 'Preço',
        'count': 'Quantidade de Veículos',
        'odometer': 'Odômetro',
    },
}

# Idioma inicial vindo do link (?lang=fr, ?lang=en ou ?lang=pt)
url_lang = st.query_params.get('lang', 'fr')
initial_lang = url_lang if url_lang in LANGUAGES else 'fr'

# Título do aplicativo na aba do navegador
st.set_page_config(
    page_title=TEXTS[initial_lang]['title'],
    page_icon=':car:',
    layout='wide',
)

# Seletor de idioma
lang = st.sidebar.selectbox(
    'Langue / Language / Idioma',
    options=list(LANGUAGES),
    index=list(LANGUAGES).index(initial_lang),
    format_func=LANGUAGES.get,
)
texts = TEXTS[lang]

car_data = pd.read_csv('vehicles.csv')

# Cabeçalho do aplicativo
st.header(texts['title'])

# Guardar o gráfico escolhido para mantê-lo ao trocar de idioma
if st.sidebar.button(texts['hist_button'], key='hist_button'):
    st.session_state['chart'] = 'histogram'

if st.sidebar.button(texts['scatter_button'], key='scatter_button'):
    st.session_state['chart'] = 'scatter'

selected_chart = st.session_state.get('chart')

if selected_chart is None:
    st.write(texts['intro'])

else:
    if selected_chart == 'histogram':
        # Criar o histograma
        fig = px.histogram(
            car_data,
            x='price',
            color_discrete_sequence=['#2E86C1'],
            title=texts['hist_title'],
        )
        x_title = texts['price']
        y_title = texts['count']
    else:
        # Criar o gráfico de dispersão
        fig = px.scatter(
            car_data,
            x='odometer',
            y='price',
            opacity=0.3,
            color_discrete_sequence=['#2E86C1'],
            title=texts['scatter_title'],
            labels={'odometer': texts['odometer'], 'price': texts['price']},
        )
        x_title = texts['odometer']
        y_title = texts['price']

    # Títulos e cor do texto dos eixos
    axis_style = dict(tickfont=dict(color='#222222'), title_font=dict(color='#222222'))
    fig.update_layout(
        xaxis_title=x_title,
        yaxis_title=y_title,
        font=dict(color='#222222'),
        xaxis=axis_style,
        yaxis=axis_style,
    )

    # Exibir um gráfico plotly interativo
    st.plotly_chart(fig)
