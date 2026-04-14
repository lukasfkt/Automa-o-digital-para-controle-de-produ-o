# Parte Teórica - Análise e Discussão

## 1. Contextualização do Desafio

A indústria brasileira enfrenta um gargalo recorrente nas suas linhas de produção: a inspeção manual de qualidade. Quando um operador humano precisa verificar peso, cor e dimensões de cada peça fabricada, o processo se torna lento, sujeito a falhas por fadiga e inconsistente entre turnos diferentes. Segundo dados da Confederação Nacional da Indústria (CNI), empresas que adotam automação digital em seus processos de controle de qualidade conseguem reduzir em até 30% os custos operacionais e diminuir significativamente o retrabalho.

A automação digital resolve esse problema ao substituir a conferência subjetiva do operador por regras lógicas precisas e repetíveis. Um sistema automatizado não se cansa, não esquece critérios e processa cada peça da mesma forma, seja a primeira do dia ou a milésima. Além disso, permite a geração instantânea de relatórios, algo que manualmente demandaria horas de compilação de dados em planilhas.

O desafio proposto simula exatamente esse cenário: criar um protótipo em Python que receba dados de peças, aplique critérios de aprovação automaticamente, organize as peças aprovadas em caixas e gere relatórios consolidados - tudo sem intervenção manual no processo decisório.

---

## 2. Estruturação do Raciocínio Lógico

O sistema foi desenvolvido com base em quatro pilares fundamentais da lógica de programação:

### Estruturas de Decisão (if/elif/else)

O coração do sistema está na função `validar_peca`, que aplica os três critérios de qualidade simultaneamente:

- **Peso** entre 95g e 105g
- **Cor** azul ou verde
- **Comprimento** entre 10cm e 20cm

Cada critério é avaliado de forma independente, e a peça só é aprovada se passar em **todos** ao mesmo tempo. Quando reprovada, o sistema registra **todos** os motivos, não apenas o primeiro encontrado. Isso foi uma decisão de projeto importante, pois permite que o operador corrija todos os problemas de uma vez, em vez de descobrir um motivo novo a cada tentativa.

No menu principal, estruturas de decisão (`if/elif`) direcionam o fluxo do programa conforme a opção escolhida pelo usuário.

### Funções

O código foi dividido em **cinco módulos**, cada um com responsabilidade clara:

| Módulo | Responsabilidade |
|---|---|
| `main.py` | Menu e fluxo principal |
| `pecas.py` | Cadastro, validação e remoção |
| `caixas.py` | Armazenamento em caixas |
| `relatorio.py` | Geração de relatórios |
| `persistencia.py` | Salvamento e carregamento de dados |

Essa separação segue o princípio de **responsabilidade única**: cada função faz apenas uma coisa e faz bem. Por exemplo, `validar_peca` apenas valida - ela não cadastra, não imprime e não salva. Isso torna o código mais fácil de entender, testar e modificar.

### Estruturas de Condição

As condições foram utilizadas tanto na validação de qualidade quanto na proteção do sistema contra entradas inválidas. Por exemplo, ao cadastrar uma peça, o sistema verifica se o usuário digitou um número válido para peso e comprimento (tratamento com `try/except`), evitando que o programa pare por erro. Também há condições que impedem a remoção de peças já empacotadas em caixas fechadas, protegendo a integridade dos lotes.

### Estruturas de Repetição

Dois tipos de repetição foram utilizados:

- **`while True`**: mantém o menu principal ativo até o usuário escolher sair, e também repete a solicitação de entrada quando o usuário digita um valor inválido (como texto onde se espera número).
- **`for`**: percorre listas de peças para listagem, geração de relatórios e verificação de caixas.

---

## 3. Benefícios e Desafios

### Benefícios percebidos na solução

