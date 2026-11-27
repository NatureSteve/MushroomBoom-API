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

## Not covered by the saved pages

- **App token:** use the OAuth client-credentials flow (`POST https://oauth.battle.net/token` with
  `grant_type=client_credentials` and your client ID and secret), then send `Authorization: Bearer <token>`.
  This is from general knowledge; the portal's Getting Started guide wasn't among the saved pages.
- **Which Classic namespace fits which realm type.** The portal points to a separate "World of Warcraft Classic
  Namespaces" page, which wasn't saved. **Unverified:** the open-source Go client FuzzyStatic/blizzard uses
  `*-classic-*` for progression Classic, `*-classic1x-*` for Classic Era, and `*-classicann-*` for Anniversary
  realms, with the same paths as the Classic page.
- **WoW Forever:** none of the pages mentions it, so whether Forever realms have web API data, and under which
  namespace, is unknown.
