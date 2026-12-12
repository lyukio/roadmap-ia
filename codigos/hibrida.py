import math
import re
from collections import Counter
from busca import buscar as vetorial, trechos, vo


def palavras(t):
    return re.findall(r"[\w-]+", t.lower())


textos = [Counter(palavras(t["texto"])) for t in trechos]
tamanhos = [sum(c.values()) for c in textos]
media = sum(tamanhos) / len(tamanhos)
em_quantos = Counter(p for c in textos for p in c)


def bm25(pergunta, k=20, k1=1.5, b=0.75):
    """Palavra rara vale mais; repetir ajuda cada vez menos; texto longo perde pontos."""
    notas = []
    for c, tam in zip(textos, tamanhos):
        nota = 0
        for p in palavras(pergunta):
            if c[p]:
                raridade = math.log(1 + (len(textos) - em_quantos[p] + 0.5) / (em_quantos[p] + 0.5))
                nota += raridade * c[p] * (k1 + 1) / (c[p] + k1 * (1 - b + b * tam / media))
        notas.append(nota)
    ordem = sorted(range(len(notas)), key=lambda i: -notas[i])
    return [trechos[i] for i in ordem[:k] if notas[i] > 0]


def hibrida(pergunta, k=20):
    """Junta os dois rankings pela posição (RRF), sem comparar notas de escalas diferentes."""
    pontos, por_id = Counter(), {}
    for lista in (vetorial(pergunta, 20), bm25(pergunta, 20)):
        for pos, t in enumerate(lista):
            pontos[t["id"]] += 1 / (60 + pos + 1)
            por_id[t["id"]] = t
    return [por_id[i] for i, _ in pontos.most_common(k)]


def com_rerank(pergunta, k=5):
    candidatos = hibrida(pergunta, 20)
    r = vo.rerank(pergunta, [t["texto"] for t in candidatos], model="rerank-3-lite", top_k=k)
    return [candidatos[x.index] for x in r.results]


if __name__ == "__main__":
    from recall import medir

    for nome, f in [("vetorial", vetorial), ("bm25", bm25), ("híbrida", hibrida), ("híbrida + rerank", com_rerank)]:
        print("\n" + nome)
        medir(f, 5)
