import dash_bootstrap_components as dbc, pandas as pd, dash
from dash import html, Dash, dash_table, dcc, callback, Output, Input
import plotly.express as px, base64
from io import BytesIO

from shared_utils import thumbnail

wb_data = pd.read_csv("assets/data/wb_data.csv")
lmc = pd.read_csv("assets/data/lmc.csv")

# thumbnail params
path = f"""
            data:image/png;base64,
            {base64.b64encode(px.line(
            wb_data[((wb_data['Income_Level'] == 'Lower middle income') & 
                     (wb_data['Region'] == 'Sub-Saharan Africa'))],
            x='Year', y='GNP.PCAP', color='Country',
            markers=True, template='plotly_dark').to_image(
            format='png', engine='kaleido')).decode()}"""
title = "MIT Analysis"
desc = "GNI prediction by income groups"
href = "/mit/"

dash.register_page(__name__, title="Time Series", path="/tsa/")

layout = html.Div([thumbnail(path=path, title=title, desc=desc, href=href)])
