# Aula 7 — Operadores lógicos e booleanos

08/12/2026 · Semana 3

## Conceitos
- bool: True ou False, sem aspas.
- and: ambas as condições verdadeiras.
- or: pelo menos uma condição verdadeira.
- not: inverte o valor lógico.
- if/else: seleciona o bloco conforme a condição.
- Parênteses agrupam condições; atribuição usa =; print() não exige dois-pontos.

## Prática
- Classificação de compras internacionais acima de 2000: 4/4.
- and: compra 1800, cadastro 15 dias; limites > 1500 e < 30. Corrigiu representação numérica, if minúsculo e distinção entre dado e limite. Execução bem-sucedida relatada.
- or: compra 1200, sete tentativas; limites > 3000 ou > 5. Corrigiu atribuição e print.
- not: cartão inativo (False). Corrigiu tipo de dado e posição do operador. Reforço de booleanos: 4/4.
- Desafio final: identificou quatro variáveis e três operadores sem solução completa; corrigiu agrupamento, ordem da comparação e print após feedback.

[Código corrigido](aula-07-operadores-logicos.py)

## Desafio final
Regra fictícia: análise manual se (compra > 3000 e cadastro < 30 dias), ou tentativas > 5, ou cartão inativo. Caso contrário, aprovar.

| Compra | Cadastro (dias) | Tentativas | Cartão ativo | Resultado relatado |
|---:|---:|---:|---|---|
| 3500 | 10 | 2 | True | Análise Manual |
| 1500 | 60 | 2 | True | Compra Aprovada |
| 500 | 60 | 7 | True | Análise Manual |
| 500 | 60 | 2 | False | Análise Manual |
| 3000 | 30 | 5 | True | Compra Aprovada |

Cinco resultados informados correspondem aos esperados, sem execução independente pelo tutor.

## Avaliação
Nota pedagógica estimada: 8,8/10. Interpretação 10; variáveis 9; operadores 9; booleanos 9; sintaxe 7; autonomia 7,5; testes 10. Entrega final corrigida com orientação; autonomia e retenção ainda precisam ser verificadas. Revisar sintaxe e comparações em atividades futuras.

Próxima aula: English for Tech — explicando regras de negócio e decisões.
