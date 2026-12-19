# Simulador de Financiamento

Projeto simples que fiz para praticar Python e entender melhor como funciona um financiamento de imóvel. O programa pede o valor do imóvel, a entrada, o prazo em anos e a taxa de juros ao ano, e compara os dois sistemas mais usados: SAC e Price.

Para cada sistema ele mostra a primeira parcela, a última parcela, o total de juros pago até o fim e a renda mensal sugerida, considerando que a parcela pode comprometer até 30% da renda. No final ele diz qual dos dois sai mais barato em juros.

## Como rodar

Precisa só do Python instalado, sem nenhuma biblioteca externa:

```
python main.py
```

Um exemplo para testar: imóvel de 300.000, entrada de 60.000, prazo de 30 anos e taxa de 10,5% ao ano.

## O que eu aprendi

Nesse projeto pratiquei funções, laços de repetição para calcular as parcelas mês a mês e a conversão da taxa anual para mensal. Também aprendi a formatar os valores em real do jeito brasileiro e a tratar os dados que a pessoa digita, aceitando vírgula ou ponto.
