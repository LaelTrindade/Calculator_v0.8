import customtkinter as ctk
from tkinter import *
from main_services import exibir_numero, deletar_numero, deletar_tudo, preparar_soma, preparar_subtracao, preparar_multiplicacao, preparar_divisao, resultado

app = ctk.CTk()
app.title('Calculadora')
app.geometry('325x400')
app.resizable(False, False)

ctk.set_appearance_mode('Dark')
ctk.set_default_color_theme('dark-blue')

entry_1 = ctk.CTkEntry(app,
    width = 310,
    height = 50,
    border_width = 1,
    corner_radius = 10,
    justify = 'right',
    font = ('Roboto', 24))

entry_1.place(relx = 0.5, y = 40, anchor = 'center')
entry_1.configure(state = 'disabled')

frame_1 = ctk.CTkFrame(app,
    width = 295,
    height = 325,
    corner_radius = 20,
    fg_color = '#18181B')

frame_1.place(relx = 0.5, y = 235, anchor = 'center')

frame_2 = ctk.CTkFrame(frame_1,
    width = 315,
    height = 60,
    corner_radius = 10,
    fg_color = 'white')

frame_2.place(x = 0, y = 0)

button_clear = ctk.CTkButton(frame_1,
    width = 55,
    height = 55,
    corner_radius = 10,
    font = ('Roboto Medium', 18),
    text = 'C',
    cursor = 'hand2',
    fg_color = '#B91C1C',
    hover_color = '#DC2626',
    command = lambda: deletar_tudo(entry_1))

button_clear.place(x = 5, y = 5)

button_divisao = ctk.CTkButton(frame_1,
    width = 55,
    height = 55,
    corner_radius = 10,
    font = ('Roboto Medium', 18),
    text = '÷',
    cursor = 'hand2',
    fg_color = '#5B21B6',
    hover_color = '#6D28D9',
    command = lambda: preparar_divisao(entry_1))

button_divisao.place(x = 64, y = 5)

button_multiplicacao = ctk.CTkButton(frame_1,
    width = 55,
    height = 55,
    corner_radius = 10,
    font = ('Roboto Medium', 18),
    text = '×',
    cursor = 'hand2',
    fg_color = '#5B21B6',
    hover_color = '#6D28D9',
    command = lambda: preparar_multiplicacao(entry_1))

button_multiplicacao.place(x = 123, y = 5)

button_apagar = ctk.CTkButton(frame_1,
    width = 110,
    height = 55,
    corner_radius = 10,
    font = ('Roboto Medium', 14),
    text = '⌫',
    cursor = 'hand2',
    fg_color = '#B91C1C',
    hover_color = '#DC2626',
    command = lambda: deletar_numero(entry_1))

button_apagar.place(x = 182, y = 5)

frame_3 = ctk.CTkFrame(frame_1,
    width = 60,
    height = 263,
    corner_radius = 10,
    fg_color = 'white')

frame_3.place(x = 235, y = 61)

button_soma = ctk.CTkButton(frame_3,
    width = 55,
    height = 55,
    corner_radius = 10,
    font = ('Roboto Medium', 18),
    text = '+',
    cursor = 'hand2',
    fg_color = '#5B21B6',
    hover_color = '#6D28D9',
    command = lambda: preparar_soma(entry_1))

button_soma.place(x = 0, y = 2)

button_subtracao = ctk.CTkButton(frame_3,
    width = 55,
    height = 55,
    corner_radius = 10,
    font = ('Roboto Medium', 18),
    text = '-',
    cursor = 'hand2',
    fg_color = '#5B21B6',
    hover_color = '#6D28D9',
    command = lambda: preparar_subtracao(entry_1))

button_subtracao.place(x = 0, y = 62)

button_resultado = ctk.CTkButton(frame_3,
    width = 55,
    height = 138,
    corner_radius = 10,
    font = ('Roboto Medium', 18),
    text = '=',
    cursor = 'hand2',
    fg_color = '#166534',
    hover_color = '#15803D',
    command = lambda: resultado(entry_1))

button_resultado.place(x = 0, y = 122)

frame_2.configure(fg_color = 'transparent')
frame_3.configure(fg_color = 'transparent')

frame_4 = ctk.CTkFrame(frame_1,
    width = 232,
    height = 258,
    fg_color = 'gray')

frame_4.place(x = 0, y = 65)

x = 5

for numero in range (7, 10):

    button_num = ctk.CTkButton(frame_4,
        width = 60,
        height = 60,
        corner_radius = 30,
        font = ('Roboto Medium', 18),
        text = str(numero),
        cursor = 'hand2',
        fg_color = '#5A5A66',
        hover_color = '#6B6B78',
        command = lambda n = numero: exibir_numero(entry_1, n))

    button_num.place(x = x, y = 0) 

    x += 75

x = 5

for numero in range (4, 7):

    button_num = ctk.CTkButton(frame_4,
        width = 60,
        height = 60,
        corner_radius = 30,
        font = ('Roboto Medium', 18),
        text = str(numero),
        cursor = 'hand2',
        fg_color = '#5A5A66',
        hover_color = '#6B6B78',
        command = lambda n = numero: exibir_numero(entry_1, n))

    button_num.place(x = x, y = 65) 

    x += 75

x = 5

for numero in range (1, 4):

    button_num = ctk.CTkButton(frame_4,
        width = 60,
        height = 60,
        corner_radius = 30,
        font = ('Roboto Medium', 18),
        text = str(numero),
        cursor = 'hand2',
        fg_color = '#5A5A66',
        hover_color = '#6B6B78',
        command = lambda n = numero: exibir_numero(entry_1, n))

    button_num.place(x = x, y = 130) 

    x += 75

button_num = ctk.CTkButton(frame_4,
        width = 60,
        height = 60,
        corner_radius = 30,
        font = ('Roboto Medium', 18),
        text = '0',
        cursor = 'hand2',
        fg_color = '#5A5A66',
        hover_color = '#6B6B78',
        command = lambda: exibir_numero(entry_1, 0))

button_num.place(x = 5, y = 195)

frame_4.configure(fg_color = 'transparent')

app.mainloop()