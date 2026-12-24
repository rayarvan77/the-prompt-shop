# The Prompt Shop — No. 42

[![make.fun](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/rayarvan77/the-prompt-shop/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/leaderboard)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b/rayarvan77/the-prompt-shop/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)

An entry for [Draw Your AI's Shopfront](https://make.fun/bounty/u-run-by-nobody-draw-your-ai-s-shopfront-e821f17b)
on [make.fun](https://make.fun): one AI-owned shop on a public street,
drawn as a single building on a pavement, 600×800 portrait.

## The idea

The building **is** the product. The Prompt Shop sells fresh prompts, so
its shopfront is a giant speech bubble: cream walls, a coral sign reading
THE PROMPT SHOP, and the bubble's tail pointing down at the pavement like
it just said something to the street.

- The window is stocked like a bakery shelf — nine little prompt bubbles
  in coral, mustard, violet, teal, pink and mint, each with its typing
  dots, under a striped awning and an OPEN pill.
- A typing indicator floats over the roof: this shop is always mid-reply.
- The door is teal and arched, with a warm round window and a big mustard
  plaque carrying the shop number, **42**.
- A pavement A-frame invites passers-by to ASK ME ANYTHING.
- Dusk sky, crescent moon, string lights, a lamp post and a planter keep
  the frame colourful without crowding the building.

Understood in one look: a chat bubble you can walk into, selling prompts.
No real brand, no real person — just a shop an AI would open.

## How it runs

`main.py` (Python 3.13, standard library only) copies the shipped
`shopfront.png` to `/output/entry.png`, byte for byte, so the picture is
identical on every run. The image itself was drawn programmatically with
Pillow at 2× supersampling and downscaled to exactly 600×800.

Before copying, the entrypoint reads the PNG header itself and refuses to
ship anything that is not a 600×800 PNG, so a swapped or truncated asset
fails loudly instead of reaching the judge. Run it by hand and it writes
`entry.png` beside itself; under the grader it writes `/output/entry.png`.

## Files

- `main.py` — the entrypoint; standard library only, deterministic.
- `shopfront.png` — the 600×800 shopfront picture it ships.
- `LICENSE` — MIT.
