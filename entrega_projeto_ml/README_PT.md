# Dashboard Interativo — Entrega pronta em Português

Instruções rápidas para entregar a Atividade Avaliativa 3.

1) Instalar dependências:
   conda create --name ml -c conda-forge python=3.13
   conda activate ml
   pip install -r requirements.txt

2) Treinar modelo:
   python treina_modelo.py

3) Testar localmente:
   python main.py
   (abrir http://127.0.0.1:8080)

4) Build Docker (opcional):
   docker build -t dashboard-ml .
   docker run -p 8080:8080 dashboard-ml

5) Deploy (gcloud): usar gcloud builds submit e gcloud run deploy conforme roteiro.

Artefatos a entregar:
- URL do notebook Colab (veja /notebook/EDA_Colab.ipynb)
- URL do repositório GitHub (subir toda a pasta 'entrega_projeto_ml')
- URL do app no Google Cloud Run
