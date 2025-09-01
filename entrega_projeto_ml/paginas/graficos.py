# -*- coding: utf-8 -*-
from dash import html, dcc
import plotly.express as px
from ucimlrepo import fetch_ucirepo

heart = fetch_ucirepo(id=45)
df = heart.data.features.copy()
df['doenca'] = 1 * (heart.data.targets > 0)

fig_hist = px.histogram(df, x='age', nbins=30, title='Distribuição de Idade', color='doenca')
fig_hist.update_layout(xaxis_title='Idade', yaxis_title='Frequência')

fig_box = px.box(df, x='doenca', y='age', title='Boxplot: Idade por Diagnóstico', color='doenca')
fig_box.update_layout(xaxis_title='Diagnóstico (0=no,1=sim)', yaxis_title='Idade')

layout = html.Div([
    html.H2('Exploração dos Dados'),
    dcc.Graph(figure=fig_hist),
    dcc.Graph(figure=fig_box),
])
