"""Draw the animated header: a small genetic algorithm that finds my name.

Runs a real evolution (random letters, mutation, selection), then replays it as an SVG
that needs no JavaScript, so GitHub can show it.

    python scripts/evolve_name.py
"""

import random
from pathlib import Path

TARGET = "LEONARDO PIZZOQUERO"
LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ "
CHILDREN = 60
MUTATION_RATE = 0.06
SEED = 3
SECONDS = 7.0

WIDTH, HEIGHT = 1000, 150
CELL, LEFT, BASELINE, ROW = 53.7, 17, 62, 80
BAR_Y, NOTE_Y = 88, 130

THEMES = {
    "dark": {"text": "#efe8ff", "miss": "#7d6bb0", "hit": "#ff5fa2", "muted": "#b4a7e0", "track": "#2d2350"},
    "light": {"text": "#21143f", "miss": "#a08fd0", "hit": "#d63384", "muted": "#5d4c8f", "track": "#e4dbfa"},
}


def score(candidate: str) -> int:
    return sum(a == b for a, b in zip(candidate, TARGET, strict=True))


def mutate(parent: str, rng: random.Random) -> str:
    return "".join(rng.choice(LETTERS) if rng.random() < MUTATION_RATE else letter for letter in parent)


def evolve(seed: int) -> list[str]:
    """Best candidate of each generation, from random letters to the target."""
    rng = random.Random(seed)
    best = "".join(rng.choice(LETTERS) for _ in TARGET)
    history = [best]
    while best != TARGET:
        best = max([best, *(mutate(best, rng) for _ in range(CHILDREN))], key=score)
        history.append(best)
    return history


def strip(values: list[str], css_class: str, x: float, y: float, classes: list[str] | None = None) -> str:
    """A column with one row per generation; the animation shows one row at a time."""
    rows = "".join(
        f'<text x="{x}" y="{y + i * ROW}"{f" class={chr(34)}{classes[i]}{chr(34)}" if classes else ""}>{value}</text>'
        for i, value in enumerate(values)
        if value.strip()
    )
    return f'<g class="{css_class}">{rows}</g>'


def draw(history: list[str], theme: dict[str, str]) -> str:
    last = len(history) - 1
    columns = "".join(
        strip(
            [candidate[i] for candidate in history],
            "roll name",
            round(LEFT + i * CELL, 1),
            BASELINE,
            ["hit" if n < last and c[i] == TARGET[i] else "end" if n == last else "miss" for n, c in enumerate(history)],
        )
        for i in range(len(TARGET))
    )
    labels = [f"generation {n}, {score(c)} of {len(TARGET)} letters right" for n, c in enumerate(history)]
    counter = strip(labels, "roll note", 0, NOTE_Y)
    shift = -last * ROW
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="t d">
<title id="t">Leonardo Pizzoquero</title>
<desc id="d">Random letters evolve into the name Leonardo Pizzoquero in {last} generations.</desc>
<style>
.name text {{ font: 700 58px ui-monospace, "Cascadia Mono", Consolas, "DejaVu Sans Mono", monospace; text-anchor: middle; }}
.note text {{ font: 400 23px "Segoe UI", Helvetica, Arial, sans-serif; fill: {theme["muted"]}; }}
.miss {{ fill: {theme["miss"]}; }} .hit {{ fill: {theme["hit"]}; }} .end {{ fill: {theme["text"]}; }}
.roll {{ transform: translateY({shift}px); animation: roll {SECONDS}s steps({last}, end) .6s 1 both; }}
.bar {{ transform-origin: 0 0; animation: grow {SECONDS}s steps({last}, end) .6s 1 both; }}
@keyframes roll {{ from {{ transform: translateY(0); }} to {{ transform: translateY({shift}px); }} }}
@keyframes grow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
@media (prefers-reduced-motion: reduce) {{ .roll, .bar {{ animation: none; }} }}
</style>
<clipPath id="a"><rect x="0" y="{BASELINE - 56}" width="{WIDTH}" height="{ROW}"/></clipPath>
<clipPath id="b"><rect x="0" y="{NOTE_Y - 24}" width="{WIDTH}" height="34"/></clipPath>
<g clip-path="url(#a)">{columns}</g>
<rect x="0" y="{BAR_Y}" width="{WIDTH}" height="6" fill="{theme["track"]}"/>
<rect class="bar" x="0" y="{BAR_Y}" width="{WIDTH}" height="6" fill="{theme["hit"]}"/>
<g clip-path="url(#b)">{counter}</g>
</svg>
"""


def main() -> None:
    history = evolve(SEED)
    assets = Path(__file__).parent.parent / "assets"
    assets.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        (assets / f"header-{name}.svg").write_text(draw(history, theme), encoding="utf-8", newline="\n")
    print(f"{len(history) - 1} generations: {history[0]!r} -> {history[-1]!r}")


if __name__ == "__main__":
    main()