- **Consistência na inspeção**: os mesmos critérios são aplicados a todas as peças, sem variação humana. Uma peça com 94.9g será reprovada sempre, sem margem para "arredondamento" subjetivo.
- **Rastreabilidade completa**: cada peça recebe um ID sequencial único e fica vinculada à sua caixa. É possível saber exatamente quais peças estão em qual caixa a qualquer momento.
- **Relatórios instantâneos**: o relatório final agrega automaticamente contagens e motivos de reprovação, algo que levaria tempo considerável se feito manualmente.
- **Persistência dos dados**: ao salvar em arquivo JSON, o sistema não perde informações entre execuções, simulando um comportamento mais próximo de um sistema real.
- **Proteção de lotes**: caixas fechadas são imutáveis, impedindo que alguém remova uma peça de um lote já finalizado - prática essencial para controle de qualidade industrial.

### Desafios enfrentados no desenvolvimento

- **Gerenciamento de estado entre módulos**: manter peças, caixas e o contador de IDs sincronizados entre diferentes partes do código exigiu uma estrutura central de dados (dicionário `estado`) compartilhada entre todos os módulos.
- **Remoção de peças com restrição**: definir as regras de remoção (permitir para peças reprovadas e da caixa atual, bloquear para caixas fechadas) exigiu percorrer múltiplas estruturas de dados para localizar onde a peça se encontra.
- **Validação de entrada do usuário**: garantir que o programa nunca trave por causa de uma entrada inesperada (como digitar "abc" quando se pede um peso) demandou tratamento cuidadoso em todas as interações com `input()`.
- **Persistência em JSON**: serializar e desserializar o estado completo, incluindo listas aninhadas de dicionários, exigiu atenção para manter a consistência entre o que está em memória e o que está salvo no arquivo.

---

## 4. Reflexão Final - Expansão para Cenário Real

Este protótipo em Python demonstra a lógica central de um sistema de controle de qualidade, mas em um ambiente industrial real ele seria apenas o ponto de partida. Algumas possibilidades de expansão:

### Integração com sensores físicos

Em uma linha de montagem real, os dados de peso, cor e comprimento não seriam digitados manualmente. **Balanças digitais** enviariam o peso via comunicação serial ou rede, **sensores ópticos** (câmeras com visão computacional) identificariam a cor automaticamente, e **sensores a laser** mediriam o comprimento com precisão milimétrica. O Python possui bibliotecas como `pyserial` e `opencv` que permitem essa integração direta.

### Inteligência Artificial

Com o acúmulo de dados históricos de aprovação e reprovação, seria possível treinar modelos de Machine Learning para:

- **Prever falhas** antes que ocorram, identificando tendências de desvio nos parâmetros (ex: peso caindo gradualmente pode indicar desgaste de equipamento).
- **Classificação visual** de defeitos por imagem, usando redes neurais convolucionais para detectar problemas que critérios simples não captam (trincas, manchas, deformações).
- **Otimização de parâmetros** de produção com base nos padrões de reprovação.

### Integração com sistemas industriais

Em escala real, o sistema seria conectado a plataformas como:

- **SCADA/MES** (Manufacturing Execution System) para monitoramento em tempo real da linha.
- **ERP** (SAP, TOTVS) para integração com estoque, compras e financeiro.
- **Dashboards** (Grafana, Power BI) para visualização gráfica dos indicadores de qualidade.
- **Bancos de dados relacionais** (PostgreSQL, MySQL) no lugar do arquivo JSON, garantindo integridade, concorrência e consultas mais complexas.

### Escala e disponibilidade

O sistema passaria de um script local para uma **aplicação web ou API REST** (usando frameworks como Flask ou FastAPI), permitindo acesso simultâneo por múltiplos operadores em diferentes estações da fábrica, com autenticação, controle de permissões e backup automático.

O protótipo desenvolvido neste trabalho valida que a lógica de automação funciona e pode ser implementada com ferramentas acessíveis. A transição para um cenário real é uma questão de escala e integração, mas o raciocínio lógico por trás - validar, classificar, armazenar e reportar - permanece o mesmo.
