# Calculadora em Python com script.sh #

## O que é? 
Esse projeto é uma **calculadora simples** desenvolvida em **Python** e acompanhada de um **script shell** que facilita a sua execução.
O objetivo é permitir que o usuário realize operações matemáticas básicas de forma automatizada no terminal, sem precisar abrir o Python manualmente.

## Objetivo
- Projeto para o curso de Analista de Dados na EBAC
- Praticar a criação de scripts em Python
- Automatizar a execução de um programa usando Bash
- Hospedar e documentar o código no GitHub

##Como baixar
Forma 1: Clonar o repositório pelo Git 
Requer que você tenha o Git instalado
 >> Git clone 

Forma 2: Baixar o arquivo ZIP
 >> Vá até o repositório no GitHub
 >> Clique em Code > Download ZIP
 >> Extraia o arquivo no local desejado

## Como executar o arquivo 
- Abra o terminal
- Vá até a pasta do projeto: cd/caminho/do/projeto
- Torne o script executável: chmod +x calculadora01.sh
- Execute o script: ./calculadora01.sh

#Explicação do código Python (calculadora01.py)
- Define funções para soma, subtração, multiplicação e divisão
- Solicita ao usuário: 
   > Tipo de operação (+, -, *, /) ou sair para encerrar
   > Dois números inteiros
- Valida entradas para garantir que sejam números
- Evita divisão por zero, mostrando mensagem de erro
- Permite várias operações até que o usuário digite sair
