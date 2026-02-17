import dash_bootstrap_components as dbc, requests
from dash import html, dcc
from datetime import datetime as dt
from bs4 import BeautifulSoup


# get current year
def get_current_year():
    return dt.now().year


# set external style sheets
font_awesome = "https://use.fontawesome.com/releases/v5.8.1/css/all.css"
cdn = "https://cdn.materialdesignicons.com/5.4.55/css/materialdesignicons.min.css"


logo = "/assets/images/portfolio_logo_trans.PNG"

nav_routes = [
    ("Time Series", "/tsa/", "fas fa-chart-line me-2"),
    ("Machine Learning", "/ml/", "fas fa-chart-diagram me-2"),
    ("Optimization Methods", "#", "fas fa-bolt me-2"),
    ("Useful Apps", "/useful_app/", "fas fa-screwdriver-wrench me-2"),
    ("About", "/about", "fas fa-circle-info me-2"),
]

nav_items = dbc.Nav(
    [
        dbc.NavLink(
            [html.I(className=icon), html.Span(label)],
            href=href,
        )
        for label, href, icon in nav_routes
    ],
    pills=True,
)


def nav():
    return dbc.NavbarSimple(
        [
            dbc.Container(
                nav_items,
                class_name="flex-grow-1",
                style={"min-width": "350px"},
            )
        ],
        brand=html.A(html.Img(src=logo, height="100px"), href="/"),
        color="rgba(0, 0, 0, 0.9)",
        sticky="top",
        expand="lg",
        className="navbar-blur",
    )


def footer():
    return html.Div(
        [
            dbc.Container(
                [
                    html.Div(
                        [
                            html.Span("Copyright "),
                            html.I(className="fa-regular fa-copyright"),
                            html.Span(f" {get_current_year()} Kinglytics"),
                        ],
                        className="text macondo-regular",
                    ),
                    dbc.Nav(
                        dbc.NavItem(
                            [
                                dbc.NavLink(
                                    html.I(className="fab fa-linkedin fa-lg"),
                                    href="https://www.linkedin.com/in/ovie-ow/",
                                    external_link=True,
                                ),
                                dbc.NavLink(
                                    html.I(className="fab fa-github fa-lg"),
                                    href="https://github.com/ovie-ow/megaco_analytika.git",
                                    external_link=True,
                                ),
                            ],
                            className="d-flex",
                        )
                    ),
                ],
                class_name="d-flex justify-content-between",
            )
        ],
        className="footer mt-auto d-flex justify-content-between fixed-bottom  bg-light py-3 border-top",
    )


def thumbnail(path, title, desc, href):
    return dbc.Container(
        [
            dbc.Card(
                children=[
                    dcc.Link(
                        [dbc.CardImg(id="card-img", src=path, top=True, style={})],
                        href=href,
                    ),
                    dbc.CardBody(
                        [
                            html.H4(title, className="card-title macondo-regular"),
                            html.P(desc, className="macondo-regular"),
                        ]
                    ),
                ],
                style={"max-width": "18rem"},
            )
        ],
        class_name="tsa-layout flex-grow-1 pt-5",
    )
