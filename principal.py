import pyautogui as autogui
import pandas
import time

tabela = pandas.read_csv('produtos.csv') #lendo produtos.csv para usar dados da tabela


autogui.PAUSE = 1 #Usado para conseguir dar um tempo a cada ação do pyautogui, PAUSE em maiusculo indica uma constante.

#Entra no Chrome
autogui.press('win') #.press é um modulo para pressionar teclas
autogui.write('chrome') #.write é para escrever 
autogui.press('enter') 
autogui.press('tab')
autogui.press('enter')

#Entra no site que vai ser alimentado
autogui.write('https://dlp.hashtagtreinamentos.com/python/intensivao/tabela')
autogui.press('enter')
time.sleep(5) # .sleep é um modulo da biblioteca time, usado para pausar o código enquanto algo carrega

autogui.PAUSE = 0.3
#Começando o preenchimento dos dados
for linha in tabela.index: # tabela foi lida do documento produtos.csv acima com pandas
    autogui.click(683,255) #.click usado para clicar em lugares da tela, passando posição de x e y
    autogui.hotkey('ctrl','a') #.hotkey usado para pressionar duas teclas ao mesmo tempo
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
