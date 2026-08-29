# 🧮 Calculadora Simples

Uma calculadora desktop simples, desenvolvida em Python com [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) para uma interface moderna e com tema escuro.

Projeto feito para praticar lógica de programação, manipulação de interface gráfica e organização de código em módulos.

## ✨ Funcionalidades

- Operações básicas: adição, subtração, multiplicação e divisão
- Interface moderna em modo escuro
- Botão de limpar tudo (`C`) e apagar último dígito (`⌫`)
- Layout inspirado em calculadoras de smartphone

## ⚠️ Limitações conhecidas

- Dividir por zero não é tratado: a operação gera um erro internamente e o campo de resultado não é atualizado, exigindo que o usuário limpe (`C`) e digite novamente
- Clicar em uma operação (`+`, `-`, `×`, `÷`) sem digitar nenhum número antes também não é validado

## 🖥️ Tecnologias utilizadas

- [Python](https://www.python.org/)
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)

## 📁 Estrutura do projeto

```
Calculadora [Simples]/
├── src/
│   ├── main_view.py       # Interface gráfica (janela, botões, layout)
│   └── main_services.py   # Lógica das operações da calculadora
└── README.md
```

## 🚀 Como executar

1. Clone o repositório:
   ```bash
   git clone https://github.com/LaelTrindade/SEU-REPOSITORIO-AQUI.git
   cd SEU-REPOSITORIO-AQUI
   ```

2. Instale a dependência do projeto:
   ```bash
   pip install customtkinter
   ```

3. Execute o programa:
   ```bash
   python src/main_view.py
   ```

## 📌 Status

Projeto simples, feito para fins de estudo e composição de portfólio.

---

Desenvolvido por **Lael Trindade**
