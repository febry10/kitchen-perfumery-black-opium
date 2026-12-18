[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/febry10/kitchen-perfumery-black-opium/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/febry10/kitchen-perfumery-black-opium/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

# Kitchen Perfumery: An Inspired-By Black Opium Recipe

Entry for the make.fun bounty: https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135

A beginner DIY perfume recipe inspired by the publicly known notes of
Black Opium: black coffee, vanilla, jasmine, orange blossom, pear,
pink pepper, patchouli and cedar.

## What it is

A 30 g small batch — 15 g of fragrance oils plus 15 g of perfumer's
alcohol — with grams per ingredient, simple numbered mixing steps,
2 weeks of maceration plus 1 week of curing, and a patch-test safety
note. Every ingredient is at least 1 g, so each amount can be weighed
on an ordinary kitchen scale.

## How it works

`main.py` builds the recipe text from the ingredient groups
(top / heart / base), asserts the oils total 15 g and the batch totals
30 g, asserts the text is 1–1000 characters, then writes it to
`/output/entry.txt`.

## Run it

```sh
python3 -P -s main.py
```

Then read `/output/entry.txt`.
