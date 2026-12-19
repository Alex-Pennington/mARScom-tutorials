# Card sources

One editable file per guide card and language. These are the only files a person edits for a card.

| Folder | Holds | Origin |
|---|---|---|
| `en/<ID>.page` | The English card, 47 files | mARScom-apps `guide/` at the Apps pin in `tutorial/sources.json`, byte for byte |
| `ste/<ID>.page` | The Simplified Technical English card, 47 files. First line `; EN_SHA256 <digest of the English file>` | phoenix_nest_mars branch `codex/tutorials-core-ste-sync3` at 38081e6, `src/appliance-core/guide/ste/`, byte for byte |

The STE files are not rewritten here. 43 of them were written against English that the Apps pin does not have, so their markers differ from `en/`.
The report lists each one as stale, with the English digest it was written against. Four match the English at the pin and are not yet reviewed.
A stale card is corrected by a person against the English, then `python3 -I tools/tutorials.py review card <ID> --reviewer NAME` writes the marker
and the review ledger. The check never edits a card.

Apps' `guide/` layout (`guide/<ID>.page`, `guide/ste/<ID>.page`) is generated from these files:

    cp -r <Apps checkout> .t/apps-copy
    python3 -I tools/tutorials.py generate-cards --apps-copy .t/apps-copy

The target must be a disposable copy under `.t/`. The command writes only files whose bytes differ, never deletes, and a second run changes nothing.
`--check` writes nothing and fails when a file would change. How Apps takes the files (a sync, a vendored copy or a submodule) is not decided here.
