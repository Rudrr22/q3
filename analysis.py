# Email: 24f2004315@ds.study.iitm.ac.in
# This Marimo notebook demonstrates interactive data analysis.
# Cells show data flow, variable dependencies, and dynamic output.

import marimo

app = marimo.App()


# -------------------------
# Cell 1: Import libraries and load synthetic data
# -------------------------
@app.cell
def __():
    import numpy as np
    import pandas as pd

    # Synthetic dataset
    np.random.seed(42)
    x = np.linspace(0, 10, 100)
    y = 3 * x + np.random.normal(0, 2, 100)

    df = pd.DataFrame({"x": x, "y": y})
    df
    return df, np, pd


# -------------------------
# Cell 2: Widget (interactive slider)
# This cell outputs a variable slope chosen by the user.
# -------------------------
@app.cell
def __():
    import marimo as mo

    slope_slider = mo.ui.slider(start=1, stop=10, step=1, value=3, label="Choose slope multiplier")
    slope_slider
    return slope_slider


# -------------------------
# Cell 3: Computation depending on slider + dataset
# Shows variable dependencies clearly.
# -------------------------
@app.cell
def __(df, slope_slider):
    slope_value = slope_slider.value  # Dependency on widget
    df["adjusted_y"] = slope_value * df["y"]
    df.head()
    return slope_value, df


# -------------------------
# Cell 4: Dynamic markdown output that reacts to slider
# -------------------------
@app.cell
def __(slope_value):
    import marimo as mo
    mo.md(f"""
    ### 🔍 Interactive Analysis  
    You selected **slope = {slope_value}**

    This modifies the target variable using:

    `adjusted_y = slope × y`

    Increase the slider to amplify the transformation.
    """)
    return


# -------------------------
# Cell 5: Visualization depending on updated dataframe
# -------------------------
@app.cell
def __(df):
    import matplotlib.pyplot as plt

    plt.figure(figsize=(6, 4))
    plt.scatter(df["x"], df["adjusted_y"], color="green", alpha=0.6)
    plt.title("Adjusted Y vs X")
    plt.xlabel("X")
    plt.ylabel("Adjusted Y")
    plt.grid(True)
    plt.show()
    return
    


app.run()
