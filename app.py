import dash, dash_bootstrap_components as dbc
from dash import Dash, html, page_container

# internal imports
from shared_utils import *
from cvd_model_class import *

app = Dash(
    __name__,
    use_pages=True,
    url_base_pathname="/",
    external_stylesheets=[dbc.themes.PULSE, dbc.icons.FONT_AWESOME],
)

app.layout = html.Div(
    [
        nav(),
        page_container,
        footer(),
    ],
    className="app-layout",
)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8050, debug=True)
