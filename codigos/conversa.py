import anthropic

client = anthropic.Anthropic()
historico = []

while True:
    pergunta = input("\nvocê: ").strip()
    if not pergunta:
        break
    historico.append({"role": "user", "content": pergunta})
    # A API não guarda nada: a conversa inteira vai de novo em toda chamada.
    r = client.messages.create(
        model="claude-haiku-5-5", max_tokens=2000, messages=historico
    )
    historico.append({"role": "assistant", "content": r.content})
    print("modelo:", "".join(b.text for b in r.content if b.type == "text"))
    print(f"[entrada: {r.usage.input_tokens} tokens, saída: {r.usage.output_tokens}]")
