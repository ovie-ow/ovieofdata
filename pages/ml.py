import dash_bootstrap_components as dbc, pandas as pd, dash
from dash import callback, Dash, dcc, Input, Output

from shared_utils import thumbnail

# thumbnail params
path = "/assets/images/cvd_img.jpg"
title = "CVD Prediction"
desc = "Early prognosis of CVD risk."
href = "/cvd/"

dash.register_page(__name__, title="Machine Learning", path="/ml/")


layout = dbc.Container([thumbnail(path=path, title=title, desc=desc, href=href)])
