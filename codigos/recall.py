import json
from pathlib import Path

# golden.json: [{"pergunta": "...", "arquivo": "nome-do-arquivo.md"}, ...]
casos = json.loads((Path(__file__).parent / "golden.json").read_text(encoding="utf-8"))


def medir(buscar, k=5):
    acertos = 0
    for c in casos:
        achou = c["arquivo"] in {t["arquivo"] for t in buscar(c["pergunta"], k)}
        acertos += achou
        if not achou:
            print("  errou:", c["pergunta"])
    print(f"k={k}: {acertos}/{len(casos)} = {acertos / len(casos):.0%}")
    return acertos / len(casos)


if __name__ == "__main__":
    from busca import buscar

    for k in (1, 3, 5):
        medir(buscar, k)
