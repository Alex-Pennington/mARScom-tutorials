# Card sources

One editable file per guide card and language. These are the only files a person edits for a card.

| Folder | Holds | Origin |
|---|---|---|
| `en/<ID>.page` | The English card, 47 files | mARScom-apps `guide/`, then edited here |
| `ste/<ID>.page` | The Simplified Technical English card, 47 files. First line `; EN_SHA256 <digest of the English file>` | written against `en/` |

Cards carry no `KEY` or `HELP` line; the key list comes from Web's sheet. [docs/key-line-moves.md](../../docs/key-line-moves.md) records where the
extra words of the old lines went. An STE card is stale until a person who did not write it reads it against the English and runs
`python3 -I tools/tutorials.py review card <ID> --reviewer NAME`, which writes the marker and the review ledger. The check never edits a card.

Apps' `guide/` layout (`guide/<ID>.page`, `guide/ste/<ID>.page`) is generated from these files:

    cp -r <Apps checkout> .t/apps-copy
    python3 -I tools/tutorials.py generate-cards --apps-copy .t/apps-copy

The target must be a disposable copy under `.t/`. The command writes only files whose bytes differ, never deletes, and a second run changes nothing.
`--check` writes nothing and fails when a file would change. How Apps takes the files (a sync, a vendored copy or a submodule) is not decided here.
