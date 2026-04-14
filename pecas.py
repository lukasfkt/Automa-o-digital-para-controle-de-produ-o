"""
Módulo de cadastro e validação de peças.

Regras de qualidade (enunciado do desafio):
  - Peso entre 95g e 105g (inclusive)
  - Cor azul ou verde
  - Comprimento entre 10cm e 20cm (inclusive)
"""

from caixas import adicionar_a_caixa

# Limites de qualidade - centralizados como constantes para fácil manutenção
PESO_MIN = 95.0
PESO_MAX = 105.0
COMPRIMENTO_MIN = 10.0
COMPRIMENTO_MAX = 20.0
CORES_VALIDAS = ("azul", "verde")


def validar_peca(peso, cor, comprimento):
    """
    Avalia uma peça segundo as regras de qualidade.

    Retorna uma tupla (aprovada, motivos):
      - aprovada: bool indicando se a peça passou em TODOS os critérios.
      - motivos: lista de strings com os motivos de reprovação (vazia se aprovada).
    """
    motivos = []

    if peso < PESO_MIN or peso > PESO_MAX:
        motivos.append(
            f"Peso fora do padrão ({peso}g) - esperado entre {PESO_MIN}g e {PESO_MAX}g"
        )

    if cor.strip().lower() not in CORES_VALIDAS:
        motivos.append(
            f"Cor inválida ('{cor}') - esperado: {' ou '.join(CORES_VALIDAS)}"
        )

    if comprimento < COMPRIMENTO_MIN or comprimento > COMPRIMENTO_MAX:
        motivos.append(
            f"Comprimento fora do padrão ({comprimento}cm) - "
            f"esperado entre {COMPRIMENTO_MIN}cm e {COMPRIMENTO_MAX}cm"
        )

    aprovada = len(motivos) == 0
    return aprovada, motivos


def _ler_float(mensagem):
    """Lê um float do usuário. Retorna None se digitar '0' para cancelar."""
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        if entrada == "0":
            return None
        try:
            return float(entrada)
        except ValueError:
            print("  ! Valor inválido. Digite um número (ex: 100 ou 15.5).")


def _ler_texto(mensagem):
    """Lê um texto não vazio do usuário. Retorna None se digitar '0' para cancelar."""
    while True:
        entrada = input(mensagem).strip()
        if entrada == "0":
            return None
        if not entrada:
            print("  ! Campo obrigatório.")
        elif not entrada.isalpha():
            print("  ! Valor inválido. Digite apenas letras (ex: azul).")
        else:
            return entrada
        print("  ! Campo obrigatório.")


def cadastrar_peca(estado):
    """
    Coleta dados de uma nova peça, valida, registra na lista geral
    e, se aprovada, encaminha para a caixa atual.
    """
    print("\n--- Cadastro de Nova Peça --- (digite 0 para voltar)")
    peso = _ler_float("Peso (g): ")
    if peso is None:
        print("Operação cancelada.")
        return

    cor = _ler_texto("Cor: ")
    if cor is None:
        print("Operação cancelada.")
        return

    comprimento = _ler_float("Comprimento (cm): ")
    if comprimento is None:
        print("Operação cancelada.")
        return

    aprovada, motivos = validar_peca(peso, cor, comprimento)

    peca = {
        "id": estado["proximo_id"],
        "peso": peso,
        "cor": cor.strip().lower(),
        "comprimento": comprimento,
        "status": "aprovada" if aprovada else "reprovada",
        "motivos": motivos,
    }
    estado["proximo_id"] += 1
    estado["pecas"].append(peca)

    if aprovada:
        adicionar_a_caixa(peca, estado)
        print(f"\n[OK] Peça {peca['id']} APROVADA e enviada para a caixa atual.")
    else:
        print(f"\n[X] Peça {peca['id']} REPROVADA. Motivos:")
        for m in motivos:
            print(f"   - {m}")


def listar_pecas(estado):
    """Imprime peças filtradas por status (aprovadas, reprovadas ou todas)."""
    print("\n--- Listar Peças --- (digite 0 para voltar)")
    print("1 - Aprovadas")
    print("2 - Reprovadas")
    print("3 - Todas")
    print("0 - Voltar")
    opcao = input("Escolha: ").strip()

    if opcao == "0":
        return
    elif opcao == "1":
        filtro = [p for p in estado["pecas"] if p["status"] == "aprovada"]
        titulo = "Peças Aprovadas"
    elif opcao == "2":
        filtro = [p for p in estado["pecas"] if p["status"] == "reprovada"]
        titulo = "Peças Reprovadas"
    elif opcao == "3":
        filtro = estado["pecas"]
        titulo = "Todas as Peças"
    else:
        print("  ! Opção inválida.")
        return

    print(f"\n=== {titulo} ({len(filtro)}) ===")
    if not filtro:
        print("(nenhuma peça para exibir)")
        return

    for p in filtro:
        linha = (
            f"ID {p['id']:>3} | peso={p['peso']}g | cor={p['cor']} | "
            f"comprimento={p['comprimento']}cm | {p['status'].upper()}"
        )
        print(linha)
        if p["status"] == "reprovada":
            for m in p["motivos"]:
                print(f"        -> {m}")


def remover_peca(estado):
    """
    Remove uma peça pelo ID.

    Regra de negócio: peças em caixas FECHADAS são imutáveis
    (protege a rastreabilidade do lote já finalizado).
    Permitido remover:
      - Peças reprovadas (não foram encaixotadas).
      - Peças aprovadas que ainda estão na caixa atual (em aberto).
    """
    print("\n--- Remover Peça --- (digite 0 para voltar)")
    entrada = input("ID da peça: ").strip()
    if entrada == "0":
        return
    try:
        id_alvo = int(entrada)
    except ValueError:
        print("  ! ID deve ser um número inteiro.")
        return

    # Procura a peça pelo ID
    peca = next((p for p in estado["pecas"] if p["id"] == id_alvo), None)
    if peca is None:
        print(f"  ! Peça {id_alvo} não encontrada.")
        return

    # Verifica se está em alguma caixa fechada
    for i, caixa in enumerate(estado["caixas_fechadas"], start=1):
        if any(item["id"] == id_alvo for item in caixa):
            print(
                f"  ! Peça {id_alvo} está na caixa fechada #{i} e não pode ser removida."
            )
            print("    (caixas fechadas são imutáveis para manter rastreabilidade)")
            return

    # Remove da lista geral
    estado["pecas"].remove(peca)

    # Remove da caixa atual, se estiver lá
    estado["caixa_atual"] = [
        item for item in estado["caixa_atual"] if item["id"] != id_alvo
    ]

    print(f"[OK] Peça {id_alvo} removida com sucesso.")
