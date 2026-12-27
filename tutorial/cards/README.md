# Card sources

One editable file per guide card and language. These are the only files a person edits for a card.

| Folder | Holds | Origin |
|---|---|---|
| `en/<ID>.page` | The English card, 47 files | The finished set of greybeard-ale-public branch `saga/codex/tutorials-port`, `apps/gale-web/src/core/core-guide/`, then corrected against the code |
| `ste/<ID>.page` | The Simplified Technical English card, 47 files. First line `; EN_SHA256 <digest of the English file>` | The same branch, `core-guide/ste/`, then corrected with the English |

The corrections and the code that each one follows are in [docs/card-corrections.md](../../docs/card-corrections.md).
A card writes `{key:table.action}` for a key and never types one; see [README](../../README.md#guide-cards).
`tutorial/reviews.json` records who reviewed the rendered text of each STE card. A later change of either text, or of a key it names,
makes the pair stale until it is reviewed again. A reviewer reads the rendered STE card against the English, then
`python3 -I tools/tutorials.py review card <ID> --reviewer NAME` writes the marker and the ledger. The check never edits a card.

Apps' `guide/` and Web's mirror are generated from these files:

    python3 -I tools/tutorials.py generate-cards --apps <Apps worktree> --web <Web worktree>
