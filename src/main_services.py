n1 = None
n2 = None
operacao = None

def exibir_numero(entry, num):
    entry.configure(state = 'normal')
    entry.insert('end', str(num))
    entry.configure(state = 'disabled')

def deletar_numero(entry):
    valor_atual = entry.get()

    if valor_atual:
        entry.configure(state = 'normal')
        entry.delete(len(valor_atual) - 1, 'end')
        entry.configure(state = 'disabled')

def deletar_tudo(entry):
    entry.configure(state = 'normal')
    entry.delete(0, 'end')
    entry.configure(state = 'disabled')


def preparar_soma(entry):
    global n1, operacao

    n1 = entry.get()
    operacao = '+'

    deletar_tudo(entry)

def preparar_subtracao(entry):
    global n1, operacao

    n1 = entry.get()
    operacao = '-'

    deletar_tudo(entry)

def preparar_multiplicacao(entry):
    global n1, operacao

    n1 = entry.get()
    operacao = '×'

    deletar_tudo(entry)

def preparar_divisao(entry):
    global n1, operacao

    n1 = entry.get()
    operacao = '÷'

    deletar_tudo(entry)


def resultado(entry):
    global n2

    n2 = entry.get()

    if operacao == '+':
        resultado_final = float(n1) + float(n2)

        entry.configure(state = 'normal')
        entry.delete(0, 'end')
        entry.insert('end', resultado_final)
        entry.configure(state = 'disabled')

    if operacao == '-':
        resultado_final = float(n1) - float(n2)

        entry.configure(state = 'normal')
        entry.delete(0, 'end')
        entry.insert('end', resultado_final)
        entry.configure(state = 'disabled')

    if operacao == '×':
        resultado_final = float(n1) * float(n2)
        
        entry.configure(state = 'normal')
        entry.delete(0, 'end')
        entry.insert('end', resultado_final)
        entry.configure(state = 'disabled')

    if operacao == '÷':
        resultado_final = float(n1) / float(n2)
        
        entry.configure(state = 'normal')
        entry.delete(0, 'end')
        entry.insert('end', resultado_final)
        entry.configure(state = 'disabled')