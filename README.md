# Calculator [v0.8]

Calculadora desktop simples, desenvolvida em Python com [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter), com interface moderna e tema escuro. Projeto feito para praticar lógica de programação, manipulação de interface gráfica e organização de código em módulos.

## ✨ Funcionalidades

* Operações básicas: adição, subtração, multiplicação (`×`) e divisão (`÷`)
* Interface moderna em modo escuro
* Botão de limpar tudo (`C`) e de apagar o último dígito (`⌫`)
* Layout inspirado em calculadoras de smartphone

## 🛠️ Tecnologias utilizadas

* [Python](https://www.python.org/)
* [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) — interface gráfica

## 📁 Estrutura do projeto

```
Calculator_v0.8/
├── src/
│   ├── main_view.py       # Interface gráfica (janela, botões, layout)
│   └── main_services.py   # Lógica das operações da calculadora
└── README.md
```

## ▶️ Como executar

1. Clone o repositório

```
git clone https://github.com/LaelTrindade/Calculator_v0.8.git
cd Calculator_v0.8
```

2. Instale a dependência

```
pip install customtkinter
```

3. Execute o projeto

```
python src/main_view.py
```

Windows: se `python` não funcionar, tente `py src/main_view.py`. Linux: se der erro de `tkinter`, instale com `sudo apt install python3-tk`.

## ⚠️ Estado atual e limitações conhecidas

* Divisão por zero não é tratada: a operação gera um erro internamente e o campo de resultado não é atualizado, exigindo limpar (`C`) e digitar novamente.
* Clicar em uma operação (`+`, `-`, `×`, `÷`) sem digitar nenhum número antes também não é validado.

## 🚀 Possíveis melhorias futuras

* Tratar a divisão por zero com uma mensagem na tela
* Validar o clique em operadores quando ainda não há número digitado

## 👤 Autoria

Projeto desenvolvido por Lael Trindade.
