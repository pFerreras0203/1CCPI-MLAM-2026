#print("hello world")

import os, pandas as pd, openpyxl

print(os.getcwd())

dados = pd.read_excel('DadosAula.xlsx', engine='openpyxl')

print(dados)