from __future__ import annotations

from collections.abc import Callable, Iterable

from grammar import Grammar
from item import LR0Item


def closure(
    items: Iterable[LR0Item],
    grammar: Grammar,
    on_add: Callable[[LR0Item], None] | None = None,
) -> list[LR0Item]:
    """
    Calcula la CERRADURA LR(0) de un conjunto de items.

    Regla:
    Si existe A -> alpha · B beta y B es no-terminal,
    se agrega B -> · gamma para cada produccion B -> gamma.
    """
    closure_items: list[LR0Item] = []
    seen: set[LR0Item] = set()

    for item in items:
        if item not in seen:
            closure_items.append(item)
            seen.add(item)

    index = 0
    while index < len(closure_items):
        item = closure_items[index]
        index += 1

        symbol = item.symbol_after_dot()
        if symbol is None or not grammar.is_nonterminal(symbol):
            continue

        for production in grammar.productions_for(symbol):
            new_item = LR0Item(symbol, production, 0)
            if new_item in seen:
                continue

            closure_items.append(new_item)
            seen.add(new_item)
            if on_add is not None:
                on_add(new_item)

    return closure_items
