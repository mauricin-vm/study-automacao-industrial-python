# Sistema de Produção Industrial

Controle de Qualidade de Peças com Python

## Descrição do Projeto

Sistema de Produção Industrial é uma aplicação desenvolvida em Python para controle de qualidade em uma linha de produção. O programa permite cadastrar peças, validá-las automaticamente com base em critérios de qualidade, armazená-las em caixas e gerar relatórios de produção.

O projeto possui duas versões: uma via terminal (linha de comando) e outra com interface gráfica utilizando **Tkinter**, biblioteca nativa do Python.

## Objetivo do Projeto

Este projeto foi desenvolvido para fins acadêmicos na disciplina de **Algoritmos e Lógica de Programação** (UniFECAF + Rocketseat), com o objetivo de demonstrar a aplicação de conceitos de programação orientada a objetos, estruturas de dados, validação de entrada e interface gráfica para resolver um problema real de controle de qualidade industrial.

## Funcionalidades Principais

- Cadastro de peças com validação automática de qualidade
- Classificação em aprovada ou reprovada com listagem de motivos
- Armazenamento automático em caixas (10 peças por caixa)
- Listagem de peças aprovadas e reprovadas
- Remoção de peças (exceto peças em caixas fechadas)
- Listagem de caixas fechadas com quantidade de peças
- Relatório final com totais e motivos de reprovação
- Interface gráfica com abas, tabelas e barra de progresso

## Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| **Python 3** | Linguagem de programação principal |
| **Tkinter** | Interface gráfica nativa (sem dependências extras) |
| **ttk.Treeview** | Tabelas para listagem de peças e caixas |
| **ttk.Notebook** | Navegação por abas na interface gráfica |

## Critérios de Aprovação

Cada peça cadastrada é validada automaticamente com base em três critérios:

| Critério | Valor Aceito |
|---|---|
| Peso | Entre 95g e 105g |
| Cor | Azul ou Verde |
| Comprimento | Entre 10cm e 20cm |

Se a peça atende todos os critérios, é aprovada. Caso contrário, é reprovada e os motivos são listados.

## Sistema de Caixas

- Peças aprovadas são armazenadas em uma caixa
- Quando a caixa atinge 10 peças, ela é fechada automaticamente e uma nova caixa é iniciada
- Peças em caixas fechadas não podem ser removidas

## Como Rodar

### Pré-requisitos

- Python 3.x instalado ([download](https://www.python.org/downloads/))
- Não é necessário instalar nenhuma biblioteca extra

### Versão Terminal

```bash
python sistema_producao.py
```

O menu interativo será exibido no terminal:

```
1. Cadastrar nova peça
2. Listar peças aprovadas/reprovadas
3. Remover peça cadastrada
4. Listar caixas fechadas
5. Gerar relatório final
0. Sair
```

### Versão Interface Gráfica

```bash
python sistema_producao_gui.py
```

Uma janela será aberta com abas para cada funcionalidade: Cadastrar Peça, Peças Cadastradas, Caixas Fechadas e Relatório Final.

## Exemplos de Entradas e Saídas

### Peça Aprovada

```
Escolha uma opção: 1
ID da peça: P001
Peso (g): 100
Cor: azul
Comprimento (cm): 15

Peça APROVADA
```

### Peça Reprovada (peso fora do padrão)

```
Escolha uma opção: 1
ID da peça: P002
Peso (g): 50
Cor: azul
Comprimento (cm): 12

Peça REPROVADA
Motivos: Peso fora do padrão (95g a 105g)
```

### Peça Reprovada (múltiplos motivos)

```
Escolha uma opção: 1
ID da peça: P003
Peso (g): 200
Cor: amarelo
Comprimento (cm): 5

Peça REPROVADA
Motivos: Peso fora do padrão (95g a 105g), Cor inválida (apenas azul ou verde), Comprimento fora do padrão (10cm a 20cm)
```

### Listagem de Peças

```
Escolha uma opção: 2

--- PEÇAS APROVADAS ---
ID: P001

--- PEÇAS REPROVADAS ---
ID: P002 -> Peso fora do padrão (95g a 105g)
ID: P003 -> Peso fora do padrão (95g a 105g), Cor inválida (apenas azul ou verde), Comprimento fora do padrão (10cm a 20cm)
```

### Remoção de Peça

```
Escolha uma opção: 3
Digite o ID da peça para remover: P002
Peça removida com sucesso.
```

### Caixa Fechada (após cadastrar 10 peças aprovadas)

```
Peça APROVADA
Caixa fechada com 10 peças.
```

### Relatório Final

```
Escolha uma opção: 5

===== RELATÓRIO FINAL =====
Total de peças aprovadas: 10
Total de peças reprovadas: 2

Motivos de reprovação:
- Peso fora do padrão (95g a 105g): 2
- Cor inválida (apenas azul ou verde): 1
- Comprimento fora do padrão (10cm a 20cm): 1

Total de caixas fechadas: 1
```

## Estrutura do Repositório

```
sistema_producao.py       -> Versão terminal (linha de comando)
sistema_producao_gui.py   -> Versão interface gráfica (Tkinter)
README.md                 -> Este arquivo
```

## Autor

**Maurício Valente Martins**

Projeto acadêmico com foco em automação industrial e controle de qualidade.
