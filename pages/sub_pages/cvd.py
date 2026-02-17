import dash, dash_bootstrap_components as dbc, pandas as pd, joblib, warnings
from dash import callback, Dash, dcc, html, Input, Output, State

# warnings.filterwarnings("ignore")


# Load the trained model
with open("assets/models/cvd_prediction_model.pkl", "rb") as f:
    model = joblib.load(f)

dash.register_page(__name__, title="cvd", path="/cvd/")


breadcrumb = dbc.Container(
    dbc.Breadcrumb(
        items=[
            {"label": "Apps Page", "href": "/ml", "external_link": True},
            {"label": "CVD App", "href": "/cvd", "active": True},
            {"label": "Model Analysis", "href": "/cvd_script"},
        ]
    )
)

layout = html.Div(
    [
        breadcrumb,
        dbc.Container(
            [
                dbc.Form(
                    [
                        dbc.Row(
                            html.H3(
                                "CVD Risk Prediction",
                                className="text macondo-regular text-center mb-3",
                                style={"color": "white"},
                            )
                        ),
                        dbc.Container(
                            [
                                dbc.Row(
                                    [
                                        dbc.Col(
                                            [
                                                dbc.Label(
                                                    "Age", style={"color": "white"}
                                                ),
                                                dbc.Input(
                                                    type="number",
                                                    id="age",
                                                    placeholder="Enter your age",
                                                ),
                                            ],
                                            width=6,
                                        ),
                                        dbc.Col(
                                            [
                                                dbc.Label(
                                                    "Sex", style={"color": "white"}
                                                ),
                                                dcc.Dropdown(
                                                    options=["Male", "Female"],
                                                    value=["Male", "Female"],
                                                    id="sex",
                                                    clearable=True,
                                                ),
                                            ],
                                            width=6,
                                        ),
                                    ],
                                    className="mb-3",
                                ),
                                dbc.Row(
                                    [
                                        dbc.Col(
                                            [
                                                dbc.Label(
                                                    "Education",
                                                    style={"color": "white"},
                                                ),
                                                dcc.Dropdown(
                                                    options=[
                                                        "Primary",
                                                        "High School Diploma / GED",
                                                        "Some College / Vocational School",
                                                        "College",
                                                    ],
                                                    value=[1, 2, 3, 4],
                                                    id="educ",
                                                    clearable=True,
                                                ),
                                            ],
                                            width=6,
                                        ),
                                        dbc.Col(
                                            [
                                                dbc.Label(
                                                    "Heart Rate",
                                                    style={"color": "white"},
                                                ),
                                                dbc.Input(type="number", id="heartrte"),
                                            ],
                                            width=6,
                                        ),
                                    ],
                                    className="mb-3",
                                ),
                                dbc.Row(
                                    [
                                        dbc.Col(
                                            [
                                                dbc.Label(
                                                    "BMI", style={"color": "white"}
                                                ),
                                                dbc.Input(
                                                    type="number",
                                                    id="bmi",
                                                ),
                                            ],
                                            width=6,
                                        ),
                                        dbc.Col(
                                            [
                                                dbc.Label(
                                                    "Total Cholesterol",
                                                    style={"color": "white"},
                                                ),
                                                dbc.Input(type="number", id="totchol"),
                                            ],
                                            width=6,
                                        ),
                                    ],
                                    className="mb-3",
                                ),
                                dbc.Row(
                                    [
                                        dbc.Col(
                                            [
                                                dbc.Label(
                                                    "Systolic BP",
                                                    style={"color": "white"},
                                                ),
                                                dbc.Input(
                                                    type="number",
                                                    id="sysbp",
                                                ),
                                            ],
                                            width=6,
                                        ),
                                        dbc.Col(
                                            [
                                                dbc.Label(
                                                    "Diastolic BP",
                                                    style={"color": "white"},
                                                ),
                                                dbc.Input(type="number", id="diabp"),
                                            ],
                                            width=6,
                                        ),
                                    ],
                                    className="mb-3",
                                ),
                                dbc.Row(
                                    [
                                        dbc.Col(
                                            dbc.Stack(
                                                [
                                                    dbc.Label(
                                                        "Current Smoker",
                                                        style={"color": "white"},
                                                    ),
                                                    dbc.Checklist(
                                                        options=[
                                                            {
                                                                "label": "No",
                                                                "value": 1,
                                                            },
                                                        ],
                                                        value=[],
                                                        id="cursmoke",
                                                        inline=True,
                                                        switch=True,
                                                        style={
                                                            "border-radius": "5px",
                                                            "color": "white",
                                                        },
                                                    ),
                                                ],
                                                direction="horizontal",
                                                gap=2,
                                            )
                                        ),
                                        dbc.Col(
                                            dbc.Stack(
                                                [
                                                    dbc.Label(
                                                        "BP Meds",
                                                        style={"color": "white"},
                                                    ),
                                                    dbc.Checklist(
                                                        options=[
                                                            {
                                                                "label": "No",
                                                                "value": 1,
                                                            },
                                                        ],
                                                        value=[],
                                                        id="bpmeds",
                                                        inline=True,
                                                        switch=True,
                                                        style={
                                                            "border-radius": "5px",
                                                            "color": "white",
                                                        },
                                                    ),
                                                ],
                                                direction="horizontal",
                                                gap=2,
                                            )
                                        ),
                                        dbc.Col(
                                            dbc.Stack(
                                                [
                                                    dbc.Label(
                                                        "Diabetes",
                                                        style={"color": "white"},
                                                    ),
                                                    dbc.Checklist(
                                                        options=[
                                                            {
                                                                "label": "No",
                                                                "value": 1,
                                                            },
                                                        ],
                                                        value=[],
                                                        id="diabetes",
                                                        inline=True,
                                                        switch=True,
                                                        style={
                                                            "border-radius": "5px",
                                                            "color": "white",
                                                        },
                                                        input_checked_style={
                                                            "color": "blue"
                                                        },
                                                    ),
                                                ],
                                                direction="horizontal",
                                                gap=2,
                                            )
                                        ),
                                    ],
                                    className="mb-3",
                                ),
                                dbc.Row(
                                    dbc.Container([], id="output"), class_name="mb-3"
                                ),
                                dbc.Row(
                                    [
                                        dbc.Button(
                                            "Calculate Risk",
                                            id="submit-button",
                                            className="text macondo-regular",
                                            color="danger",
                                            style={
                                                "border-radius": "4px",
                                                "width": "300px",
                                                "textAlign": "center",
                                            },
                                        )
                                    ],
                                    align="center",
                                    justify="center",
                                    className="mb-3",
                                ),
                            ],
                        ),
                    ],
                    style={
                        "border": "1px solid rgba(128,128,128,0.3)",
                        "padding": "2em",
                        "border-radius": "1em",
                    },
                )
            ],
            style={
                "backgroundImage": "url('/assets/images/cvd_blur.png')",
                "backgroundPosition": "center",
                "backgroundSize": "cover",
                "backgroundRepeat": "no-repeat",
            },
            className="p-5",
        ),
    ]
)


