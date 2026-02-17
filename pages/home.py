import dash, dash_bootstrap_components as dbc
from dash import Dash, html, dcc

dash.register_page(__name__, path="/", title="Home")

md_text = """In today's world dashboards are popular and models are easier to build- thanks to GPT and AI. Yet, these do not displace the criticality of scientific thinking and that's what data science is about. True data science lives in curiosity, strutured reasoning and the relentless search for evidence-based truth. This body of work is curated to demonstrate my analytical skills across social, economical, and industry issues of interest developed over my years of experience as a data scientist.

The key aim is to present data science not as a technical discipline, but as a way of thinking - one that blends analytical thinking with practical problem-solving to create impact at both business and personal levels.
"""


def home():
    return dbc.Container(
        [
            html.H3("Purpose", className="text macondo-regular"),
            dbc.Col(html.Hr(id="h-rule"), xl=6),
            dbc.Row(
                [
                    dbc.Col(
                        [
                            dcc.Markdown(md_text, className="text macondo-regular"),
                            html.P(
                                [
                                    "Overall the cardinal goals include:",
                                    html.Ul(
                                        [
                                            html.Li(
                                                "Demystifying data science: simplifying complex ideas into clear, meaningful insights."
                                            ),
                                            html.Li(
                                                "Exploring and communicating data-driven truths in your language."
                                            ),
                                            html.Li(
                                                "Showcasing practitcal solutions- demonstrating end-to-end project execution and interpretation."
                                            ),
                                        ]
                                    ),
                                ],
                                className="text macondo-regular",
                            ),
                        ],
                        xl=6,
                    ),
                    dbc.Col(
                        [
                            html.Img(
                                src="assets/images/homepage_image.png",
                                className="image",
                            )
                        ],
                        xl=6,
                    ),
                ]
            ),
        ],
        className="pt-5",
    )


layout = html.Div([home()])
