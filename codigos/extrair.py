from typing import Literal, Optional
import anthropic
from pydantic import BaseModel


class Chamado(BaseModel):
    categoria: Literal["bug", "duvida", "cobranca", "outro"]
    urgente: bool
    resumo: str
    numero_pedido: Optional[str]  # None quando o texto não informa


SISTEMA = """Você classifica mensagens de clientes de uma loja online.
Use "cobranca" só quando o assunto for pagamento ou reembolso.
Marque urgente apenas se o cliente estiver impedido de usar o produto.
Se o número do pedido não aparecer no texto, deixe nulo. Nunca invente."""

client = anthropic.Anthropic()


def extrair(texto):
    r = client.messages.parse(
        model="claude-haiku-5-5",
        max_tokens=2000,
        system=SISTEMA,
        messages=[{"role": "user", "content": texto}],
        output_format=Chamado,
    )
    return r.parsed_output


if __name__ == "__main__":
    for t in [
        "Fui cobrado duas vezes no pedido 8841, quero meu dinheiro de volta",
        "o app fecha sozinho quando abro, não consigo trabalhar!!",
        "vocês entregam em Manaus?",
    ]:
        print(extrair(t))
