import dash_bootstrap_components as dbc, pandas as pd, dash
from dash import callback, Dash, dash_table, dcc, html, Input, Output
import plotly.express as px, base64
from io import BytesIO

wb_data = pd.read_csv("assets/data/wb_data.csv")
lmc = pd.read_csv("assets/data/lmc.csv")

dash.register_page(__name__, title="mit", path="/mit/")


def mit():
    return dbc.Container(
        [
            html.H4(
                "Middle Income Trap (MIT): Fact or Feigned?",
                className="text titillium-web-regular",
            ),
            dbc.Row(
                [
                    dbc.Col(
                        html.Img(
                            src="/assets/images/mit-image.jpeg", className="image"
                        ),
                        xl=6,
                    ),
                    dbc.Col(
                        [
                            html.P(
                                """The Middle-Income Trap (MIT) is a concept that explores the challenges faced by
                economies as they transition from low to middle-income status.
                Often characterized by a slowdown in growth, MIT questions whether this phase is
                an unavoidable reality or a temporary hurdle on the path to sustained development.
                As nations grapple with structural transformations, MIT prompts a critical 
                examination of policies, innovation, and economic diversification to determine 
                if the trap is indeed an inescapable fate or a catalyst for strategic reorientation 
                toward higher growth trajectories. """,
                                className="pt-5 text titillium-web-regular",
                            )
                        ],
                        xl=6,
                    ),
                ]
            ),
            dbc.Row(
                [
                    dbc.Col(
                        [
                            dbc.RadioItems(
                                options=[
                                    {"label": x, "value": x}
                                    for x in ["GNP.PCAP", "GDP.MKTP"]
                                ],
                                value="GNP.PCAP",
                                className="d-flex",
                                id="radio-btn",
                            )
                        ],
                        xl=4,
                    ),
                    dbc.Col(
                        [
                            dbc.Row(
                                [
                                    dbc.Col(
                                        [
                                            dbc.Container(
                                                [
                                                    dbc.Col(
                                                        [
                                                            html.Label(
                                                                "Income Group",
                                                                className="label",
                                                            )
                                                        ]
                                                    ),
                                                    dbc.Col(
                                                        [
                                                            dcc.Dropdown(
                                                                options=[
                                                                    {
                                                                        "label": c,
                                                                        "value": c,
                                                                    }
                                                                    for c in wb_data[
                                                                        "Income_Level"
                                                                    ].unique()
                                                                ],
                                                                value="Lower middle income",
                                                                className="w-100",
                                                                id="income-dd",
                                                            )
                                                        ],
                                                        width=8,
                                                    ),
                                                ],
                                                className="d-flex justify-content-between",
                                            )
                                        ],
                                        xl=6,
                                    ),
                                    dbc.Col(
                                        [
                                            dbc.Container(
                                                [
                                                    dbc.Col(
                                                        [
                                                            html.Label(
                                                                "Region",
                                                                className="label",
                                                            )
                                                        ]
                                                    ),
                                                    dbc.Col(
                                                        [
                                                            dcc.Dropdown(
                                                                options=[
                                                                    {
                                                                        "label": r,
                                                                        "value": r,
                                                                    }
                                                                    for r in wb_data[
                                                                        "Region"
                                                                    ].unique()
                                                                ],
                                                                value="Sub-Saharan Africa",
                                                                className="w-100",
                                                                id="region-dd",
                                                            )
                                                        ],
                                                        width=8,
                                                    ),
                                                ],
                                                className="d-flex justify-content-between",
                                            )
                                        ],
                                        xl=6,
                                    ),
                                ]
                            )
                        ],
                        xl=8,
                    ),
                ],
                className="pt-5",
            ),
            dbc.Row(
                [
                    dbc.Col(
                        [
                            dash_table.DataTable(
                                data=lmc.to_dict("records"),
                                page_size=12,
                                style_table={"overflowX": "auto"},
                                style_header={
                                    "backgroundColor": "#010127",
                                    "fontWeight": "bold",
                                    "color": "white",
                                },
                            )
                        ],
                        xl=4,
                    ),
                    dbc.Col(dcc.Graph(figure={}, id="graph-1")),
                ],
                className="pt-3 justify-content-between",
            ),
        ],
        className="pt-5",
    )


layout = html.Div([mit()])


# add controls for wb_plot
@callback(
    Output(component_id="graph-1", component_property="figure"),
    [
        Input(component_id="radio-btn", component_property="value"),
        Input(component_id="income-dd", component_property="value"),
        Input(component_id="region-dd", component_property="value"),
    ],
)
def update_graph(col_chosen, income_level_chosen, region_chosen):
    fig = px.line(
        wb_data[
            (
                (wb_data["Income_Level"] == income_level_chosen)
                & (wb_data["Region"] == region_chosen)
            )
        ],
        x="Year",
        y=col_chosen,
        color="Country",
        markers=True,
        template="plotly_dark",
    )

    # Add title to the graph
    fig.update_layout(
        title_text=f"Time Series Plot for {col_chosen} by {region_chosen}",
        title_y=0.92,
        title_x=0.5,
        title_font_size=12,
    )
    return fig
