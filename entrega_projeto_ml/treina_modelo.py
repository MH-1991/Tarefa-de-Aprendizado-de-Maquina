# -*- coding: utf-8 -*-
from ucimlrepo import fetch_ucirepo
import pandas as pd
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib

heart = fetch_ucirepo(id=45)
df = heart.data.features.copy()
df['doenca'] = 1 * (heart.data.targets > 0)

X = df.drop(columns='doenca')
y = df['doenca']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

model = XGBClassifier(n_estimators=200, max_depth=4, learning_rate=0.1, random_state=42, n_jobs=4)
model.fit(X_train, y_train)

print(classification_report(y_test, model.predict(X_test)))

medianas = X.median(numeric_only=True)
joblib.dump(model, 'modelo_xgboost.pkl')
joblib.dump(medianas, 'medianas.pkl')
print('Modelos salvos: modelo_xgboost.pkl, medianas.pkl')
