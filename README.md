# MushroomBoom API

A reference for the World of Warcraft addon API across game versions, built so that other Claude sessions
(and people) writing addons can look things up quickly. Most of it is generated from Blizzard's own API
documentation export plus dumps of what each client really contains.

## Versions covered

**WoW Forever is the primary target.** Every table lists it first.

| Code | Flavor | Client build | Source branch |
|---|---|---|---|
| F | **WoW Forever** (modern Mainline client with Classic-level content) | 1.60.1 (71619), interface 16001 | `forever` |
| R | Retail | 12.1.7 (71586), interface 120107 | `live` |
| E | Classic Era (Vanilla 1.15, incl. Hardcore/SoD realms) | 1.15.9 (71313) | `classic_era` |
| T | Anniversary realms (TBC Classic client) | 2.5.6 (71321) | `classic_anniversary` |
| M | Progression Classic (MoP Classic) | 5.5.4 (71317) | `classic` |

Availability is shown everywhere as five columns (Forever, Retail, Era, TBC, MoP) or a five-letter code such as
`[F-ETM]`:
a letter means the item is in that client, `-` means it is not, and a lowercase letter means Blizzard's export
lists it for that flavor but the client's function dump does not contain it (treat it as unavailable). For
example, `C_AuctionHouse` is in the Era export but not in the Era client, which still uses `QueryAuctionItems`.

Forever behaves like Retail for addon code (modern `C_AuctionHouse`, no `C_CombatLog.GetCurrentEventInfo`,
"secret value" flags), not like Classic Era. The [cookbook](docs/guides/addon-cookbook.md) starts with what
that means in practice.

## Layout

| Path | What it holds |
|---|---|
| [docs/api/INDEX.md](docs/api/INDEX.md) | One file per Blizzard API system (`C_Container.md`, `C_AuctionHouse.md`, `Unit.md` ...): functions with signatures, argument/return types, flags, events with payloads, enums, structures, constants. 659 files. |
| [docs/globals/INDEX.md](docs/globals/INDEX.md) | Every global C function in each client (A–Z pages), with a signature from Blizzard's docs, the wiki, or a real call from Blizzard's UI code when undocumented. Also the Lua standard library list. |
| [docs/globals/deprecated-aliases.md](docs/globals/deprecated-aliases.md) | Old names Blizzard keeps alive in Lua, such as `CombatLogGetCurrentEventInfo` and `GetItemInfo` in Classic. |
| [docs/events/INDEX.md](docs/events/INDEX.md) | All events A–Z, with payloads and availability. |
| [docs/widgets/INDEX.md](docs/widgets/INDEX.md) | Widget API: methods per frame/texture/font string/animation type. |
| [docs/framexml/INDEX.md](docs/framexml/INDEX.md) | Functions defined in Lua by Blizzard's UI (`SetCVar`, utilities), with the source file and line. |
| [docs/wowpedia/INDEX.md](docs/wowpedia/INDEX.md) | Wowpedia notes (signature, arguments, returns, details, patch history) for 1,155 functions Blizzard doesn't document, such as the Classic auction and crafting functions. From a Wowpedia dump, CC BY-SA 3.0. |
| [docs/battlenet/README.md](docs/battlenet/README.md) | Battle.net Game Data and Profile **web** APIs (HTTP, not in-game), Retail and Classic, converted from Blizzard's developer portal pages. |
| [docs/guides/addon-cookbook.md](docs/guides/addon-cookbook.md) | Hand-written notes, Forever first: auction scanning, combat log/healing meters, disenchant/loot/bags, mail, sounds. |
| [docs/guides/whats-new.md](docs/guides/whats-new.md) | Hand-written: what changed recently, what is coming in the test builds, and what addon code has to do about it. |
| [docs/changes/](docs/changes/) | Generated build-to-build lists: Retail 12.1.5 to 12.1.7, and the test builds Forever 1.60.2 and Retail 12.2.0. |
| [docs/guides/forever-client-check.md](docs/guides/forever-client-check.md) | What a real WoW Forever client confirms or corrects in these docs, including an in-game test of what addons may call. |
| [data/lookup.tsv](data/lookup.tsv) | One line per item: `kind  name  versions  file`. The fastest way to find anything. |
| [data/blizzard-api.json](data/blizzard-api.json) | The full merged Blizzard export as JSON, per flavor, for scripts. |
| [data/wowpedia-api.json](data/wowpedia-api.json) | The API pages of the Wowpedia dump, converted to Markdown fields (input to the generator). |
| [data/client-probe.json](data/client-probe.json) | Results of the in-game addon test on Forever: refused functions and events, secret values (input to the generator). |
| [data/client-usage.json](data/client-usage.json) | Usage lines read from a Forever client for functions Blizzard does not document (input to the generator). |
| [data/update-baseline.json](data/update-baseline.json) | The exact upstream builds these docs were made from (input to the update checker). |
| [tools/update_checker/](tools/update_checker/) | A Windows tool you can double-click to see whether any version has a newer build or API than these docs. |
| [tools/](tools/) | The generator. |

