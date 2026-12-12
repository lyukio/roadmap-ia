import sys
import anthropic

# Preço do Haiku 5.5 em dólares por 1 milhão de tokens (prompts de até 100 mil tokens)
ENTRADA, SAIDA = 0.10, 0.50
MODELO = "claude-haiku-5-5"

client = anthropic.Anthropic()
texto = open(sys.argv[1], encoding="utf-8").read()
mensagens = [{"role": "user", "content": "Resuma em 3 linhas:\n\n" + texto}]

previsto = client.messages.count_tokens(model=MODELO, messages=mensagens).input_tokens
print(f"previsto: {previsto} tokens de entrada, US$ {previsto * ENTRADA / 1e6:.6f}")

r = client.messages.create(model=MODELO, max_tokens=2000, messages=mensagens)
u = r.usage
custo = (u.input_tokens * ENTRADA + u.output_tokens * SAIDA) / 1e6
print(f"real: {u.input_tokens} de entrada + {u.output_tokens} de saída, US$ {custo:.6f}")
