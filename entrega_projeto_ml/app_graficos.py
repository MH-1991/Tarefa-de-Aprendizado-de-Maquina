# -*- coding: utf-8 -*-
from ucimlrepo import fetch_ucirepo
import plotly.express as px

heart = fetch_ucirepo(id=45)
df = heart.data.features.copy()
df['doenca'] = 1 * (heart.data.targets > 0)

fig = px.histogram(df, x='age', nbins=30, title='Distribuição de Idade', color='doenca')
fig.update_layout(xaxis_title='Idade', yaxis_title='Frequência')
fig.show()
