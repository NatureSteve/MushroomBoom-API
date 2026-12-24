# Battle.net web APIs for World of Warcraft

These are **HTTP web APIs**, not in-game Lua. Use them from a website, bot or script, never from an addon
(addons cannot make HTTP requests). For addon work they matter mainly for building data outside the game, for
example price history from the auction endpoints.

The endpoint pages are converted from saved copies of Blizzard's developer portal
(<https://community.developer.battle.net/documentation/world-of-warcraft/game-data-apis> and its siblings), so
paths, parameters and example namespaces are Blizzard's own. Regenerate a page with
`python3 -I tools/bnet_from_html.py <saved page.htm>`.

| Page | Endpoints |
|---|---|
| [game-data-apis.md](game-data-apis.md): Retail game data (items, spells, realms, auctions, commodities, leaderboards...) | 162 |
| [classic-game-data-apis.md](classic-game-data-apis.md): Classic game data (auctions, realms, items, classes, races...) | 44 |
| [profile-apis.md](profile-apis.md): Retail character and account profiles | 44 |
| [classic-profile-apis.md](classic-profile-apis.md): Classic character and account profiles | 18 |

## How a request is formed

From the portal pages:

- **Host:** `https://{region}.api.blizzard.com`, where region is `us`, `eu`, `kr` or `tw`. China uses
  `https://gateway.battlenet.com.cn`.
- **Namespace:** required on every request, as a `Battlenet-Namespace: {namespace}` header or a
  `?namespace={namespace}` query parameter. The portal's examples use `static-us` / `dynamic-us` / `profile-us`
  for Retail and `static-classic-us` / `dynamic-classic-us` / `profile-classic-us` for Classic. `static` is patch
  data (items, spells), `dynamic` is live data (realms, auctions), `profile` is character data.
- **Locale:** optional `locale` parameter such as `en_US`. Without it, string fields come back in every locale
  (this part is from general knowledge).
- **Account profile:** `/profile/user/wow` needs a user access token with the `wow.profile` scope from the
  Authorization Code Flow. Other endpoints work with an app token.
- **Classic auctions:** `/data/wow/connected-realm/{connectedRealmId}/auctions/index` lists the auction houses
  on a connected realm, then `/auctions/{auctionHouseId}` returns one house. Data refreshes on a set interval,
  initially one hour, and a response can exceed 10 MB.
- **Retail auctions:** per connected realm, plus region-wide `/data/wow/auctions/commodities`.

## Classic namespaces

From Blizzard's "World of Warcraft Classic Namespaces" page. Replace `{region}` with `us`, `eu`, `kr`, `tw` or
`cn`, for example `static-classic1x-us`.

| Game version | Static | Dynamic | Profile |
|---|---|---|---|
| Retail | `static-{region}` | `dynamic-{region}` | `profile-{region}` |
| Classic Era | `static-classic1x-{region}` | `dynamic-classic1x-{region}` | `profile-classic1x-{region}` |
| Mists of Pandaria Classic (progression) | `static-classic-{region}` | `dynamic-classic-{region}` | `profile-classic-{region}` |
| Burning Crusade Classic (Anniversary) | `static-classicann-{region}` | `dynamic-classicann-{region}` | `profile-classicann-{region}` |

The Classic game data and profile pages use the same paths for every Classic version; only the namespace changes.
Character profile data updates when the character logs out; guild data updates at a regular interval.

## Not covered by the saved pages

- **App token:** use the OAuth client-credentials flow (`POST https://oauth.battle.net/token` with
  `grant_type=client_credentials` and your client ID and secret), then send `Authorization: Bearer <token>`.
  This is from general knowledge; the portal's Getting Started guide wasn't among the saved pages.
- **WoW Forever:** none of the saved pages mentions it. The API does serve Forever data; see below.

## WoW Forever (community findings, undocumented)

**Unverified by this repo:** nothing here was tested with our own API key, and we found no Blizzard documentation
for it. It comes from developers who probed the API in November and December 2026, and it can change without
notice. The sources agree on the namespaces and auction paths.

| Kind | Namespace |
|---|---|
| Static | `static-forever-{region}` |
| Dynamic | `dynamic-forever-{region}` |
| Profile | `profile-forever-{region}` |

Regions `us`, `eu`, `kr` and `tw` work.

- **Rulesets replace realms.** The realm and connected-realm indexes return 404. Use `/data/wow/ruleset/index` and
  `/data/wow/ruleset/{id}`. Community mapping of IDs: 1 PvP, 2 Normal, 3 RP, 4 Hardcore, 15 RP-PvP. In December the
  index listed 1, 2, 3 and 15 for US and EU, and 1 and 2 for KR and TW.
- **Auctions:**
  - `/data/wow/ruleset/{ruleset}/auctions/` lists the houses. The trailing slash is required.
  - `/data/wow/ruleset/{ruleset}/auctions/{house}` returns item auctions.
  - `/data/wow/ruleset/{ruleset}/auctions/{house}/commodities` returns that house's commodities.
  - Data refreshes about hourly.
- **Every ruleset returns the same 15 houses**, so query one ruleset and pick houses by ID. Don't add rulesets up.

  | Faction | PvP | Normal | Hardcore | RP | RP-PvP |
  |---|---|---|---|---|---|
  | Alliance | 110 | 111 | 112 | 119 | 123 |
  | Horde | 113 | 114 | 115 | 120 | 124 |
  | Blackwater | 116 | 117 | 118 | 121 | 125 |

- **Characters and guilds have no realm.** A character's slug is `{name}-{surname}` in lowercase, and guilds are at
  `/data/wow/guild/{guild-slug}`. Characters appear from level 10, after logging out. `hunter-pets` returns 404.
- **Item data is incomplete.** Many items on the auction house return 404 from `/data/wow/item/{id}` (one sample
  found 42 of 90 missing), so have a fallback for names.

Sources: [Blizzard API forum thread](https://us.forums.blizzard.com/en/blizzard/t/wow-forever-api-what-works-so-far-plus-a-ts-client/60334)
(5 November to 1 December, community posts only),
[wow-auction-engine issue 125](https://github.com/ukon1990/wow-auction-engine/issues/125) (1 December),
[wow-forever-auction-house-tracker](https://github.com/DioMenuzzo/wow-forever-auction-house-tracker) (house and
ruleset table).
