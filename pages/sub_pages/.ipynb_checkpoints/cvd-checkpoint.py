import dash, dash_bootstrap_components as dbc, pandas as pd, joblib, warnings
from dash import callback, Dash, dcc, html, Input, Output, State

warnings.filterwarnings("ignore")

features = ['sex', 'totchol', 'age','cigpday', 'bmi', 'diabetes','bpmeds', 'heartrte', 'glucose', 'educ','sysbp','diabp']
feature_labels = [f"{feature.capitalize()}_label" for feature in features]

# Load the trained model
with open('assets/models/rf_model.joblib', 'rb') as f:
    model = joblib.load(f)

dash.register_page(__name__, title="cvd",path="/cvd/")

def cvd_pred():
    return dbc.Container([
        html.Header([
            html.H3("Prediction App for Cardiovascular Diseases (CVD)")
            ],className="text-center mt-auto mb-auto"),
        dbc.Container([
            dbc.Row([
                dbc.Col([
                    dbc.Row([
                        dbc.Container([
                            dbc.Col(html.Label("SEX")),
                            dbc.Col([
                                dcc.Dropdown(className="dd",
                                             id="sex",
                                             options=[{"label":"Male", "value":1}, {"label":"Female", "value":2}],
                                             value=2)],
                                    width=8)
                            ], className="d-flex justify-content-between")])
                ],className="mb-3",xl=4),

                dbc.Col([
                    dbc.Row([
                        dbc.Container([
                            dbc.Col(html.Label("TOTCHOL")),
                            dbc.Col([dcc.Input(className="in-put",id="totchol", type='number', value=311)],
                                    width=8)
                            ], className="d-flex justify-content-between")])
                ],className="mb-3",xl=4),

                dbc.Col([
                    dbc.Row([
                        dbc.Container([
                            dbc.Col(html.Label("AGE")),
                            dbc.Col([dcc.Input(className="in-put",id="age", type='number', value=48)],
                                    width=8)
                            ], className="d-flex justify-content-between")])
                ],className="mb-3",xl=4)

            ]),

            dbc.Row([

                dbc.Col([
                    dbc.Row([
                        dbc.Container([
                            dbc.Col(html.Label("CIGPDAY")),
                            dbc.Col([dcc.Input(className="in-put",id="cigpd", type='number', value=30)],
                                    width=8)
                            ], className="d-flex justify-content-between")])
                ],className="mb-3",xl=4),

                dbc.Col([
                    dbc.Row([
                        dbc.Container([
                            dbc.Col(html.Label("BMI")),
                            dbc.Col([dcc.Input(className="in-put",id="bmi", type='number', value=21.18)],
                                    width=8)
                            ], className="d-flex justify-content-between")])
                ],className="mb-3",xl=4),

                dbc.Col([
                    dbc.Row([
                        dbc.Container([
                            dbc.Col(html.Label("DIABETES")),
                            dbc.Col([
                                dcc.Dropdown(className="dd",
                                             id="diabetes",
                                             options=[{"label":"Diabetic", "value":1}, {"label":"Not a diabetic", "value":0}],
                                             value=0)],
                                    width=8)
                            ], className="d-flex justify-content-between")])
                ],className="mb-3",xl=4),

            ]),

            dbc.Row([
                dbc.Col([
                    dbc.Row([
                        dbc.Container([
                            dbc.Col(html.Label("BPMEDS")),
                            dbc.Col([
                                dcc.Dropdown(className="dd",
                                             id="bpmeds",
                                             options=[{"label":"Current Use", "value":1},{"label":"Not currently used", "value":0}],
                                             value=0)],
                                    width=8)
                            ], className="d-flex justify-content-between")])
                ],className="mb-3",xl=4),

                dbc.Col([
                    dbc.Row([
                        dbc.Container([
                            dbc.Col(html.Label("HEARTRATE")),
                            dbc.Col([dcc.Input(className="in-put",id="hrtrte", type='number', value=70)],
                                    width=8)
                            ], className="d-flex justify-content-between")])
                ],className="mb-3",xl=4),

                dbc.Col([
                    dbc.Row([
                        dbc.Container([
                            dbc.Col(html.Label("GLUCOSE")),
                            dbc.Col([dcc.Input(className="in-put",id="glucose", type='number', value=130)],
                                    width=8)
                            ], className="d-flex justify-content-between")])
                ],className="mb-3",xl=4)

            ]),


            dbc.Row(
                dbc.Container([
                    dbc.Row(
                        dbc.Col(html.Div(id='output', className="text-center"),
                                className="d-flex align-items-center justify-content-center",
                                style={"height": "100px"}
                                ),
                            className="pt-5"),

                    dbc.Row(
                        dbc.Col(
                            dbc.Container(
                                dbc.Button('Submit',
                                           id='submit-button',
                                           color="dark",
                                           className="btn-lg text-center border rounded"),
                                className="d-flex align-items-center justify-content-center"
                            )
                        ),
                        className="pt-2"
        )
    ]),
    justify="center"
)

        ], className="pt-5")    
    ], className="pt-5 cvd-con")


layout = html.Div([
    html.Div([
        cvd_pred()
    ])
])

#style={"background":"#BFAFB2"}
# Define callback to make predictions when the submit button is clicked
@callback(
    Output('output', 'children'),
    [Input('submit-button', 'n_clicks')],
    [State('sex', 'value'),
     State('totchol', 'value'),
     State('age', 'value'),
     State('cigpd', 'value'),
     State('bmi', 'value'),
     State('diabetes', 'value'),
     State('bpmeds', 'value'),
     State('hrtrte', 'value'),
     State('glucose', 'value')]
)
def make_prediction(n_clicks, sex, totchol, age, cigpday, bmi, diabetes, bpmeds, heartrte, glucose):
    if n_clicks is None:
        return None

    # Create a DataFrame with the input values
    input_data = pd.DataFrame({
        'sex': [sex],
        'totchol': [totchol],
        'age': [age],
        'cigpday': [cigpday],
        'bmi': [bmi],
        'diabetes': [diabetes],
        'bpmeds': [bpmeds],
        'heartrte': [heartrte],
        'glucose': [glucose]
    })
    
    # Make a prediction
    prediction = model.predict(input_data)[0]

    # Interpret the prediction
    if prediction == 1:
        return dbc.Alert("You are at high risk of CVD.", color="danger")
    else:
        return dbc.Alert("You are not at high risk of CVD.", color="success")