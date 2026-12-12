import json
from pathlib import Path
import numpy as np
import voyageai

vo = voyageai.Client()
trechos = json.loads((Path(__file__).parent / "indice.json").read_text(encoding="utf-8"))
vetores = np.array([t["vetor"] for t in trechos])


def buscar(pergunta, k=5):
    q = vo.embed([pergunta], model="voyage-4-lite", input_type="query").embeddings[0]
    notas = vetores @ np.array(q)
    return [trechos[i] for i in np.argsort(-notas)[:k]]


if __name__ == "__main__":
    for t in buscar(input("pergunta: ")):
        print("\n---", t["id"], "\n", t["texto"][:200])
