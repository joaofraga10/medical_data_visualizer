import os
import io
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

DATA_FILE = "medical_examination.csv"

DATA_URLS = [
    "https://raw.githubusercontent.com/freeCodeCamp/boilerplate-medical-data-visualizer/master/medical_examination.csv",
    "https://raw.githubusercontent.com/holtzy/data_to_viz/master/Example_dataset/medical_examination.csv",
]

def _ensure_dataset(path=DATA_FILE):
    if os.path.exists(path):
        return path
    try:
        import requests  # type: ignore
    except Exception:
        return path
    for url in DATA_URLS:
        try:
            r = requests.get(url, timeout=20)
            r.raise_for_status()
            with open(path, "wb") as f:
                f.write(r.content)
            return path
        except Exception:
            continue
    return path

def import_data():
    _ensure_dataset(DATA_FILE)
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(
            f"Dataset '{DATA_FILE}' não encontrado. Coloca o ficheiro na pasta do projeto ou corre com internet para descarregar automaticamente."
        )
    df = pd.read_csv(DATA_FILE, sep=",")
    return df

# 1) Import
df = import_data()

# 2) Add overweight (BMI > 25 => 1 else 0)
bmi = df["weight"] / ((df["height"] / 100) ** 2)
df["overweight"] = (bmi > 25).astype(int)

# 3) Normalize cholesterol & gluc (1 -> 0, >1 -> 1)
df["cholesterol"] = (df["cholesterol"] > 1).astype(int)
df["gluc"] = (df["gluc"] > 1).astype(int)

def draw_cat_plot():
    # 4) Melt selected features
    df_cat = pd.melt(
        df,
        id_vars=["cardio"],
        value_vars=["cholesterol", "gluc", "smoke", "alco", "active", "overweight"],
    )

    # 5) Group and count
    df_cat = (
        df_cat.groupby(["cardio", "variable", "value"]).size().reset_index(name="total")
    )

    # 6) Catplot
    g = sns.catplot(
        data=df_cat,
        x="variable",
        y="total",
        hue="value",
        col="cardio",
        kind="bar",
        height=5,
        aspect=1.1,
    )

    # 7) Figure handle
    fig = g.fig
    fig.tight_layout()
    fig.savefig("catplot.png")
    return fig

def draw_heat_map():
    # 8) Clean data
    df_heat = df.copy()
    df_heat = df_heat[df_heat["ap_lo"] <= df_heat["ap_hi"]]

    h_low, h_high = df_heat["height"].quantile([0.025, 0.975])
    w_low, w_high = df_heat["weight"].quantile([0.025, 0.975])

    df_heat = df_heat[(df_heat["height"] >= h_low) & (df_heat["height"] <= h_high)]
    df_heat = df_heat[(df_heat["weight"] >= w_low) & (df_heat["weight"] <= w_high)]

    # 9) Correlation matrix
    corr = df_heat.corr(numeric_only=True)

    # 10) Mask for upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 11) Matplotlib figure
    fig, ax = plt.subplots(figsize=(12, 10))

    # 12) Heatmap
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt=".1f",
        square=True,
        linewidths=0.5,
        cbar_kws={"shrink": 0.5},
        ax=ax,
    )

    fig.tight_layout()
    fig.savefig("heatmap.png")
    return fig
