import dash, dash_bootstrap_components as dbc, pandas as pd, joblib, warnings
from dash import callback, Dash, dcc, html, Input, Output, State

warnings.filterwarnings("ignore")

dash.register_page(__name__, title="cvd_notebook", path="/cvd_script/")


def display_note():
    return html.Iframe(
        src="/assets/CVD_Prediction.html",
        style={
            "width": "100%",
            "height": "70vh",
            "padding-left": "4em",
            "padding-right": "4em",
        },
    )


breadcrumb = dbc.Container(
    dbc.Breadcrumb(
        items=[
            {"label": "Apps Page", "href": "/ml", "external_link": True},
            {
                "label": "CVD App",
                "href": "/cvd",
                "external_link": True,
            },
            {"label": "Model Analysis", "active": True},
        ]
    )
)

layout = html.Div([breadcrumb, display_note()])
