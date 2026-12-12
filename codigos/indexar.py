import json
from pathlib import Path
import voyageai

PASTA = Path(__file__).parent


def cortar(texto, tamanho=1200, sobra=200):
    """Corta em pedaços de ~1200 caracteres; cada um repete o fim do anterior."""
    passo = tamanho - sobra
    return [texto[i : i + tamanho] for i in range(0, max(len(texto) - sobra, 1), passo)]


if __name__ == "__main__":
    vo = voyageai.Client()
    trechos = []
    for arq in sorted((PASTA / "docs").glob("**/*")):
        if arq.suffix in {".md", ".txt"}:
            for n, t in enumerate(cortar(arq.read_text(encoding="utf-8"))):
                if t.strip():
                    trechos.append({"id": f"{arq.name}#{n}", "arquivo": arq.name, "texto": t})

    for i in range(0, len(trechos), 100):
        lote = trechos[i : i + 100]
        r = vo.embed([t["texto"] for t in lote], model="voyage-4-lite", input_type="document")
        for t, v in zip(lote, r.embeddings):
            t["vetor"] = v

    (PASTA / "indice.json").write_text(json.dumps(trechos, ensure_ascii=False), encoding="utf-8")
    print(len(trechos), "trechos indexados")
