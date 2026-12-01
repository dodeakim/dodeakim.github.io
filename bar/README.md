# Bar

`https://dodeakim.github.io/bar/` — drinks I can make from my shelf. The page reads three files in this folder:

| file | what it is | when to edit |
|---|---|---|
| `shelf.txt` | my bottles, one per line: `Name | type` | bought or finished a bottle |
| `recipes.json` | recipes from the Shorts of 어쿠스틱 드링크: `classics` (the channel's versions of classic cocktails, shown first) and `shorts` | new recipes |
| `ingredients.json` | ingredient types (`is` = parent type, `buy` = mixer) | a recipe needs a type that is not there yet |

- The page shows only drinks whose every alcohol is on the shelf; mixers (`"buy": true`) are assumed bought.
  Recipes that need a missing bottle stay in `recipes.json` and appear once that bottle is added to `shelf.txt`.
- A bottle satisfies its own type and every parent: `bourbon` → `american-whiskey` → `whisky`.
- `need` in a recipe can be a list, meaning any of them: `"need": ["dark-rum", "aged-rum"]`.
- A shelf line with a type that is not in `ingredients.json` shows in red on the page.
- A classic with a Short on the channel uses the channel's version and carries its `video` link.
- `base` (Whisky, Gin, Rum, Tequila, Vodka, Brandy, Liqueur, Wine, Beer, Soju, Shochu, Makgeolli, Sake) is the category the
  drink is listed under and the colour of its dot. Within a category, classics come first, then Shorts; both by `views`.
- Hard drinks are hidden too: a recipe with `"hard": true` (technique: flaming, minutes of shaking) or one that needs
  any `"special": true` ingredient (hard to get in Korea and not quick to make at home: orgeat, falernum, Peychaud's...).
- A label naming a style or a product the generic type does not guarantee gets its own sub-type
  (`tequila-blanco`, `jamaican-rum`, `havana-club-3`, `midori`, `hwayo-41`, ...), so a different bottle never
  stands in. Products on the shelf keep the generic type (`Peachtree` -> `peach-liqueur`).
  Bought a bottle a recipe names? Give its shelf line that sub-type: `Midori | midori`.
- `views` is the Short's view count on the channel; the top 8 makeable drinks by views form the Popular row.
- Left out on purpose: names with profanity, and recipes that need a specific product not on the shelf
  (no stand-ins). A label that only gives an example (`Whisky (e.g. Kakubin)`) or a choice (`Vodka or gin`) stays generic.

New Shorts: `python3 bar/tools/new_shorts.py` prints the Shorts in the channel feed (latest 15) that are not in
`recipes.json` yet, with their description. Add the recipes to `shorts`, and put the ids of Shorts without a recipe
in `checked`.

Preview locally (the page loads files with `fetch`, so it needs a server):
```bash
python3 -m http.server 8000      # in the repo root, then open http://localhost:8000/bar/
```
