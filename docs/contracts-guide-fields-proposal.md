# Proposal for Contracts: language, fallback and stale on the guide reply

For mARScom-contracts, which owns the guide reply schema (`v1/core-api.json`). This is a proposal from Tutorials. Nothing in
Contracts, Apps or Web has been changed. Apps and Web regenerate from Contracts once it accepts a shape.

## What exists today

At the pinned Contracts revision, the guide commands (`guide_get`, `guide_help`, `guide_list`, `guide_page_get`, `guide_page_put`,
`guide_page_reset`, `guide_start`) are listed with a class only. They declare no reply. `v1/guide.sha256` pins the 47 English cards.
The pinned Apps core serves English cards only. The stopped migration branch (core repository, `codex/tutorials-core-ste-sync3`) already
behaves as the proposal describes: it reads `guide/ste/<ID>.page`, checks a first-line marker `; EN_SHA256 <hex>` against the SHA-256 of
the English page file, and answers with `language`, `fallback` and `stale`. This proposal states that behavior as a contract.

## The fields

All three are additive. A client that ignores unknown members keeps working. A client that finds none of them treats the reply as
`language: "en"`, `fallback: false`, `stale: false`.

| Field | Type | Meaning |
|---|---|---|
| `language` | string, `"en"` or `"ste"` | The language of the page text in this reply. It is the language actually served, not the one asked for. |
| `fallback` | bool | `true` when `ste` was asked for and the reply is the English page. `false` otherwise. |
| `stale` | bool | `true` when `ste` was asked for, a STE page exists, and its marker does not equal the digest of the current English page. The reply is then English and `fallback` is `true`. `false` otherwise. |

Request: the commands that return a page accept an optional `language` member (`en` or `ste`; the old `lang` member stays as an alias).
With none, the language is the part after the colon of the `screen-profile` setting (`new:ste` gives `ste`, any other gives `en`).

Where the fields appear: the reply of `guide_get`, `guide_help`, `guide_page_get`, `guide_start` (for its START page), and each entry of
`guide_list.pages[]`. Declare them in `core-api.json` as `optional` members in the `reply.fields` map of those commands, for example:

    "guide_get": {"class": "read", "reply": {"open": true, "fields": {"found": "bool", "page": "object",
      "language": "string", "fallback": "bool", "stale": "bool"}, "optional": ["language", "fallback", "stale"]}}

Contracts decides the exact member layout. Apps and Web keep their generated types in step (`core-api:check`).

What the fields cannot say: whether a person has reviewed the STE card. A matching marker only shows the card was written from the
current English. The review record lives in Tutorials (`tutorial/reviews.json`) and is checked by the local command `verification/verify.sh`, not at runtime. A card that is
unreviewed but whose marker matches is served as STE and reported `stale` by the Tutorials check.

The STE set needs its own digest list beside `v1/guide.sha256`: `v1/guide-ste.sha256`, one line per STE card, produced the same way,
so `check.py` can prove that Apps and Web carry the same STE cards.

## Test vectors

Each vector gives the files at the station, the request and the members that must be in the reply. `E` is the English card text and
`H(E)` its SHA-256. A STE file starts with `; EN_SHA256 <hex>`.

| # | Station files | Request | `language` | `fallback` | `stale` |
|---|---|---|---|---|---|
| 1 | `MAIN.page` | `guide_get {id: MAIN}` with profile `new:en` | `en` | `false` | `false` |
| 2 | `MAIN.page`, `ste/MAIN.page` with marker `H(E)` | `guide_get {id: MAIN, language: ste}` | `ste` | `false` | `false` |
| 3 | `MAIN.page`, no `ste/MAIN.page` | `guide_get {id: MAIN, language: ste}` | `en` | `true` | `false` |
| 4 | `MAIN.page`, `ste/MAIN.page` with marker of an older English | `guide_get {id: MAIN, language: ste}` | `en` | `true` | `true` |
| 5 | `MAIN.page`, `ste/MAIN.page` with no marker line | `guide_get {id: MAIN, language: ste}` | `en` | `true` | `true` |
| 6 | as 2, profile `new:ste`, no request member | `guide_help {screen: MAIN}` | `ste` | `false` | `false` |
| 7 | as 2, request `language: en` | `guide_get {id: MAIN, language: en}` | `en` | `false` | `false` |
| 8 | as 2 and 3 for two cards, profile `new:ste` | `guide_list` | each entry carries its own three members: `MAIN` is `ste`, `false`, `false`; the other is `en`, `true`, `false` |
| 9 | a card edited on the box with `guide_page_put` (English changes, STE file not) | `guide_get {language: ste}` after the put | `en` | `true` | `true` |
| 10 | no `guide/ste/` folder at all | `guide_get {id: MAIN, language: ste}` | `en` | `true` | `false` |
| 11 | an older reply without the three members | any | a client reads `en`, `false`, `false` | | |

Open point for the owners: a generated page (`FORM-` and `TYPE-` cards, drawn from what they explain) has no written text, so the
pinned branch answers `fallback: true` for it under `ste`. The words of such a page come from the form's own language file, so
`fallback: true` is noise there. Contracts and Apps should decide whether a generated page answers `language: ste, fallback: false`.
Vector 12 waits on that: a generated page, `language: ste`.

## Which repository does what

| Repository | Change |
|---|---|
| Contracts | Accept the three members and `language`, add `guide-ste.sha256`, add the vectors above to its scenarios. |
| Apps | Serve them (the core code exists on the migration branch), add `guide/ste/`, and update the mirror digest check. |
| Web | Regenerate its API types, show a notice on a STE request that returned English (`fallback`), and sync the mirror. |
| Tutorials | Check every card and its marker against the English, record reviews, report. Already built. |
