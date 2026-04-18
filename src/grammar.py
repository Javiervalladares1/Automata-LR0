from __future__ import annotations

from collections import OrderedDict

from item import EPSILON_SYMBOLS


class Grammar:
    """Guarda las producciones de una gramatica libre de contexto."""

    def __init__(self) -> None:
        self.productions: OrderedDict[str, list[tuple[str, ...]]] = OrderedDict()
        self.start_symbol: str | None = None

    @classmethod
    def from_text(cls, text: str) -> "Grammar":
        grammar = cls()

        for line_number, raw_line in enumerate(text.splitlines(), start=1):
            line = raw_line.strip()
            if not line:
                continue

            if "->" not in line:
                raise ValueError(f"Linea {line_number}: falta '->'.")

            left, right_text = line.split("->", 1)
            left = left.strip()
            if not left:
                raise ValueError(f"Linea {line_number}: lado izquierdo vacio.")

            if grammar.start_symbol is None:
                grammar.start_symbol = left

            for alternative in right_text.split("|"):
                grammar.add_production(left, _parse_right_side(alternative, line_number))

        if not grammar.productions:
            raise ValueError("La gramatica no puede estar vacia.")

        return grammar

    def add_production(self, left: str, right: tuple[str, ...]) -> None:
        if left not in self.productions:
            self.productions[left] = []
        self.productions[left].append(right)

    def is_nonterminal(self, symbol: str) -> bool:
        return symbol in self.productions

    def productions_for(self, nonterminal: str) -> list[tuple[str, ...]]:
        return self.productions.get(nonterminal, [])

    def __str__(self) -> str:
        lines = []
        for left, alternatives in self.productions.items():
            right_sides = []
            for right in alternatives:
                right_sides.append(" ".join(right) if right else "ε")
            lines.append(f"{left} -> {' | '.join(right_sides)}")
        return "\n".join(lines)


def _parse_right_side(text: str, line_number: int) -> tuple[str, ...]:
    text = text.strip()
    if not text:
        return tuple()

    symbols = text.split()
    if any(symbol.lower() in EPSILON_SYMBOLS for symbol in symbols):
        if len(symbols) != 1:
            raise ValueError(f"Linea {line_number}: epsilon no debe mezclarse con otros simbolos.")
        return tuple()

    return tuple(symbols)
