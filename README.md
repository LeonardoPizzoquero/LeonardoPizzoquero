<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" alt="Random letters evolve into the name Leonardo Pizzoquero" width="100%">
</picture>

I'm a software engineer in Piracicaba, Brazil, and I put AI into production: agentic RAG chatbots, LLM pipelines, computer vision.

The header is a real run of a [small genetic algorithm](scripts/evolve_name.py). Letters mutate, the best version survives, and my name comes out. I use the same idea on harder problems: AI agents write new versions of an algorithm, a strict evaluator scores them, and the winner still has to pass a test it has never seen.

## Things I've built

### Play with it in the browser

| Project | What it does |
|---|---|
| [deep-truco](https://github.com/LeonardoPizzoquero/deep-truco) | Near-perfect play for two-player truco, computed for every score. [Play against it](https://deeptruco.leonardopizzoquero.dev) |
| [algorisco](https://github.com/LeonardoPizzoquero/algorisco) | Art made by algorithms: animals that tile the plane, portraits typed with the words of a book. [Try it](https://algorisco.leonardopizzoquero.dev) |
| [brnames](https://github.com/LeonardoPizzoquero/brnames) | How any first name travelled across Brazil, state by state. [Try it](https://brnames.leonardopizzoquero.dev) |
| [riopiracicaba](https://github.com/LeonardoPizzoquero/riopiracicaba) | Forecasts the level of the river in my city, every hour. [See it live](https://riopiracicaba.leonardopizzoquero.dev) |
| [leancell](https://github.com/LeonardoPizzoquero/leancell) | Makes Excel files smaller without changing what is in them. [Try it](https://leancell.leonardopizzoquero.dev) |
| [kerfplan](https://github.com/LeonardoPizzoquero/kerfplan) | Cuts bars and sheets with less waste. [Try it](https://kerfplan.leonardopizzoquero.dev) |

### Make files smaller

| Project | What it does |
|---|---|
| [zugzip](https://github.com/LeonardoPizzoquero/zugzip) | Packs Lichess chess games into about a quarter of the published size |
| [dejalog](https://github.com/LeonardoPizzoquero/dejalog) | Compresses logs and JSON lines several times smaller than xz or zstd |
| [reparquet](https://github.com/LeonardoPizzoquero/reparquet) | Finds the row order that makes a Parquet file smallest, without losing a row |
| [capitu](https://github.com/LeonardoPizzoquero/capitu) | Puts a whole file on a printed page or a screen, and reads it back from a phone photo |

### Search for better answers

| Project | What it does |
|---|---|
| [evolab](https://github.com/LeonardoPizzoquero/evolab) | An arena where AI agents evolve algorithms against strict evaluators |
| [keplaw](https://github.com/LeonardoPizzoquero/keplaw) | Finds the formula behind a table of numbers |
| [bellwise](https://github.com/LeonardoPizzoquero/bellwise) | Makes a school timetable in about a minute. Reads FET files |

### Understand Brazilian Portuguese and Brazilian data

| Project | What it does |
|---|---|
| [brseek](https://github.com/LeonardoPizzoquero/brseek) | Keyword search made for Brazilian Portuguese |
| [e5-small-ptbr-qa](https://huggingface.co/LeonardoP/e5-small-ptbr-qa) | A small embedding model for questions in Brazilian Portuguese |
| [brpii](https://github.com/LeonardoPizzoquero/brpii) | Finds and masks personal data before you share a file or send it to an AI |
| [brmatch](https://github.com/LeonardoPizzoquero/brmatch) | Finds the same person across messy records, and explains why |
| [brwhere](https://github.com/LeonardoPizzoquero/brwhere) | Turns a messy Brazilian address into a real one, with coordinates |

Several of them also run as MCP servers, so your AI agent can use them.

## Elsewhere

I write about how these projects were built, including what failed, on [my blog](https://www.leonardopizzoquero.dev/en/blog). I also teach [IA para Devs](https://plataformasolution.com.br/cursos/ia-para-devs-domine-a-inteligencia-artificial-aplicada-ao-desenvolvimento-de-software), a course in Portuguese on using AI in real software projects. You can find me on [LinkedIn](https://www.linkedin.com/in/leonardo-pizzoquero/).
