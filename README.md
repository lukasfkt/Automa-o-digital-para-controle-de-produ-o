# Sistema de Automação Digital - Gestão de Peças, Qualidade e Armazenamento

Protótipo em Python desenvolvido como trabalho da disciplina **Algoritmos e Lógica de Programação** (UniFECAF).

O sistema automatiza a inspeção de qualidade de peças em uma linha de montagem industrial, substituindo a conferência manual por regras lógicas aplicadas no momento do cadastro.

---

## 1. Funcionamento

### Regras de qualidade
Uma peça é considerada **APROVADA** somente quando atende aos três critérios simultaneamente:

| Critério     | Valor aceito               |
|--------------|----------------------------|
| Peso         | entre **95g e 105g**       |
| Cor          | **azul** ou **verde**      |
| Comprimento  | entre **10cm e 20cm**      |

Se algum critério falhar, a peça é **REPROVADA** e o sistema registra todos os motivos da reprovação (peso, cor e/ou comprimento).

### Armazenamento em caixas
- Cada caixa comporta até **10 peças aprovadas**.
- Quando a caixa atinge a capacidade máxima, ela é **fechada automaticamente** e uma nova caixa é iniciada.
- Caixas fechadas são **imutáveis** (não permitem remoção de peças) para garantir a rastreabilidade do lote.

### Persistência
Os dados são gravados em `dados.json` a cada alteração e recarregados na próxima execução. Isso inclui as peças, as caixas fechadas, a caixa em aberto e o contador sequencial de IDs.

---

## 2. Como rodar

### Requisitos
- Python 3.8 ou superior
- Nenhuma dependência externa (apenas biblioteca padrão)

### Passo a passo
```bash
# 1. Clone o repositório
git clone <url-do-repositorio>
cd automacao-digital

# 2. Execute o programa
python3 main.py
```

No Windows, use `python main.py`.

---

## 3. Estrutura do Menu

```
1 - Cadastrar nova peça
2 - Listar peças aprovadas/reprovadas
3 - Remover peça cadastrada
4 - Listar caixas fechadas
5 - Gerar relatório final
0 - Sair
```

---

## 4. Exemplos de entrada e saída

### Exemplo 1 - Cadastrar peça APROVADA

```
Opção: 1

--- Cadastro de Nova Peça ---
Peso (g): 100
Cor: azul
Comprimento (cm): 15

[OK] Peça 1 APROVADA e enviada para a caixa atual.
```

### Exemplo 2 - Cadastrar peça REPROVADA (múltiplos motivos)

```
Opção: 1

--- Cadastro de Nova Peça ---
Peso (g): 80
Cor: vermelha
Comprimento (cm): 5

[X] Peça 2 REPROVADA. Motivos:
   - Peso fora do padrão (80.0g) - esperado entre 95.0g e 105.0g
   - Cor inválida ('vermelha') - esperado: azul ou verde
   - Comprimento fora do padrão (5.0cm) - esperado entre 10.0cm e 20.0cm
```

### Exemplo 3 - Fechamento automático de caixa

```
[CAIXA] Caixa #1 atingiu 10 peças e foi fechada.
```

### Exemplo 4 - Relatório final

```
==================================================
       RELATÓRIO FINAL - CONTROLE DE QUALIDADE
==================================================

Total de peças processadas : 12
  - Aprovadas              : 10
  - Reprovadas             : 2

Motivos de reprovação (agregados):
  - Peso fora do padrão: 2 ocorrência(s)
  - Cor inválida: 1 ocorrência(s)

Armazenamento:
  - Caixas fechadas        : 1
  - Caixa em aberto        : 0/10 peça(s)
  - Total de caixas usadas : 1

Taxa de aprovação        : 83.3%
==================================================
```

---

## 5. Arquitetura do código

O projeto foi modularizado para manter cada responsabilidade isolada e o código fácil de ler:

| Arquivo           | Responsabilidade                                                    |
|-------------------|----------------------------------------------------------------------|
| `main.py`         | Menu interativo e loop principal do programa                         |
| `pecas.py`        | Cadastro, listagem, validação de qualidade e remoção de peças        |
| `caixas.py`       | Empacotamento em caixas (10 peças) e fechamento automático           |
| `relatorio.py`    | Relatório final consolidado com contagens e motivos agregados        |
| `persistencia.py` | Leitura/gravação do estado em `dados.json`                           |

### Conceitos de lógica aplicados
- **Estruturas de decisão** (`if`/`elif`) nas regras de qualidade e nas opções do menu.
- **Estruturas de repetição** (`while True`) para o menu e (`for`) nas listagens e agregações.
- **Funções** com responsabilidade única.
- **Estruturas de dados**: listas e dicionários para representar peças e caixas.
- **Tratamento de exceções** (`try/except`) para proteger o programa contra entradas inválidas do usuário.
- **Constantes nomeadas** para os limites de qualidade, facilitando manutenção.

---

## 6. Observações

- Os IDs são gerados automaticamente pelo sistema (sequencial crescente) e persistem entre execuções.
- Peças reprovadas e peças ainda na caixa em aberto podem ser removidas. Peças já empacotadas em caixas fechadas **não** podem ser removidas.
- Para reiniciar os dados do zero, basta apagar o arquivo `dados.json`.
