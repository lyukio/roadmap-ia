import re
from pathlib import Path
import anthropic
from busca import buscar

client = anthropic.Anthropic()
NOTAS = Path(__file__).parent / "notas"

TOOLS = [
    {
        "name": "buscar_docs",
        "description": "Busca trechos nos documentos do usuário. Use antes de responder sobre eles.",
        "input_schema": {
            "type": "object",
            "properties": {"pergunta": {"type": "string", "description": "O que procurar"}},
            "required": ["pergunta"],
        },
    },
    {
        "name": "criar_nota",
        "description": "Salva uma nota em arquivo. Use só quando o usuário pedir para salvar.",
        "input_schema": {
            "type": "object",
            "properties": {"titulo": {"type": "string"}, "texto": {"type": "string"}},
            "required": ["titulo", "texto"],
        },
    },
]


def executar(nome, args):
    if nome == "buscar_docs":
        return "\n\n".join(f"[{t['id']}]\n{t['texto']}" for t in buscar(args["pergunta"]))
    if nome == "criar_nota":
        print(f"\nO modelo quer salvar: {args['titulo']}\n{args['texto']}")
        if input("Autoriza? (s/n) ").lower() != "s":
            return "O usuário recusou. Não tente de novo."
        NOTAS.mkdir(exist_ok=True)
        # Só letras, números e hífen: impede gravar fora da pasta com "../"
        arquivo = re.sub(r"[^\w-]+", "-", args["titulo"])[:60] + ".md"
        (NOTAS / arquivo).write_text(args["texto"], encoding="utf-8")
        return f"Nota salva em {arquivo}"
    return "Tool desconhecida"


def agente(pedido, max_passos=8):
    msgs = [{"role": "user", "content": pedido}]
    for _ in range(max_passos):
        r = client.messages.create(
            model="claude-haiku-5-5", max_tokens=4000, tools=TOOLS, messages=msgs
        )
        msgs.append({"role": "assistant", "content": r.content})
        if r.stop_reason != "tool_use":
            return "".join(b.text for b in r.content if b.type == "text")
        resultados = []
        for b in r.content:
            if b.type == "tool_use":
                print(f"-> {b.name}({b.input})")
                resultados.append(
                    {"type": "tool_result", "tool_use_id": b.id, "content": executar(b.name, b.input)}
                )
        msgs.append({"role": "user", "content": resultados})
    return "Parei: limite de passos atingido."


if __name__ == "__main__":
    print(agente(input("pedido: ")))
