"""One Pack, One Seriously Upgraded Bowl — make.fun entry generator.

Writes the exact recipe entry text to <output>/entry.txt.
Python 3.13, stdlib only, no network, fully deterministic.
"""

import os


def broth_boost_sentence():
    return (
        "Upgraded Indomie Goreng: stir 1 tsp chicken stock powder, "
        "1 tsp soy sauce and a pinch of sugar into the seasoning oil."
    )


def cooking_sentence():
    return "Boil the noodles 2 minutes, drain well, toss in the sauce."


def topping_sentence():
    return (
        "Top with a soft egg (6.5 minutes, ice bath, halved), "
        "chicken thigh sliced and seared 3 minutes a side, "
        "spring onion, fried shallots and a squeeze of lime."
    )


def variation_sentences():
    return (
        "Variation 1: swap the chicken for spam, crisped in the same pan. "
        "Variation 2: stir in a spoon of peanut butter and chilli oil "
        "for a creamy-spicy bowl."
    )


def tip_sentence():
    return (
        "Tips: never overcook the noodles; salt the egg water; "
        "serve at once so the noodles stay springy."
    )


def build_entry_text():
    parts = [
        broth_boost_sentence(),
        cooking_sentence(),
        topping_sentence(),
        variation_sentences(),
        tip_sentence(),
    ]
    return " ".join(parts)


def resolve_output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def write_entry(output_dir, text):
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return entry_path


def main():
    text = build_entry_text()
    output_dir = resolve_output_dir()
    write_entry(output_dir, text)


if __name__ == "__main__":
    main()
