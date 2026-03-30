import streamlit as st
import sympy as sp
import numpy as np
import plotly.graph_objects as go

# Page settings
st.set_page_config(page_title="Interactive Graph Plotter", layout="wide")

# Title
st.title("Interactive Graph Plotter for Engineering Equations")
st.write("Enter mathematical equations like sin(x), x^2 + 3*x, exp(-x)*sin(x)")

# Equation input (multiple equations)
equation_input = st.text_area(
    "Enter Equations (one per line):",
    "sin(x)\ncos(x)\nx**2"
)

# Range inputs
col1, col2 = st.columns(2)
with col1:
    x_min = st.number_input("X min", value=-10.0)
with col2:
    x_max = st.number_input("X max", value=10.0)

# Number of points
num_points = st.slider("Number of Points", 100, 2000, 500)

# Plot button
if st.button("Plot Graph"):

    try:
        x = sp.symbols('x')
        x_vals = np.linspace(x_min, x_max, num_points)

        fig = go.Figure()

        equations = equation_input.splitlines()

        for eq in equations:
            if eq.strip() == "":
                continue

            equation = sp.sympify(eq)
            f = sp.lambdify(x, equation, 'numpy')
            y_vals = f(x_vals)

            fig.add_trace(go.Scatter(
                x=x_vals,
                y=y_vals,
                mode='lines',
                name=eq
            ))

        fig.update_layout(
            title="Interactive Graph",
            xaxis_title="X",
            yaxis_title="Y",
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)

    except Exception as e:
        st.error("Error in equation. Check syntax.")
        st.write(e)