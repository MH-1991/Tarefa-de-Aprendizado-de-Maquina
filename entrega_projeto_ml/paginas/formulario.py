# -*- coding: utf-8 -*-
from dash import html
from dash.dependencies import Input, Output, State
import dash_bootstrap_components as dbc
import pandas as pd
import numpy as np
import joblib

from app import app

try:
    modelo = joblib.load('modelo_xgboost.pkl')
    medianas = joblib.load('medianas.pkl')
except Exception:
    modelo = None
    medianas = None

formulario = dbc.Container([
    html.P("Preencha os campos e clique em 'Prever' para executar o modelo.", className='text-center mb-4'),
    dbc.Row([
        dbc.Col([
            dbc.Label('Idade'), dbc.Input(id='age', type='number', placeholder='Idade', class_name='custom-input'),
            dbc.Label('Sexo'), dbc.Select(id='sex', options=[{'label':'Masculino','value':'1'},{'label':'Feminino','value':'0'}], class_name='custom-select'),
            dbc.Label('Tipo de dor torácica (cp)'), dbc.Select(id='cp', options=[{'label':'Angina típica','value':'1'},{'label':'Angina atípica','value':'2'},{'label':'Não anginosa','value':'3'},{'label':'Assintomático','value':'4'}], class_name='custom-select'),
            dbc.Label('Pressão arterial em repouso (trestbps)'), dbc.Input(id='trestbps', type='number', placeholder='trestbps', class_name='custom-input'),
            dbc.Label('Colesterol sérico (chol)'), dbc.Input(id='chol', type='number', placeholder='chol', class_name='custom-input'),
            dbc.Label('Glucemia em jejum (fbs)'), dbc.Select(id='fbs', options=[{'label':'<120 mg/dl','value':'0'},{'label':'>=120 mg/dl','value':'1'}], class_name='custom-select'),
            dbc.Label('ECG em repouso (restecg)'), dbc.Select(id='restecg', options=[{'label':'Normal','value':'0'},{'label':'Anormalidade ST-T','value':'1'},{'label':'Hipertrofia ventricular esquerda','value':'2'}], class_name='custom-select'),
        ], width=6),
        dbc.Col([
            dbc.Label('Frequência máxima (thalach)'), dbc.Input(id='thalach', type='number', placeholder='thalach', class_name='custom-input'),
            dbc.Label('Angina induzida por exercício (exang)'), dbc.Select(id='exang', options=[{'label':'Não','value':'0'},{'label':'Sim','value':'1'}], class_name='custom-select'),
            dbc.Label('Oldpeak (depressão ST)'), dbc.Input(id='oldpeak', type='number', placeholder='oldpeak', class_name='custom-input'),
            dbc.Label('Slope'), dbc.Select(id='slope', options=[{'label':'Ascendente','value':'1'},{'label':'Plana','value':'2'},{'label':'Descendente','value':'3'}], class_name='custom-select'),
            dbc.Label('Número de vasos (ca)'), dbc.Select(id='ca', options=[{'label':str(i),'value':str(i)} for i in range(4)], class_name='custom-select'),
            dbc.Label('Thal'), dbc.Select(id='thal', options=[{'label':'Normal','value':'3'},{'label':'Defeito fixo','value':'6'},{'label':'Defeito reversível','value':'7'}], class_name='custom-select'),
            dbc.Button('Prever', id='botao-prever', color='success', className='mt-3')
        ], width=6)
    ])
], fluid=True)

layout = html.Div([
    html.H2('Previsão de Doença Cardíaca', className='text-center mt-4 custom-title'),
    formulario,
    html.Div(id='previsao')
])

@app.callback(
    Output('previsao', 'children'),
    [Input('botao-prever', 'n_clicks')],
    [State('age','value'), State('sex','value'), State('cp','value'), State('trestbps','value'),
     State('chol','value'), State('fbs','value'), State('restecg','value'), State('thalach','value'),
     State('exang','value'), State('oldpeak','value'), State('slope','value'), State('ca','value'),
     State('thal','value')]
)
def prever(n_clicks, age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal):
    if n_clicks is None or n_clicks == 0:
        return ''

    if modelo is None or medianas is None:
        return dbc.Alert("⚠️ Execute treina_modelo.py primeiro para gerar 'modelo_xgboost.pkl' e 'medianas.pkl'.", color='warning')

    entradas = pd.DataFrame([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]],
                             columns=['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal'])

    entradas = entradas.fillna(medianas)
    entradas['oldpeak'] = entradas['oldpeak'].astype(float)
    for col in entradas.columns:
        if col != 'oldpeak':
            entradas[col] = entradas[col].astype(int)

    pred = int(modelo.predict(entradas)[0])
    if pred == 1:
        return dbc.Alert('Possível presença de doença cardíaca.', color='danger', className='d-flex justify-content-center')
    else:
        return dbc.Alert('Sem indícios de doença cardíaca.', color='secondary', className='d-flex justify-content-center')
