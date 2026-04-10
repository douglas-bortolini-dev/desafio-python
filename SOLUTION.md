# SOLUTION.md — Desafio Python: Índice Reverso

## Visão Geral

Este projeto implementa um **índice reverso** em Python puro (sem dependências externas) para indexar uma coleção grande de documentos de texto. O índice permite que, dada uma palavra, se recupere rapidamente a lista de documentos em que ela aparece — fundamento de motores de busca modernos.

---

## Estrutura do Projeto

```
desafio-python/
├── main.py           # Script principal com toda a lógica
├── dataset/          # Documentos de entrada (um arquivo por doc, nome = doc_id)
├── data/             # Saída gerada pelo script
│   ├── dictionary.txt
│   └── reverse_index.txt
├── images/           # Imagens do README
├── README.md
├── SOLUTION.md       # Este arquivo
└── .gitignore
```

---

## Como Executar

### Pré-requisitos

- Python 3.10+ (sem bibliotecas externas — Python puro)

### Passos

```bash
# 1. Clone o repositório
git clone https://github.com/douglas-bortolini-dev/desafio-python.git
cd desafio-python

# 2. (Opcional) Crie e ative o ambiente virtual
python3 -m venv .venv
source .venv/bin/activate

# 3. Execute o script
python main.py
```

Os arquivos de saída serão gerados em `../data/` (relativo ao `main.py`):
- `dictionary.txt`
- `reverse_index.txt`

---

## Algoritmo

A solução segue os 4 passos descritos no desafio, porém dividido em 2 Jobs:

### Job 1 — Construir o Dicionário

1. **Leitura do corpus**: percorre todos os arquivos do diretório `dataset/`.
2. **Tokenização**: cada linha é convertida para minúsculas e os tokens são extraídos mantendo apenas letras e dígitos (`[a-z0-9]`).
3. **Contagem de frequência**: acumula quantas vezes cada palavra aparece no corpus inteiro (`word_freq`).
4. **Atribuição de `word_id`**: as palavras são ordenadas por **frequência decrescente** (empates resolvidos alfabeticamente), e o `word_id` é o índice nessa lista ordenada (palavra mais frequente recebe `word_id = 0`).
5. **Saída (`dictionary.txt`)**: cada linha contém `<palavra> <word_id>`, ordenado por `word_id`.

### Job 2 — Construir o Índice Reverso

1. **Geração de pares**: para cada documento, extrai todos os tokens únicos (sem duplicatas por documento) e gera pares `(word_id, doc_id)`.
2. **Ordenação**: os pares são ordenados lexicograficamente por `(word_id, doc_id)`.
3. **Agrupamento**: os pares são agrupados por `word_id`, formando listas de `doc_id`s já em ordem crescente.
4. **Saída (`reverse_index.txt`)**: cada linha contém `<word_id>: [doc_id1, doc_id2, ...]`, ordenado por `word_id`.

---

## Decisões de Implementação

| Decisão | Justificativa |
|---|---|
| **Python puro** | Sem dependências externas, portável e simples de executar |
| **Tokenização com regex** | `re.sub(r"[^a-z0-9]", " ", text)` remove pontuação de forma robusta |
| **`word_id` por frequência decrescente** | Palavras mais comuns têm IDs menores — otimização para compressão e busca |
| **`set` por documento no Job 2** | Garante que cada `(word_id, doc_id)` seja único, evitando duplicatas |
| **Ordenação nativa** | `list.sort()` do Python usa Timsort — estável e eficiente para dados parcialmente ordenados |
| **`os.listdir` + `int(filename)`** | Identifica `doc_id` diretamente pelo nome do arquivo, conforme especificado |

---

## Formato dos Arquivos de Saída

### `dictionary.txt`
```
the 0
of 1
and 2
...
```
> Formato: `<palavra> <word_id>` — uma entrada por linha, ordenado por `word_id` (frequência decrescente).

### `reverse_index.txt`
```
0: [1, 4, 7, 23, ...]
1: [2, 5, 8, ...]
...
```
> Formato: `<word_id>: [doc_id1, doc_id2, ...]` — ordenado por `word_id`; cada lista de `doc_id`s está em ordem crescente.

---

## Complexidade

| Etapa | Tempo | Espaço |
|---|---|---|
| Leitura + tokenização | O(N × L) | O(V) |
| Construção do dicionário | O(V log V) | O(V) |
| Geração de pares | O(N × V_doc) | O(P) |
| Ordenação dos pares | O(P log P) | O(1) extra |
| Agrupamento | O(P) | O(V) |

Onde:
- `N` = número de documentos
- `L` = tamanho médio de um documento (em tokens)
- `V` = tamanho do vocabulário (palavras únicas)
- `P` = total de pares `(word_id, doc_id)` únicos

---

## Autor

Solução desenvolvida por [**Murilo Appugliese**](https://github.com/murilocapp) como resposta ao desafio técnico proposto por [douglas-bortolini-dev](https://github.com/douglas-bortolini-dev).
