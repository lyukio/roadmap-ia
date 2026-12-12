import numpy as np
import voyageai

vo = voyageai.Client()  # lê a chave da variável VOYAGE_API_KEY

frases = [
    "Como encerrar meu plano",
    "Passo a passo para trocar a senha",
    "Horário de atendimento da loja",
    "Erro E-4012 ao emitir a nota",
]
pergunta = "quero cancelar a assinatura"

docs = vo.embed(frases, model="voyage-4-lite", input_type="document").embeddings
q = vo.embed([pergunta], model="voyage-4-lite", input_type="query").embeddings[0]

# Os vetores têm tamanho 1, então o produto escalar já é a similaridade de cosseno.
notas = np.dot(docs, q)
for i in np.argsort(-notas):
    print(f"{notas[i]:.3f}  {frases[i]}")
