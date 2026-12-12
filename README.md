# Roadmap de IA aplicada

Trilha de estudos em 13 etapas, de tokens a um assistente com RAG, agentes, testes e segurança. Baseada no [roadmap do Yudi Ganeko](https://ganeko.dev/roadmaps).

## Usar

Abra `index.html` no navegador. Não precisa de login, servidor nem instalação.

O progresso e as anotações ficam no navegador. Para levar a outro aparelho, use "Salvar em arquivo" na página inicial e depois "Carregar arquivo" no outro.

## Pastas

- `index.html`: a página pronta. É gerada, não edite direto.
- `projeto/`: onde você cria os arquivos de cada etapa. Seus textos vão em `projeto/docs`.
- `codigos/`: os códigos de todas as etapas, para consulta.
- `src/`: o conteúdo (`conteudo.js`), o visual (`modelo.html`) e o gerador (`montar.js`).

## Mudar o conteúdo

Edite `src/conteudo.js` ou um arquivo de `codigos/` e rode:

```
node src/montar.js
```

O progresso é guardado pela posição da etapa e do passo. Acrescente passos no fim da etapa para não trocar as marcações já feitas.
