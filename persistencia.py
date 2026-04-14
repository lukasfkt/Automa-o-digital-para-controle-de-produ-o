"""
Módulo de persistência do estado do sistema em arquivo JSON.

O estado é carregado na inicialização do programa e salvo após cada
operação que altera dados (cadastro e remoção), garantindo que as
peças cadastradas, caixas fechadas e o contador de IDs sobrevivam
entre execuções.
"""

import json
import os

ARQUIVO = "dados.json"


def _estado_vazio():
    """Retorna a estrutura padrão de um estado recém-criado."""
    return {
        "pecas": [],
        "caixas_fechadas": [],
        "caixa_atual": [],
        "proximo_id": 1,
    }


def carregar():
    """
    Carrega o estado a partir de `dados.json`.
    Se o arquivo não existir ou estiver corrompido, inicia um estado vazio
    sem interromper a execução do programa.
    """
    if not os.path.exists(ARQUIVO):
        return _estado_vazio()

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            dados = json.load(f)
    except (json.JSONDecodeError, OSError) as erro:
        print(f"[AVISO] Não foi possível ler '{ARQUIVO}' ({erro}). Iniciando vazio.")
        return _estado_vazio()

    # Garante que todas as chaves esperadas existam (robustez a arquivos antigos)
    base = _estado_vazio()
    base.update(dados)
    return base


def salvar(estado):
    """Grava o estado atual em `dados.json` (formato legível, com acentos)."""
    try:
        with open(ARQUIVO, "w", encoding="utf-8") as f:
            json.dump(estado, f, indent=2, ensure_ascii=False)
    except OSError as erro:
        print(f"[AVISO] Falha ao salvar '{ARQUIVO}': {erro}")
