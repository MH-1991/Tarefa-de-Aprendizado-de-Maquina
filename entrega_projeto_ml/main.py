# -*- coding: utf-8 -*-
from dash import dcc, html
from dash.dependencies import Input, Output
import dash_bootstrap_components as dbc

from app import app
import paginas

navbar = dbc.NavbarSimple(
    children=[
        dbc.NavItem(dbc.NavLink("Gráficos", href="/graficos")),
        dbc.NavItem(dbc.NavLink("Formulário", href="/formulario")),
    ],
    brand="Dashboard - Doença Cardíaca (UCI)",
    brand_href="/",
    color="primary",
    dark=True,
)

app.layout = html.Div([
    dcc.Location(id="url", refresh=False),
    navbar,
    html.Div(id="conteudo"),
])

@app.callback(
    Output("conteudo", "children"),
    [Input("url", "pathname")]
)
def mostrar_pagina(pathname: str):
    if pathname == "/formulario":
        return paginas.formulario.layout
    elif pathname == "/graficos":
        return paginas.graficos.layout
    else:
        return html.Div([
            html.H2("Início"),
            html.P("Use a barra de navegação para ir em 'Gráficos' ou 'Formulário'.")
        ])

if __name__ == "__main__":
    app.run_server(host="0.0.0.0", port=8080, debug=False)
