from __future__ import annotations

from dataclasses import dataclass


DOT_SYMBOLS = {"·", "."}
EPSILON_SYMBOLS = {"ε", "epsilon"}


@dataclass(frozen=True)
class LR0Item:
    """Representa un item LR(0): A -> alpha · beta."""

    left: str
    right: tuple[str, ...]
    dot_position: int

    def __post_init__(self) -> None:
        if self.dot_position < 0 or self.dot_position > len(self.right):
            raise ValueError("La posicion del punto no es valida para el item.")

    def symbol_after_dot(self) -> str | None:
        """Devuelve el simbolo justo despues del punto, si existe."""
        if self.dot_position >= len(self.right):
            return None
        return self.right[self.dot_position]

    @classmethod
    def parse(cls, text: str) -> "LR0Item":
        """Crea un item desde texto, por ejemplo: S -> S · S +."""
        if "->" not in text:
            raise ValueError("El item debe tener el formato A -> alpha · beta.")

        left, right_text = text.split("->", 1)
        left = left.strip()
        if not left:
            raise ValueError("El lado izquierdo del item no puede estar vacio.")

        tokens = _tokenize_item_right_side(right_text)
        dot_positions = [index for index, token in enumerate(tokens) if token in DOT_SYMBOLS]

        if len(dot_positions) != 1:
            raise ValueError("El item debe incluir exactamente un punto: ·")

        dot_index = dot_positions[0]
        symbols = [token for token in tokens if token not in DOT_SYMBOLS]

        if any(token.lower() in EPSILON_SYMBOLS for token in symbols):
            if len(symbols) != 1:
                raise ValueError("epsilon no debe mezclarse con otros simbolos.")
            return cls(left, tuple(), 0)

        return cls(left, tuple(symbols), dot_index)

    def __str__(self) -> str:
        if not self.right:
            return f"{self.left} -> ·"

        symbols = list(self.right)
        symbols.insert(self.dot_position, "·")
        return f"{self.left} -> {' '.join(symbols)}"


def _tokenize_item_right_side(text: str) -> list[str]:
    # Se aceptan tanto el punto medio (·) como un punto normal (.).
    normalized = text.replace("·", " · ").replace(".", " . ")
    return normalized.split()
