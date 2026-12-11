import hashlib
import json
import os
import sys

ARQUIVO_BASELINE = "baseline_hashes.json"


def calcular_sha256(caminho_arquivo):
    """Lê o arquivo em blocos binários (64 KB) e retorna seu hash SHA-256."""
    sha256 = hashlib.sha256()
    with open(caminho_arquivo, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            sha256.update(bloco)
    return sha256.hexdigest()


def mapear_pasta(pasta_alvo):
    """Percorre a pasta alvo e devolve um dicionário {caminho_relativo: hash}."""
    mapa = {}
    for raiz, _, arquivos in os.walk(pasta_alvo):
        for nome in sorted(arquivos):
            caminho = os.path.join(raiz, nome)
            relativo = os.path.relpath(caminho, pasta_alvo)
            mapa[relativo] = calcular_sha256(caminho)
    return mapa


def criar_baseline(pasta_alvo):
    mapa = mapear_pasta(pasta_alvo)
    with open(ARQUIVO_BASELINE, "w", encoding="utf-8") as f:
        json.dump(mapa, f, indent=2, ensure_ascii=False)
    print(f"[OK] Baseline criado com {len(mapa)} arquivo(s) em {ARQUIVO_BASELINE}")


def verificar_integridade(pasta_alvo):
    with open(ARQUIVO_BASELINE, "r", encoding="utf-8") as f:
        baseline = json.load(f)
    atual = mapear_pasta(pasta_alvo)

    alterados = [a for a in baseline if a in atual and baseline[a] != atual[a]]
    removidos = [a for a in baseline if a not in atual]
    novos = [a for a in atual if a not in baseline]

    print(f"Alterados: {len(alterados)} | Removidos: {len(removidos)} | Novos: {len(novos)}")
    for a in alterados:
        print(f"  [ALERTA - ALTERADO] {a}")
    for a in removidos:
        print(f"  [ALERTA - REMOVIDO] {a}")
    for a in novos:
        print(f"  [AVISO  - NOVO]     {a}")
    if not (alterados or removidos or novos):
        print("[INTEGRO] Todos os arquivos estao 100% identicos ao baseline!")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("baseline", "checar"):
        print("Uso: python scripts/verificar_integridade.py <baseline|checar> <pasta>")
        sys.exit(1)
    acao, pasta = sys.argv[1], sys.argv[2]
    criar_baseline(pasta) if acao == "baseline" else verificar_integridade(pasta)