import anthropic
from busca import buscar

client = anthropic.Anthropic()

SISTEMA = """Responda só com base nos documentos enviados.
Se a resposta não estiver neles, diga: "Não encontrei isso nos documentos"."""


def responder(pergunta, buscar=buscar):
    achados = buscar(pergunta)
    docs = [
        {
            "type": "document",
            "source": {"type": "text", "media_type": "text/plain", "data": t["texto"]},
            "title": t["id"],
            "citations": {"enabled": True},
        }
        for t in achados
    ]
    r = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2000,
        system=SISTEMA,
        messages=[{"role": "user", "content": docs + [{"type": "text", "text": pergunta}]}],
    )
    texto, fontes = "", set()
    for b in r.content:
        if b.type == "text":
            texto += b.text
            fontes |= {c.document_title for c in b.citations or []}
    return texto, sorted(fontes)


if __name__ == "__main__":
    texto, fontes = responder(input("pergunta: "))
    print("\n" + texto)
    print("\nfontes:", fontes or "nenhuma")
