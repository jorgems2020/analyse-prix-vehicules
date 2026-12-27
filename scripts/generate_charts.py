"""Gera os gráficos do README em francês, inglês e português.

Uso: python scripts/generate_charts.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / 'images'

MIN_PRICE = 500
MAX_PRICE = 100_000
MIN_ADS_BY_TYPE = 200

BLUE = '#257de0'
ORANGE = '#f47230'
INK = '#191919'
MUTED = '#666666'

ODOMETER_LIMITS = [0, 50_000, 100_000, 150_000, 200_000, float('inf')]

TEXTS = {
    'fr': {
        'odometer_title': 'Plus le compteur est élevé, plus le prix médian baisse',
        'odometer_label': 'Valeur du compteur (odometer)',
        'type_title': 'Les truck et pickup affichent les prix médians les plus élevés',
        '4wd_title': 'Les 4x4 sont affichés plus cher dans les trois catégories',
        '4wd_yes': '4x4',
        '4wd_no': 'Non 4x4',
        'bins': ['0 à 50 000', '50 001 à 100 000', '100 001 à 150 000', '150 001 à 200 000', 'Plus de 200 000'],
    },
    'en': {
        'odometer_title': 'The higher the odometer, the lower the median price',
        'odometer_label': 'Odometer reading',
        'type_title': 'Trucks and pickups have the highest median prices',
        '4wd_title': '4x4 vehicles are listed at higher prices in all three categories',
        '4wd_yes': '4x4',
        '4wd_no': 'Not 4x4',
        'bins': ['0 to 50,000', '50,001 to 100,000', '100,001 to 150,000', '150,001 to 200,000', 'Over 200,000'],
    },
    'pt': {
        'odometer_title': 'Quanto maior o odômetro, menor o preço mediano',
        'odometer_label': 'Valor do odômetro',
        'type_title': 'Truck e pickup têm os maiores preços medianos',
        '4wd_title': 'Os 4x4 são anunciados mais caros nas três categorias',
        '4wd_yes': '4x4',
        '4wd_no': 'Não 4x4',
        'bins': ['0 a 50.000', '50.001 a 100.000', '100.001 a 150.000', '150.001 a 200.000', 'Mais de 200.000'],
    },
}


def format_price(value, lang):
    number = f'{value:,.0f}'
    if lang == 'fr':
        return number.replace(',', '\u00a0') + '\u00a0$'
    if lang == 'pt':
        return '$\u00a0' + number.replace(',', '.')
    return '$' + number


def load_data():
    # Carregar os anúncios
    raw = pd.read_csv(ROOT / 'vehicles.csv')

    # Manter somente preços plausíveis
    valid_price = raw['price'].between(MIN_PRICE, MAX_PRICE)
    clean = raw[valid_price].copy()

    # Valor ausente em is_4wd significa "não é 4x4"
    clean['is_4wd'] = clean['is_4wd'].fillna(0).astype(bool)

    print('Anúncios no arquivo:', len(raw))
    print('Anúncios removidos pelo filtro de preço:', len(raw) - len(clean))
    print('Anúncios analisados:', len(clean))
    return clean


def add_labels(ax, bars, lang):
    labels = [format_price(bar.get_width(), lang) for bar in bars]
    ax.bar_label(
        bars,
        labels=labels,
        padding=6,
        color=INK,
        fontsize=11,
    )


def save_chart(fig, ax, title, name):
    ax.set_title(title, loc='left', fontsize=14, fontweight='bold', color=INK, pad=16)
    ax.spines[['top', 'right', 'bottom']].set_visible(False)
    ax.spines['left'].set_color('#cccccc')
    ax.tick_params(axis='y', length=0, labelsize=11, labelcolor=INK)
    ax.xaxis.set_visible(False)
    ax.margins(x=0.14)
    fig.savefig(IMAGES / name, dpi=160, facecolor='white', bbox_inches='tight')
    plt.close(fig)


def chart_odometer(data, lang):
    texts = TEXTS[lang]

    # Classificar cada anúncio por faixa de odômetro
    brackets = pd.cut(
        data['odometer'],
        bins=ODOMETER_LIMITS,
        labels=texts['bins'],
        include_lowest=True,
    )
    medians = data.groupby(brackets, observed=True)['price'].median()

    fig, ax = plt.subplots(figsize=(9, 4))
    bars = ax.barh(
        y=medians.index.astype(str),
        width=medians.values,
        height=0.6,
        color=BLUE,
    )
    ax.invert_yaxis()
    ax.set_ylabel(texts['odometer_label'], color=MUTED, labelpad=10)
    add_labels(ax, bars, lang)
    save_chart(fig, ax, texts['odometer_title'], f'price_by_odometer_{lang}.png')
    return medians


def chart_type(data, lang):
    texts = TEXTS[lang]

    # Calcular a mediana dos tipos com anúncios suficientes
    summary = data.groupby('type')['price'].agg(['median', 'count'])
    enough_ads = summary['count'] >= MIN_ADS_BY_TYPE
    medians = summary[enough_ads]['median'].sort_values()
    medians = medians.drop('other')

    fig, ax = plt.subplots(figsize=(9, 5.2))
    bars = ax.barh(
        y=medians.index,
        width=medians.values,
        height=0.6,
        color=BLUE,
    )
    add_labels(ax, bars, lang)
    save_chart(fig, ax, texts['type_title'], f'price_by_type_{lang}.png')
    return medians


def chart_4wd(data, lang):
    texts = TEXTS[lang]
    types = ['pickup', 'truck', 'SUV']

    # Comparar 4x4 e não 4x4 dentro do mesmo tipo
    selected = data[data['type'].isin(types)]
    medians = selected.groupby(['type', 'is_4wd'])['price'].median().unstack().loc[types]

    positions = range(len(types))
    fig, ax = plt.subplots(figsize=(9, 4))
    bars_yes = ax.barh(
        y=[p - 0.19 for p in positions],
        width=medians[True],
        height=0.34,
        color=BLUE,
        label=texts['4wd_yes'],
    )
    bars_no = ax.barh(
        y=[p + 0.19 for p in positions],
        width=medians[False],
        height=0.34,
        color=ORANGE,
        label=texts['4wd_no'],
    )
    ax.set_yticks(list(positions), types)
    ax.invert_yaxis()
    add_labels(ax, bars_yes, lang)
    add_labels(ax, bars_no, lang)
    ax.legend(
        loc='lower right',
        frameon=False,
        fontsize=11,
    )
    save_chart(fig, ax, texts['4wd_title'], f'price_by_4wd_{lang}.png')
    return medians


def main():
    IMAGES.mkdir(exist_ok=True)
    data = load_data()

    for lang in TEXTS:
        by_odometer = chart_odometer(data, lang)
        by_type = chart_type(data, lang)
        by_4wd = chart_4wd(data, lang)

    print('Mediana por faixa de odômetro:\n', by_odometer)
    print('Mediana por tipo:\n', by_type)
    print('Mediana por tipo e tração:\n', by_4wd)


if __name__ == '__main__':
    main()
