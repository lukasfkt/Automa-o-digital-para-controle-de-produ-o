"""
Sistema de Automação Digital - Gestão de Peças, Qualidade e Armazenamento.

Trabalho da disciplina de Algoritmos e Lógica de Programação (UniFECAF).
Execução: python3 main.py
"""

import persistencia
from pecas import cadastrar_peca, listar_pecas, remover_peca
from caixas import listar_caixas_fechadas
from relatorio import gerar_relatorio


def exibir_menu():
    print("\n" + "=" * 50)
    print("  SISTEMA DE CONTROLE DE QUALIDADE - LINHA INDUSTRIAL")
    print("=" * 50)
    print("1 - Cadastrar nova peça")
    print("2 - Listar peças aprovadas/reprovadas")
    print("3 - Remover peça cadastrada")
    print("4 - Listar caixas fechadas")
    print("5 - Gerar relatório final")
    print("0 - Sair")
    print("=" * 50)


def main():
    estado = persistencia.carregar()
    print("Sistema iniciado.")
    if estado["pecas"]:
        print(
            f"Dados anteriores carregados: {len(estado['pecas'])} peça(s), "
            f"{len(estado['caixas_fechadas'])} caixa(s) fechada(s)."
        )

    while True:
        exibir_menu()
        opcao = input("Opção: ").strip()

        if opcao == "1":
            cadastrar_peca(estado)
            persistencia.salvar(estado)
        elif opcao == "2":
            listar_pecas(estado)
        elif opcao == "3":
            remover_peca(estado)
            persistencia.salvar(estado)
        elif opcao == "4":
            listar_caixas_fechadas(estado)
        elif opcao == "5":
            gerar_relatorio(estado)
        elif opcao == "0":
            persistencia.salvar(estado)
            print("\nEncerrando o sistema. Dados salvos. Até logo!")
            break
        else:
            print("  ! Opção inválida. Escolha um número entre 0 e 5.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nEncerramento forçado pelo usuário.")
