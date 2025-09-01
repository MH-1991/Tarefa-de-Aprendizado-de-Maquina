# -*- coding: utf-8 -*-
from dash import Dash
import dash_bootstrap_components as dbc

app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.FLATLY, "./assets/style.css"],
    suppress_callback_exceptions=True,
)
server = app.server
