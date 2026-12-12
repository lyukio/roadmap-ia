from mcp.server import MCPServer
from busca import buscar

mcp = MCPServer("meus-docs")


@mcp.tool()
def buscar_docs(pergunta: str) -> str:
    """Busca trechos nos documentos pessoais do usuário.

    Args:
        pergunta: O que procurar, em linguagem natural
    """
    return "\n\n".join(f"[{t['id']}]\n{t['texto']}" for t in buscar(pergunta))


if __name__ == "__main__":
    # Não use print() aqui: no modo stdio a saída padrão é o canal do protocolo.
    mcp.run(transport="stdio")
