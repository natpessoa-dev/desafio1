import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title = 'DashVacina', layout = 'wide')

st.title('Dados sobre vacinação - Covid-19')

df = pd.read_csv('/content/vacinacao_corrigido.csv')

df['date'] = pd.to_datetime(df['date'])

fig1 = px.line(df, x = 'date', y = 'total_vaccinations',
               color = 'location', title = 'Total de Vacinações por país')
fig1.update_layout(xaxis_title = 'Data', yaxis_title = 'Total de pessoas vacinadas')
fig1.show()

st.plotly_chart(fig1, use_container_width=True)

filtro1 = df.query('location == "BRAZIL" or location == "INDIA" or location == "UNITED STATES"')

fig2 = px.pie(filtro1, values = 'people_fully_vaccinated', names = 'location', title = 'Pessoas vacinadas: Brasil x Índia x EUA')
fig2.show()

st.plotly_chart(fig2, use_container_width=True)



"""4. Acerca do painel, faça:
a. Usando st.plotly_chart() garanta que todos os gráficos serão plotados no
streamlit.
b. Crie um repositório no Github chamado “desafio1” e insira todo código
Python num arquivo chamado main.py
c. Crie o arquivo “requirements.txt” com os nomes das bibliotecas usadas;
d. Suba seu conjunto de dados para o Github;
e. Link seu Github com o streamlit.io e visualize seu painel.
"""
