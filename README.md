<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" alt="Random letters evolve into the name Leonardo Pizzoquero" width="100%">
</picture>

I'm a software engineer in Piracicaba, Brazil, and I put AI into production: agentic RAG chatbots, LLM pipelines, computer vision.

The header is a real run of a [small genetic algorithm](scripts/evolve_name.py). Letters mutate, the best version survives, and my name comes out. I use the same idea on harder problems: AI agents write new versions of an algorithm, a strict evaluator scores them, and the winner still has to pass a test it has never seen.

## Things I've built

| Project | What it does |
|---|---|
| [evolab](https://github.com/LeonardoPizzoquero/evolab) | An arena where AI agents evolve algorithms against strict evaluators |
| [dejalog](https://github.com/LeonardoPizzoquero/dejalog) | Compresses logs and JSON lines several times smaller than xz or zstd, in Rust |
| [e5-small-ptbr-qa](https://huggingface.co/LeonardoP/e5-small-ptbr-qa) | A small embedding model for questions in Brazilian Portuguese |
| [brseek](https://github.com/LeonardoPizzoquero/brseek) | Keyword search made for Brazilian Portuguese |
| [brpii](https://github.com/LeonardoPizzoquero/brpii) | Finds and masks personal data before you share a file or send it to an AI |
| [brmatch](https://github.com/LeonardoPizzoquero/brmatch) | Finds the same person across messy records, and explains why |
| [kerfplan](https://github.com/LeonardoPizzoquero/kerfplan) | Cuts bars and sheets with less waste. [Try it in the browser](https://kerfplan.leonardopizzoquero.dev) |

Most of them also run as MCP servers, so your AI agent can use them.

## Elsewhere

I write about how these projects were built, including what failed, on [my blog](https://www.leonardopizzoquero.dev/en/blog). I also teach [IA para Devs](https://plataformasolution.com.br/cursos/ia-para-devs-domine-a-inteligencia-artificial-aplicada-ao-desenvolvimento-de-software), a course in Portuguese on using AI in real software projects. You can find me on [LinkedIn](https://www.linkedin.com/in/leonardo-pizzoquero/).
