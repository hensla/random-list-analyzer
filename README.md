# 📊 random-list-analyzer

Gera uma lista com 20 números inteiros aleatórios entre 1 e 50 e calcula automaticamente a **soma total**, o **maior valor** e o **menor valor** da lista.

---

## 📋 Descrição

Script Python de linha de comando que demonstra conceitos fundamentais da linguagem:

- Geração de números aleatórios com o módulo `random`
- Acumulador de soma com variável incremental
- Rastreamento de maior e menor valor com condicionais
- Manipulação de listas com `append()`
- Formatação de saída com f-strings e `\n`

---

## 🚀 Como usar

### Pré-requisitos

- Python 3.6 ou superior instalado

### Executando o script

```bash
python main.py
```

### Exemplo de execução

```
[34, 2, 47, 18, 5, 29, 41, 13, 50, 7, 22, 38, 1, 44, 16, 9, 31, 25, 48, 11]
491
50
1
```

A saída exibe, em ordem:
1. A lista gerada
2. A soma de todos os elementos
3. O maior valor encontrado
4. O menor valor encontrado

---

## 🧠 Como funciona

1. Uma lista vazia e os acumuladores `soma`, `maior` e `menor` são inicializados
2. O laço `for` executa 20 vezes, gerando um número aleatório entre 1 e 50 a cada iteração
3. O número é adicionado à `soma` e à `lista`
4. Condicionais atualizam `maior` e `menor` conforme necessário
5. Ao final, todos os resultados são exibidos formatados

---

## ⚠️ Bug sutil na versão original

O bloco `if / elif` usado para rastrear maior e menor tem uma falha lógica: como são condições mutuamente exclusivas encadeadas, um número que seja simultaneamente o maior **e** o menor (ex: primeiro elemento) pode não atualizar `menor` corretamente. O correto é usar dois `if` independentes:

```python
# ❌ elif faz com que menor só seja testado quando a não é maior
if a > maior:
    maior = a
elif a < menor:
    menor = a

# ✅ dois ifs independentes garantem verificação correta
if a > maior:
    maior = a
if a < menor:
    menor = a
```

---

## 📁 Estrutura do projeto

```
random-list-analyzer/
└── main.py
```

---

## 🛠️ Tecnologias

- **Python 3** — linguagem principal
- **random** — módulo da biblioteca padrão

---

## 📚 Conceitos demonstrados

| Conceito            | Aplicação no código                  |
|---------------------|--------------------------------------|
| Módulo random       | `random.randint(1, 50)`              |
| Acumulador de soma  | `soma += a`                          |
| Rastreamento min/max| `if a > maior / if a < menor`        |
| Listas              | `lista.append(a)`                    |
| f-strings           | `f"{lista}\n{soma}\n{maior}\n{menor}"`|

---

## 💡 Possíveis melhorias

- Usar as funções nativas `sum()`, `max()` e `min()` para comparar com a implementação manual
- Calcular também a **média** dos valores
- Permitir que o usuário defina a quantidade de números e o intervalo
- Exibir os resultados com rótulos mais descritivos
- Ordenar a lista antes de exibir

---

## 📄 Licença MIT

Este projeto está sob a licença MIT.

---

> Projeto didático para praticar lógica de programação, laços e análise de dados simples em Python.
