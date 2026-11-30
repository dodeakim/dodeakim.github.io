# Bar

`https://dodeakim.github.io/bar/` — drinks I can make from my shelf. The page reads three files in this folder:

| file | what it is | when to edit |
|---|---|---|
| `shelf.txt` | my bottles, one per line: `Name | type` | bought or finished a bottle |
| `recipes.json` | `classics` (shown first, in file order) and `shorts` (recipes from the Shorts of 어쿠스틱 드링크) | new recipes |
| `ingredients.json` | ingredient types (`is` = parent type, `buy` = mixer) | a recipe needs a type that is not there yet |

- A recipe is **Ready** when every alcohol in it is on the shelf. Mixers (`"buy": true`) never count as missing.
- A bottle satisfies its own type and every parent: `bourbon` → `american-whiskey` → `whisky`.
- `need` in a recipe can be a list, meaning any of them: `"need": ["dark-rum", "aged-rum"]`.
- A shelf line with a type that is not in `ingredients.json` shows in red on the page.
- `base` (Whisky, Gin, Rum, Tequila, Vodka, Liqueur, Wine, Beer, Soju, Shochu) sets the coloured dot on the card.

New Shorts: `python3 bar/tools/new_shorts.py` prints the Shorts in the channel feed (latest 15) that are not in
`recipes.json` yet, with their description. Add the recipes to `shorts`, and put the ids of Shorts without a recipe
in `checked`.

Preview locally (the page loads files with `fetch`, so it needs a server):
```bash
python3 -m http.server 8000      # in the repo root, then open http://localhost:8000/bar/
```
