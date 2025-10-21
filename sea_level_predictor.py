# sea_level_predictor.py

import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. Importar datos
    df = pd.read_csv("epa-sea-level.csv")

    # 2. Crear figura
    fig, ax = plt.subplots(figsize=(12,6))

    # 3. Gráfico de dispersión
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', s=10)

    # 4. Línea de mejor ajuste sobre todos los datos
    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_extended = pd.Series(range(df['Year'].min(), 2051))
    ax.plot(years_extended, intercept + slope * years_extended, 'r', label='Fit 1880-2014')

    # 5. Línea de mejor ajuste desde el año 2000
    df_recent = df[df['Year'] >= 2000]
    slope2, intercept2, *_ = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])
    years_recent = pd.Series(range(2000, 2051))
    ax.plot(years_recent, intercept2 + slope2 * years_recent, 'green', label='Fit 2000-2014')

    # 6. Título y etiquetas
    ax.set_title("Rise in Sea Level")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")

    # 7. Leyenda
    ax.legend()

    # 8. Guardar figura
    fig.savefig("sea_level_plot.png")

    return fig


