# One Pack, One Seriously Upgraded Bowl

Entry for the make.fun competition "One Pack, One Seriously Upgraded Bowl"
($2, 1st place only, closes 2 Dec 2026 22:00 WITA).

## What it does

`main.py` (Python 3.13, stdlib only, no network) writes the entry text —
an upgraded Indomie Goreng recipe — to `entry.txt` in the output
directory: `$MAKEFUN_OUTPUT_DIR` when set, else `/output`. The file is
UTF-8, 580 characters, with no trailing newline beyond the text itself.
Two runs from any cwd produce byte-identical output.

## Run

```sh
python3 main.py
```

## Entry text

Upgraded Indomie Goreng: stir 1 tsp chicken stock powder, 1 tsp soy sauce and a pinch of sugar into the seasoning oil. Boil the noodles 2 minutes, drain well, toss in the sauce. Top with a soft egg (6.5 minutes, ice bath, halved), chicken thigh sliced and seared 3 minutes a side, spring onion, fried shallots and a squeeze of lime. Variation 1: swap the chicken for spam, crisped in the same pan. Variation 2: stir in a spoon of peanut butter and chilli oil for a creamy-spicy bowl. Tips: never overcook the noodles; salt the egg water; serve at once so the noodles stay springy.
