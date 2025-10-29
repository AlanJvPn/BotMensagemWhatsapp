"""
PRECISO AUTOMATIZAR MINHAS MENSAGENS P/ MEUS CLIENTES GOSTARIA DE SABER VALORES, E GOSTARIA QUE ENTRASSEM EM CONTATO COMIGO P/ EXPLICAR MELHOR, QUERO PODER MANDAR MENSAGENS DE COBRANÇA EM DETERMINADO DIA COM CLIENTES COM VENCIMENTO DIFERENTE
"""
import pandas as pd
from urllib.parse import quote
import webbrowser
from time import sleep
import pyautogui
import os 

webbrowser.open('https://web.whatsapp.com/')
sleep(10)
pyautogui.hotkey('ctrl','w')

# Ler planilha com pandas e guardar informações sobre nome, telefone e data de vencimento
df = pd.read_excel("clientes.xlsx", sheet_name="Plan1")

for _, row in df.iterrows():
    # nome, telefone, vencimento (mantendo a ordenação original)
    nome = row.iloc[0]
    telefone = row.iloc[1]
    vencimento = row.iloc[2]
    mensagem = f'Olá {nome} seu boleto vence no dia {vencimento.strftime('%d/%m/%Y')}. Favor pagar no link https://www.link_do_pagamento.com'

    # Criar links personalizados do whatsapp e enviar mensagens para cada cliente
    # com base nos dados da planilha
    try:
        link_mensagem_whatsapp = f'https://web.whatsapp.com/send?phone={telefone}&text={quote(mensagem)}'
        webbrowser.open(link_mensagem_whatsapp)
        sleep(15)

        pyautogui.click(1885,1120, duration=1.5)
        sleep(5)

        pyautogui.hotkey('ctrl','w')
    except Exception as e:
        pyautogui.hotkey('ctrl','w')
        sleep(5)
        print(f'Não foi possível enviar mensagem para {nome}: {e}')
        with open('erros.csv','a',newline='',encoding='utf-8') as arquivo:
            arquivo.write(f'{nome},{telefone}{os.linesep}')
    