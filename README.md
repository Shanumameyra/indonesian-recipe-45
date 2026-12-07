# Ayam Betutu Bali — One Perfect Dish

[![make.fun](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![rank](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/Shanumameyra/indonesian-recipe-45/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![reward](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/Shanumameyra/indonesian-recipe-45/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

Entry for the [One Perfect Dish: The Indonesian Recipe Bounty](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3) on make.fun ($2, winner takes all).

## What it does

`main.py` (stdlib only, deterministic, no network) writes one concrete
Indonesian recipe — **Ayam Betutu Bali**, slow-roasted free-range chicken
in banana leaf — to `/output/entry.txt`: the dish, its ingredients with
amounts, and clear steps a home cook can follow, in 959 characters.

Why Ayam Betutu and not rendang or nasi goreng: a Balinese slow-roast
wrapped in banana leaf, with a full spice paste (shallots, garlic, red
chilli, turmeric, ginger, galangal, coriander), bruised lemongrass and
kaffir lime leaves in the cavity, 90 minutes at 180 °C until the leaf
chars and the thigh meat pulls apart. Specific aromatics, a specific
technique, and doneness cues a first-time cook can follow — plus a line
of aroma and taste so the reader wants to cook it this week.

## Run

```sh
python3 main.py
# writes /output/entry.txt (959 chars, UTF-8, within the 1-1000 gate)
```

## Files

- `main.py` — the entrypoint
- `LICENSE` — MIT
