import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "Month": ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],
    "Sales": [12,19,15,22,18,25,23,28,20,24,27,30],
    "Budget": [15,18,17,20,19,22,24,26,21,25,26,28],
    "Profit": [3,5,4,7,5,9,8,10,6,8,9,11],
    "COGS": [9,14,11,15,13,16,15,18,14,16,18,19]
})

app = dash.Dash(__name__)
server = app.server

fig_line = px.line(df, x="Month", y=["Sales","Budget"],
    title="Sales vs Budget",
    template="plotly_dark",
    color_discrete_sequence=["#00f5ff","#ff00ff"])

fig_bar = px.bar(df, x="Month", y="Profit",
    title="Monthly Profit",
    template="plotly_dark",
    color="Profit",
    color_continuous_scale="Viridis")

fig_area = px.area(df, x="Month", y="COGS",
    title="COGS Trend",
    template="plotly_dark",
    color_discrete_sequence=["#ff6b6b"])

app.layout = html.Div(style={"backgroundColor":"#0a0a1a","fontFamily":"Arial","padding":"20px"}, children=[
    html.H1("Financial MIS Dashboard",
        style={"textAlign":"center","color":"#00f5ff","fontSize":"2.5em","letterSpacing":"3px"}),
    html.P("Budget vs Actuals | FY 2024",
        style={"textAlign":"center","color":"#888","marginBottom":"30px"}),

    html.Div(style={"display":"flex","justifyContent":"space-around","marginBottom":"30px"}, children=[
        html.Div(style={"backgroundColor":"#0d0d2b","border":"1px solid #00f5ff","borderRadius":"10px","padding":"20px","width":"20%","textAlign":"center"}, children=[
            html.H3("Total Sales", style={"color":"#888","fontSize":"0.9em"}),
            html.H2("$302M", style={"color":"#00f5ff","fontSize":"2em"})]),
        html.Div(style={"backgroundColor":"#0d0d2b","border":"1px solid #ff00ff","borderRadius":"10px","padding":"20px","width":"20%","textAlign":"center"}, children=[
            html.H3("Total Profit", style={"color":"#888","fontSize":"0.9em"}),
            html.H2("$85M", style={"color":"#ff00ff","fontSize":"2em"})]),
        html.Div(style={"backgroundColor":"#0d0d2b","border":"1px solid #ffff00","borderRadius":"10px","padding":"20px","width":"20%","textAlign":"center"}, children=[
            html.H3("Total COGS", style={"color":"#888","fontSize":"0.9em"}),
            html.H2("$198M", style={"color":"#ffff00","fontSize":"2em"})]),
        html.Div(style={"backgroundColor":"#0d0d2b","border":"1px solid #00ff88","borderRadius":"10px","padding":"20px","width":"20%","textAlign":"center"}, children=[
            html.H3("Budget Variance", style={"color":"#888","fontSize":"0.9em"}),
            html.H2("+12%", style={"color":"#00ff88","fontSize":"2em"})]),
    ]),

    html.Div(style={"display":"flex","gap":"20px","marginBottom":"20px"}, children=[
        html.Div(dcc.Graph(figure=fig_line), style={"flex":"2","backgroundColor":"#0d0d2b","borderRadius":"10px"}),
        html.Div(dcc.Graph(figure=fig_bar), style={"flex":"1","backgroundColor":"#0d0d2b","borderRadius":"10px"}),
    ]),

    html.Div(dcc.Graph(figure=fig_area), style={"backgroundColor":"#0d0d2b","borderRadius":"10px"}),
])

if __name__ == "__main__":
    app.run(debug=True)
