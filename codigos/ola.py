import anthropic

client = anthropic.Anthropic()  # lê a chave da variável ANTHROPIC_API_KEY

r = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=2000,
    messages=[{"role": "user", "content": "Explique em uma frase o que é um token."}],
)
for bloco in r.content:
    if bloco.type == "text":
        print(bloco.text)
print(r.usage)
