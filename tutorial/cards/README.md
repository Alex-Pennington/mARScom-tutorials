# Card sources

One editable file per guide card and language. These are the only files a person edits for a card.

| Folder | Holds | Origin |
|---|---|---|
| `en/<ID>.page` | The English card, 47 files | The finished set of greybeard-ale-public branch `saga/codex/tutorials-port`, `apps/gale-web/src/core/core-guide/`, then corrected against the code |
| `ste/<ID>.page` | The Simplified Technical English card, 47 files. First line `; EN_SHA256 <digest of the English file>` | The same branch, `core-guide/ste/`, then corrected with the English |

The corrections and the code that each one follows are in [docs/card-corrections.md](../../docs/card-corrections.md).
Every STE mark matches its English card, and `tutorial/reviews.json` records a review of each STE card by an agent that did not write it.
A later edit of either card makes the pair stale until it is reviewed again.
A reviewer reads the STE card against the English, then `python3 -I tools/tutorials.py review card <ID> --reviewer NAME` writes the marker
and the review ledger. The check never edits a card.

Apps' `guide/` layout (`guide/<ID>.page`, `guide/ste/<ID>.page`) is generated from these files:

    cp -r <Apps checkout> .t/apps-copy
    python3 -I tools/tutorials.py generate-cards --apps-copy .t/apps-copy

The target must be a disposable copy under `.t/`. The command writes only files whose bytes differ, never deletes, and a second run changes nothing.
`--check` writes nothing and fails when a file would change. How Apps takes the files (a sync, a vendored copy or a submodule) is not decided here.