## For Claude sessions using this repo

1. Find the item: `grep -P "\tGetAuctionItemInfo\t" data/lookup.tsv` (or grep the name without anchors).
   The third column tells you which flavors have it; the fourth is the file and anchor to open.
2. Open that file and read the entry. Signatures in `docs/api` are Blizzard's. A *Forever client* line in
   `docs/globals` is also from Blizzard and beats the wiki signature beside it. Signatures marked *wiki* or
   *inferred from Blizzard UI* in `docs/globals` are secondary; check the linked wiki page when the details matter.
3. Anything marked **unverified** is a guess. Test in game or check the wiki before relying on it.
4. For a Forever addon, check the F letter (the first one). For a Classic addon, check E/T/M. Don't assume
   that something in Classic Era also exists in Forever.

## Regenerating

```sh
tools/fetch_sources.sh /tmp/wow-sources        # ~200 MB of git clones
python3 -I tools/generate.py /tmp/wow-sources .
```

To list what changed between two builds (test builds included):

```sh
tools/fetch_sources.sh /tmp/wow-ptr forever_ptr ptr2
python3 -I tools/compare_builds.py /tmp/wow-sources forever /tmp/wow-ptr forever_ptr "Title" docs/changes/out.md
```

Then record what the docs now cover, so the [update checker](tools/update_checker/README.md) stops reporting it. Name
every folder of sources you used:

```sh
python3 -I tools/record_baseline.py . /tmp/wow-sources /tmp/wow-ptr
```

The client dumps can lag the API export by a few builds; each file in `docs/changes` names both.

`data/wowpedia-api.json` is committed, so the dump isn't needed to regenerate. To refresh it from a new
Wowpedia XML dump: `python3 -I tools/wowpedia_extract.py wowpedia_pages_current.xml data/wowpedia-api.json`.
To refresh the client usage lines, see [forever-client-check.md](docs/guides/forever-client-check.md).
To refresh a Battle.net page from a saved copy of the portal: `python3 -I tools/bnet_from_html.py page.htm`.

Sources: [Gethe/wow-ui-source](https://github.com/Gethe/wow-ui-source) (Blizzard's UI code and API export, per
flavor branch), [Ketho/BlizzardInterfaceResources](https://github.com/Ketho/BlizzardInterfaceResources) (dumps
of each client's globals, events and widget methods),
[Ketho/vscode-wow-api](https://github.com/Ketho/vscode-wow-api) (wiki-derived signatures, MIT), and
saved copies of Blizzard's developer portal (Battle.net web APIs), and a Wowpedia XML dump (May 2026). The wiki is
[warcraft.wiki.gg](https://warcraft.wiki.gg/wiki/World_of_Warcraft_API), the successor of Wowpedia.