@callback(
    Output("cursmoke", "options"),
    Input("cursmoke", "value"),
)
def toggle_cursmoke_label(val):
    return [{"label": "Yes", "value": 1}] if val else [{"label": "No", "value": 1}]


@callback(
    Output("bpmeds", "options"),
    Input("bpmeds", "value"),
)
def toggle_bpmed_label(val):
    return [{"label": "Yes", "value": 1}] if val else [{"label": "No", "value": 1}]


@callback(
    Output("diabetes", "options"),
    Input("diabetes", "value"),
)
def toggle_diabetes_label(val):
    return [{"label": "Yes", "value": 1}] if val else [{"label": "No", "value": 1}]


def checklist_to_int(v):
    return int(bool(v))  # [] -> 0, [1] -> 1


# # #style={"background":"#BFAFB2"}
# Define callback to make predictions when the submit button is clicked
@callback(
    Output("output", "children"),
    [Input("submit-button", "n_clicks")],
    [
        State("age", "value"),
        State("sex", "value"),
        State("educ", "value"),
        State("heartrte", "value"),
        State("bmi", "value"),
        State("totchol", "value"),
        State("sysbp", "value"),
        State("diabp", "value"),
        State("cursmoke", "value"),
        State("bpmeds", "value"),
        State("diabetes", "value"),
    ],
)
def make_prediction(
    n_clicks,
    age,
    sex,
    educ,
    heartrte,
    bmi,
    totchol,
    sysbp,
    diabp,
    cursmoke,
    bpmeds,
    diabetes,
):
    if n_clicks is None:
        return None

    # Create a DataFrame with the input values
    input_data = pd.DataFrame(
        {
            "AGE": [age],
            "SEX": [sex],
            "educ": [educ],
            "CURSMOKE": [checklist_to_int(cursmoke)],
            "BMI": [bmi],
            "TOTCHOL": [totchol],
            "SYSBP": [sysbp],
            "DIABP": [diabp],
            "HEARTRTE": [heartrte],
            "BPMEDS": [checklist_to_int(bpmeds)],
            "DIABETES": [checklist_to_int(diabetes)],
        }
    )

    if input_data.isnull().any(axis=None):
        return dbc.Alert(
            "Please complete all fields before calculating risk.",
            color="warning",
        )

    # Make a prediction
    prediction = model.predict(input_data)[0]

    # Interpret the prediction
    if prediction == 1:
        return dbc.Alert("You are at high risk of CVD.", color="danger")
    else:
        return dbc.Alert("You are not at high risk of CVD.", color="success")
