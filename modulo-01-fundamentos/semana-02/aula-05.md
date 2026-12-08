# Aula 5 — Condicionais em Python

Estudada em 03 e 04/12/2026. Conteúdo antecipado da semana 3, em consolidação.

## Conceitos

- if: executa o bloco quando a condição é verdadeira.
- else: executa o caminho alternativo quando a condição é falsa.
- Operadores de comparação: >, <, >=, <=, == e !=.
- Indentação delimita os blocos; instruções fora deles não dependem da condição.
- Validar a regra de negócio antes de calcular quando esse for o requisito.

## Prática de prevenção a fraudes

Regra fictícia: compras superiores a R$ 1.000 seguem para análise manual; as demais são aprovadas automaticamente. A estudante classificou corretamente 800, 1000 e 1500 e explicou a importância do limite. Em exercício anterior, corrigiu uma regra com limite de 2000 após orientação.

## Prática de estoque

Dados: estoque 120, pedido 45, preço unitário 25. Se houver estoque suficiente, calcular e apresentar o total; caso contrário, informar estoque insuficiente.

Sequência identificada corretamente: receber dados, validar estoque, calcular se autorizado, apresentar resultado.

### Tentativas e correções

- Pseudocódigo inicial usou comparação estrita e omitiu o cálculo. A igualdade também deve autorizar a compra.
- Após orientação, escreveu corretamente a condição e a mensagem indentada:

```python
if pedido <= estoque:
    print("Compra autorizada")
```

- Em outra tentativa, calculou total antes do if. Isso executa o cálculo mesmo quando o pedido é negado.
- Na última tentativa, colocou a multiplicação dentro do bloco, mas alterou a condição:

```python
if pedido <= estoque <= pedido:
    print("Compra autorizada", pedido * preco)
```

A comparação encadeada exige as duas relações verdadeiras; nesse caso, equivale a exigir igualdade entre pedido e estoque. O cálculo no print é válido, mas não atende ao requisito de armazenar total.

## Material corrigido

[Exemplos orientados em Python](aula-05-condicionais.py). São soluções didáticas preparadas pelo tutor, não entregas independentes da estudante.

| Estoque | Pedido | Resultado esperado |
|---:|---:|---|
| 120 | 45 | Compra autorizada; total 1125 |
| 120 | 120 | Compra autorizada; total 3000 |
| 120 | 150 | Estoque insuficiente |

## Avaliação

Conteúdo estudado, aplicação parcialmente demonstrada com orientação. Sem nota global atribuída. Autonomia, retenção e execução do código final pela estudante não verificadas. Revisar comparação, indentação, ordem de execução e tradução de requisitos em novos contextos, seguindo a aprendizagem em espiral. A calculadora web permanece com validação e publicação pendentes.
