"""
Módulo de armazenamento em caixas.

Cada caixa comporta até CAPACIDADE_CAIXA peças aprovadas. Ao atingir a
capacidade, a caixa é fechada automaticamente e uma nova é iniciada.
"""

CAPACIDADE_CAIXA = 10


def adicionar_a_caixa(peca, estado):
    """
    Adiciona uma peça APROVADA à caixa atual.
    Se a caixa ficar cheia, fecha-a (move para `caixas_fechadas`)
    e inicia uma nova caixa vazia.
    """
    estado["caixa_atual"].append(peca)

    if len(estado["caixa_atual"]) >= CAPACIDADE_CAIXA:
        estado["caixas_fechadas"].append(estado["caixa_atual"])
        numero = len(estado["caixas_fechadas"])
        estado["caixa_atual"] = []
        print(f"\n[CAIXA] Caixa #{numero} atingiu {CAPACIDADE_CAIXA} peças e foi fechada.")


def listar_caixas_fechadas(estado):
    """Imprime o conteúdo de cada caixa já fechada."""
    print("\n--- Caixas Fechadas ---")

    if not estado["caixas_fechadas"]:
        print("(nenhuma caixa fechada até o momento)")
    else:
        for i, caixa in enumerate(estado["caixas_fechadas"], start=1):
            print(f"\nCaixa #{i} ({len(caixa)} peças):")
            for p in caixa:
                print(
                    f"  - ID {p['id']:>3} | peso={p['peso']}g | "
                    f"cor={p['cor']} | comprimento={p['comprimento']}cm"
                )

    # Mostra caixa em aberto como informação auxiliar
    em_aberto = len(estado["caixa_atual"])
    if em_aberto > 0:
        print(
            f"\n(Caixa atual em aberto: {em_aberto}/{CAPACIDADE_CAIXA} peças - ainda não fechada)"
        )
