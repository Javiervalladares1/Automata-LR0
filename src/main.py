from __future__ import annotations

from closure import closure
from grammar import Grammar
from item import LR0Item


EXAMPLES = {
    "1": {
        "title": "Gramática 1",
        "grammar": """S' -> S
S -> S S + | S S * | a""",
        "items": ["S' -> · S"],
    },
    "2": {
        "title": "Gramática 2",
        "grammar": """S' -> S
S -> ( S ) | ε""",
        "items": ["S' -> · S"],
    },
    "3": {
        "title": "Gramática 3",
        "grammar": """S' -> S
S -> L
L -> a L | a""",
        "items": ["S' -> · S"],
    },
}


def main() -> None:
    print("CERRADURA LR(0)")
    print("================")
    print("1. Ingresar gramática manualmente")
    print("2. Usar ejemplo: Gramática 1")
    print("3. Usar ejemplo: Gramática 2")
    print("4. Usar ejemplo: Gramática 3")

    option = input("\nSeleccione una opción: ").strip()

    try:
        if option == "1":
            grammar_text, item_texts = read_manual_input()
        elif option in {"2", "3", "4"}:
            example = EXAMPLES[str(int(option) - 1)]
            print(f"\n{example['title']}")
            grammar_text = example["grammar"]
            item_texts = example["items"]
        else:
            print("Opción no válida.")
            return

        grammar = Grammar.from_text(grammar_text)
        initial_items = [LR0Item.parse(item_text) for item_text in item_texts]

        print("\nGramática:")
        print(grammar)

        print("\nConjunto de ítems inicial:")
        for item in initial_items:
            print(item)

        print("\nCalculando cerradura...\n")
        added_any = False

        def show_added(item: LR0Item) -> None:
            nonlocal added_any
            if not added_any:
                print("Se agregó:")
                added_any = True
            print(item)

        final_items = closure(initial_items, grammar, on_add=show_added)

        if not added_any:
            print("No se agregaron nuevos ítems.")

        print("\nCerradura final:")
        for item in final_items:
            print(item)

    except ValueError as error:
        print(f"\nError: {error}")


def read_manual_input() -> tuple[str, list[str]]:
    print("\nIngrese la gramática línea por línea.")
    print("Use una línea vacía para terminar.")
    print("Ejemplo: S -> S S + | S S * | a")

    grammar_lines: list[str] = []
    while True:
        line = input("gramatica> ").strip()
        if not line:
            break
        grammar_lines.append(line)

    print("\nIngrese uno o más ítems iniciales.")
    print("Use el punto como · o como .")
    print("Use una línea vacía para terminar.")
    print("Ejemplo: S' -> · S")

    item_lines: list[str] = []
    while True:
        line = input("item> ").strip()
        if not line:
            break
        item_lines.append(line)

    if not item_lines:
        raise ValueError("Debe ingresar al menos un ítem inicial.")

    return "\n".join(grammar_lines), item_lines


if __name__ == "__main__":
    main()
