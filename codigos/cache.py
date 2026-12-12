import time
import anthropic
from busca import trechos

client = anthropic.Anthropic()

# Parte fixa primeiro, igual byte a byte em toda chamada. A pergunta vem depois.
FIXO = "Responda com base nestes documentos:\n\n" + "\n\n".join(t["texto"] for t in trechos[:40])

for pergunta in ["Qual é o assunto principal?", "Liste 3 termos técnicos citados."]:
    inicio, primeiro = time.time(), None
    with client.messages.stream(
        model="claude-haiku-5-5",
        max_tokens=2000,
        system=[{"type": "text", "text": FIXO, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": pergunta}],
    ) as s:
        for pedaco in s.text_stream:
            primeiro = primeiro or time.time() - inicio
            print(pedaco, end="", flush=True)
        u = s.get_final_message().usage
    print(f"\n[1º texto em {primeiro or 0:.1f}s | gravou no cache: {u.cache_creation_input_tokens}"
          f" | leu do cache: {u.cache_read_input_tokens} | sem cache: {u.input_tokens}]\n")
