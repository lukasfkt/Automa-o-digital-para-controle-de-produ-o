"""
Módulo de relatório consolidado.

Gera resumo com:
  - Total de peças aprovadas
  - Total de peças reprovadas e motivos agregados
  - Quantidade de caixas utilizadas (fechadas + em aberto)
"""

from caixas import CAPACIDADE_CAIXA


def gerar_relatorio(estado):
    """Imprime no terminal o relatório final consolidado."""
    pecas = estado["pecas"]
    aprovadas = [p for p in pecas if p["status"] == "aprovada"]
    reprovadas = [p for p in pecas if p["status"] == "reprovada"]

    # Agrupa motivos de reprovação por contagem
    motivos_agg = {}
    for p in reprovadas:
        for m in p["motivos"]:
            # Usa só a parte principal do motivo (antes do parêntese) para agrupar
            chave = m.split(" (")[0].split(" -")[0].strip()
            motivos_agg[chave] = motivos_agg.get(chave, 0) + 1

    caixas_fechadas = len(estado["caixas_fechadas"])
    caixa_aberta = 1 if len(estado["caixa_atual"]) > 0 else 0
    total_caixas = caixas_fechadas + caixa_aberta

    sep = "=" * 50
    print(f"\n{sep}")
    print("       RELATÓRIO FINAL - CONTROLE DE QUALIDADE")
    print(sep)

    print(f"\nTotal de peças processadas : {len(pecas)}")
    print(f"  - Aprovadas              : {len(aprovadas)}")
    print(f"  - Reprovadas             : {len(reprovadas)}")

    if motivos_agg:
        print("\nMotivos de reprovação (agregados):")
        for motivo, qtd in sorted(motivos_agg.items(), key=lambda x: -x[1]):
            print(f"  - {motivo}: {qtd} ocorrência(s)")

    print(f"\nArmazenamento:")
    print(f"  - Caixas fechadas        : {caixas_fechadas}")
    print(f"  - Caixa em aberto        : {len(estado['caixa_atual'])}/{CAPACIDADE_CAIXA} peça(s)")
    print(f"  - Total de caixas usadas : {total_caixas}")

    # Taxa de aprovação (se houver peças)
    if pecas:
        taxa = (len(aprovadas) / len(pecas)) * 100
        print(f"\nTaxa de aprovação        : {taxa:.1f}%")

    print(sep)
