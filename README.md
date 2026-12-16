# Plus Hours Hub

Projeto do teste da Plus Natural Resources (PNR) para ajudar gestores de projetos de engenharia a saber quem está sobrecarregado e quantas horas já foram gastas.

## O problema

Em projetos de engenharia, os gestores não sabem quem está sobrecarregado e quantas horas já foram gastas em cada projeto. O controle fica espalhado e fica difícil distribuir o trabalho.

## A solução

Um dashboard que mostra as horas gastas por projeto, a alocação da equipe e um alerta de sobrecarga, tudo em um só lugar.

## O que o sistema faz

- Mostra o total de horas por projeto
- Mostra a alocação de cada pessoa da equipe
- Alerta quem está sobrecarregado
- Lista os lançamentos de horas
- Permite adicionar e excluir lançamentos
- Salva tudo no banco de dados

## Como usar

1. Abre o site no ar
2. Cadastra o projeto, a pessoa e as horas
3. Vê o dashboard com horas por projeto e alocação
4. Vê o alerta de quem está sobrecarregado

## Como rodar no computador

```bash
pip install -r requirements.txt
python app.py
