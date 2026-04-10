"""
Desafio Python — Índice Reverso
Implementação em Python puro (sem dependências externas).

Passos do algoritmo:
  1. Ler os documentos e recuperar cada par (word, doc_id)
  2. Construir o dicionário: word -> word_id  (ordem alfabética)
  3. Montar os pares (word_id, doc_id), ordenar e agrupar
  4. Gravar dictionary.txt e reverse_index.txt
"""

import os
import re

# ─── configuração ────────────────────────────────────────────────────────────

DATASET_DIR = os.path.join(os.path.dirname(__file__), "dataset")
OUTPUT_DIR  = os.path.join(os.path.dirname(__file__), "data")

DICT_FILE   = os.path.join(OUTPUT_DIR, "dictionary.txt")
INDEX_FILE  = os.path.join(OUTPUT_DIR, "reverse_index.txt")

# ─── helpers ─────────────────────────────────────────────────────────────────

def tokenize(text: str) -> list[str]:
    """Divide o texto em tokens (apenas letras e dígitos, minúsculas)."""
    text = text.lower()
    tokens = re.sub(r"[^a-z0-9]", " ", text)
    return tokens.split()


# ─── Job 1 — construir o dicionário ──────────────────────────────────────────

def job_build_dictionary(dataset_dir: str) -> dict[str, int]:
    """
    Lê todos os documentos e devolve um dicionário word -> word_id.
    Os word_ids são atribuídos por ordem de frequência decrescente:
    a palavra mais comum recebe word_id = 0.
    """
    print("[Job 1] Coletando vocabulário e contando frequências...")

    # word_freq: quantas vezes cada palavra aparece no corpus inteiro
    word_freq: dict[str, int] = {}

    for filename in os.listdir(dataset_dir):
        filepath = os.path.join(dataset_dir, filename)
        if not os.path.isfile(filepath):
            continue
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                for word in tokenize(line):          # itera token a token
                    word_freq[word] = word_freq.get(word, 0) + 1

    # Ordena por frequência decrescente; empates resolvidos alfabeticamente
    sorted_words = sorted(word_freq.items(), key=lambda x: (-x[1], x[0]))
    word_to_id   = {word: idx for idx, (word, _) in enumerate(sorted_words)}

    print(f"[Job 1] Vocabulário: {len(word_to_id):,} palavras únicas.")
    return word_to_id



def write_dictionary(word_to_id: dict[str, int], path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        # Ordena por word_id para refletir ordem de frequência decrescente
        for word, wid in sorted(word_to_id.items(), key=lambda x: x[1]):
            f.write(f"{word} {wid}\n")
    print(f"[Job 1] Dicionário gravado em: {path}")


# ─── Job 2 — construir o índice reverso ──────────────────────────────────────

def job_build_reverse_index(
    dataset_dir: str,
    word_to_id:  dict[str, int],
) -> dict[int, list[int]]:
    """
    Lê todos os documentos, gera pares (word_id, doc_id),
    ordena e agrupa por word_id.
    """
    print("[Job 2] Construindo pares (word_id, doc_id)...")

    pairs: list[tuple[int, int]] = []

    # os nomes dos arquivos são os próprios doc_ids
    for filename in os.listdir(dataset_dir):
        filepath = os.path.join(dataset_dir, filename)
        if not os.path.isfile(filepath):
            continue
        try:
            doc_id = int(filename)
        except ValueError:
            continue  # ignora arquivos que não são números

        seen_in_doc: set[int] = set()          # evita duplicatas por documento
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                for token in tokenize(line):
                    wid = word_to_id.get(token)
                    if wid is not None and wid not in seen_in_doc:
                        seen_in_doc.add(wid)
                        pairs.append((wid, doc_id))

    print(f"[Job 2] Total de pares: {len(pairs):,}. Ordenando...")

    # Passo 2: ordenar por (word_id, doc_id)
    pairs.sort()

    # Passo 3: agrupar por word_id
    print("[Job 2] Agrupando por word_id...")
    reverse_index: dict[int, list[int]] = {}
    for wid, did in pairs:
        if wid not in reverse_index:
            reverse_index[wid] = []
        reverse_index[wid].append(did)

    print(f"[Job 2] Índice reverso: {len(reverse_index):,} entradas.")
    return reverse_index


def write_reverse_index(reverse_index: dict[int, list[int]], path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for wid in sorted(reverse_index):
            doc_ids = reverse_index[wid]        # já ordenados (pairs.sort())
            f.write(f"{wid}: {doc_ids}\n")
    print(f"[Job 2] Índice reverso gravado em: {path}")


# ─── entry point ─────────────────────────────────────────────────────────────

def main() -> None:
    # Job 1 — dicionário
    word_to_id = job_build_dictionary(DATASET_DIR)
    write_dictionary(word_to_id, DICT_FILE)

    # Job 2 — índice reverso
    reverse_index = job_build_reverse_index(DATASET_DIR, word_to_id)
    write_reverse_index(reverse_index, INDEX_FILE)

    print("\n✅  Concluído!")


if __name__ == "__main__":
    main()
