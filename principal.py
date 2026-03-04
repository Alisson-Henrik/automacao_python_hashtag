import pyautogui as autogui
import pandas
import time

tabela = pandas.read_csv('produtos.csv')


autogui.PAUSE = 1

#Entra no Chrome
autogui.press('win')
autogui.write('chrome')
autogui.press('enter')
autogui.press('tab')
autogui.press('enter')

#Entra no site que vai ser alimentado
autogui.write('https://dlp.hashtagtreinamentos.com/python/intensivao/tabela')
autogui.press('enter')
time.sleep(5)

autogui.PAUSE = 0.3
#Começando o preenchimento dos dados
for linha in tabela.index:
    autogui.click(683,255)
    autogui.hotkey('ctrl','a')
    codigo = str(tabela.loc[linha,'codigo'])
    autogui.write(codigo)
    autogui.press('tab')
    marca = str(tabela.loc[linha,'marca'])
    autogui.write(marca)
    autogui.press('tab')
    tipo = str(tabela.loc[linha,'tipo'])
    autogui.write(tipo)
    autogui.press('tab')
    categoria = str(tabela.loc[linha,'categoria'])
    autogui.write(categoria)
    autogui.press('tab')
    preco_unitario = str(tabela.loc[linha,'preco_unitario'])
    autogui.write(preco_unitario)
    autogui.press('tab')
    custo = str(tabela.loc[linha,'custo'])
    autogui.write(custo)
    autogui.press('tab')
    obs = str(tabela.loc[linha,'obs'])
    if obs != 'nan':
        autogui.write(obs)
    else:
        autogui.press('del')
    autogui.press('tab')
    autogui.press('enter')

    autogui.scroll(5000)
