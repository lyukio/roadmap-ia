import json
import sys
from pathlib import Path
from typing import Literal
import anthropic
from pydantic import BaseModel
from rag import responder

# Cada caso de golden.json ganha um campo "esperado": o que a resposta precisa dizer.
casos = json.loads((Path(__file__).parent / "golden.json").read_text(encoding="utf-8"))
client = anthropic.Anthropic()


class Nota(BaseModel):
    critica: str  # vem antes: o modelo justifica e só depois decide
    resultado: Literal["passou", "falhou"]


REGRAS = """Você corrige respostas de um sistema de perguntas e respostas.
"passou" só se a resposta contém a informação esperada e não a contradiz.
Estilo e tamanho não importam. Escreva a crítica em uma frase."""


def julgar(caso, resposta):
    r = client.messages.parse(
        model="claude-sonnet-5-5",
        max_tokens=4000,
        system=REGRAS,
        messages=[{"role": "user", "content":
            f"Pergunta: {caso['pergunta']}\nEsperado: {caso['esperado']}\nResposta: {resposta}"}],
        output_format=Nota,
    )
    return r.parsed_output


if __name__ == "__main__":
    ok = 0
    for c in casos:
        texto, _ = responder(c["pergunta"])
        n = julgar(c, texto)
        ok += n.resultado == "passou"
        print(n.resultado, "|", c["pergunta"], "|", n.critica)
    taxa = ok / len(casos)
    print(f"\n{ok}/{len(casos)} = {taxa:.0%}")
    sys.exit(0 if taxa >= 0.8 else 1)  # saída 1 faz o CI falhar
