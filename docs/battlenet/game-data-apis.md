# Battle.net Game Data and Profile web APIs (World of Warcraft)

These are **HTTP web APIs**, not in-game Lua. Use them from a website, bot or script, never from an addon
(addons cannot make HTTP requests). For Classic addon work they matter mainly for building price databases
outside the game (for example from the Classic auction house endpoints).

> **Source note.** The official page
> (<https://community.developer.battle.net/documentation/world-of-warcraft/game-data-apis>) refuses automated
> fetching, so the endpoint tables below are extracted from the open-source Go client
> [FuzzyStatic/blizzard](https://github.com/FuzzyStatic/blizzard) (MIT, last commit July 2026), which wraps every
> endpoint. The general notes are from general knowledge. Check both against the official page before relying on
> them. Regenerate the tables with `tools/fz_extract.py` and `tools/bn_gen.py`.

## How a request is formed

- **Host:** `https://{region}.api.blizzard.com` with region `us`, `eu`, `kr` or `tw`. China uses
  `https://gateway.battlenet.com.cn`.
- **Auth:** get an access token with the OAuth client-credentials flow (`POST https://oauth.battle.net/token`,
  `grant_type=client_credentials`, using the client ID/secret from the developer portal), then send
  `Authorization: Bearer <token>`.
- **Namespace:** every request needs one, as the `Battlenet-Namespace` header or a `?namespace=` query parameter.
  `static-*` is patch data (items, spells, classes), `dynamic-*` is live data (realms, auctions, leaderboards),
  `profile-*` is character data.

  | Game version | Static | Dynamic | Profile |
  |---|---|---|---|
  | Retail | `static-us` | `dynamic-us` | `profile-us` |
  | Progression Classic (MoP Classic) | `static-classic-us` | `dynamic-classic-us` | `profile-classic-us` |
  | Classic Era (1.15) | `static-classic1x-us` | `dynamic-classic1x-us` | `profile-classic1x-us` |
  | Anniversary realms | `static-classicann-us` | `dynamic-classicann-us` | `profile-classicann-us` |

  Replace `us` with the region. *No WoW Forever namespace appears in the client library, and I could not check
  Blizzard's page; whether Forever realms have web API data is unknown.* *The `classicann` names come from the client library, not from Blizzard's page.*
- **Locale:** `?locale=en_US` (and so on) returns one language; omit it to get every locale in each string field.
- **Search endpoints** (`/data/wow/search/...`) take field filters such as `?name.en_US=Thunderfury&orderby=id&_page=1`.
- **Auctions:** Retail has per-connected-realm auctions plus a region-wide `/data/wow/auctions/commodities`.
  Classic flavors use `/data/wow/connected-realm/{id}/auctions/index` to list the auction houses (Alliance,
  Horde, Blackwater/neutral) and then `/auctions/{auctionHouseID}` for one house. Data refreshes about once an hour.

## Retail Game Data

Namespace `static-*` is for data that changes with patches, `dynamic-*` for live data (realms, auctions, leaderboards).

| Area | Method | Path | Namespace |
|---|---|---|---|
| achievement | GET | `/data/wow/achievement/index` | `static-{region}` |
| achievement | GET | `/data/wow/achievement/{achievementID}` | `static-{region}` |
| achievement | GET | `/data/wow/media/achievement/{achievementID}` | `static-{region}` |
| achievement-category | GET | `/data/wow/achievement-category/index` | `static-{region}` |
| achievement-category | GET | `/data/wow/achievement-category/{achievementCategoryID}` | `static-{region}` |
| auctions | GET | `/data/wow/auctions/commodities` | `dynamic-{region}` |
| azerite-essence | GET | `/data/wow/azerite-essence/index` | `static-{region}` |
| azerite-essence | GET | `/data/wow/azerite-essence/{azeriteEssenceID}` | `static-{region}` |
| azerite-essence | GET | `/data/wow/media/azerite-essence/{azeriteEssenceID}` | `static-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}/auctions` | `dynamic-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/index` | `dynamic-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}` | `dynamic-{region}` |
| connected-realm | GET | `/data/wow/search/connected-realm?<search params>` | `dynamic-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}/mythic-leaderboard/index` | `dynamic-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}/mythic-leaderboard/{dungeonID}/period/{period}` | `dynamic-{region}` |
| covenant | GET | `/data/wow/covenant/index` | `static-{region}` |
| covenant | GET | `/data/wow/covenant/{covenantID}` | `static-{region}` |
| covenant | GET | `/data/wow/media/covenant/{covenantID}` | `static-{region}` |
| covenant | GET | `/data/wow/covenant/soulbind/index` | `static-{region}` |
| covenant | GET | `/data/wow/covenant/soulbind/{soulbindID}` | `static-{region}` |
| covenant | GET | `/data/wow/covenant/conduit/index` | `static-{region}` |
| covenant | GET | `/data/wow/covenant/conduit/{conduitID}` | `static-{region}` |
| creature | GET | `/data/wow/creature/{creatureID}` | `static-{region}` |
| creature-display | GET | `/data/wow/media/creature-display/{creatureDisplayID}` | `static-{region}` |
| creature-family | GET | `/data/wow/creature-family/index` | `static-{region}` |
| creature-family | GET | `/data/wow/creature-family/{creatureFamilyID}` | `static-{region}` |
| creature-family | GET | `/data/wow/media/creature-family/{creatureFamilyID}` | `static-{region}` |
| creature-type | GET | `/data/wow/creature-type/index` | `static-{region}` |
| creature-type | GET | `/data/wow/creature-type/{creatureTypeID}` | `static-{region}` |
| guild-crest | GET | `/data/wow/guild-crest/index` | `static-{region}` |
| guild-crest | GET | `/data/wow/media/guild-crest/border/{borderID}` | `static-{region}` |
| guild-crest | GET | `/data/wow/media/guild-crest/emblem/{emblemID}` | `static-{region}` |
| item | GET | `/data/wow/item/{itemID}` | `static-{region}` |
| item | GET | `/data/wow/search/item?<search params>` | `static-{region}` |
| item | GET | `/data/wow/media/item/{itemID}` | `static-{region}` |
| item-appearance | GET | `/data/wow/item-appearance/{appearanceID}` | `static-{region}` |
| item-appearance | GET | `/data/wow/search/item-appearance?<search params>` | `static-{region}` |
| item-appearance | GET | `/data/wow/item-appearance/set/index` | `static-{region}` |
| item-appearance | GET | `/data/wow/item-appearance/set/{itemAppearanceSetID}` | `static-{region}` |
| item-appearance | GET | `/data/wow/item-appearance/slot/index` | `static-{region}` |
| item-appearance | GET | `/data/wow/item-appearance/slot/{itemAppearanceSlot}` | `static-{region}` |
| item-class | GET | `/data/wow/item-class/index` | `static-{region}` |
| item-class | GET | `/data/wow/item-class/{itemClassID}` | `static-{region}` |
| item-class | GET | `/data/wow/item-class/{itemClassID}/item-subclass/{itemSubclassID}` | `static-{region}` |
| item-set | GET | `/data/wow/item-set/index` | `static-{region}` |
| item-set | GET | `/data/wow/item-set/{itemSetID}` | `static-{region}` |
| journal-encounter | GET | `/data/wow/journal-encounter/index` | `static-{region}` |
| journal-encounter | GET | `/data/wow/journal-encounter/{journalEncounterID}` | `static-{region}` |
| journal-expansion | GET | `/data/wow/journal-expansion/index` | `static-{region}` |
| journal-expansion | GET | `/data/wow/journal-expansion/{journalExpansionID}` | `static-{region}` |
| journal-instance | GET | `/data/wow/journal-instance/index` | `static-{region}` |
| journal-instance | GET | `/data/wow/journal-instance/{journalInstanceID}` | `static-{region}` |
| journal-instance | GET | `/data/wow/media/journal-instance/{journalInstanceID}` | `static-{region}` |
| keystone-affix | GET | `/data/wow/keystone-affix/index` | `static-{region}` |
| keystone-affix | GET | `/data/wow/keystone-affix/{keystoneAffixID}` | `static-{region}` |
| keystone-affix | GET | `/data/wow/media/keystone-affix/{keystoneAffixID}` | `static-{region}` |
| leaderboard | GET | `/data/wow/leaderboard/hall-of-fame/{raid}/{faction}` | `dynamic-{region}` |
| media | GET | `/data/wow/search/media?tags={tags}&orderby={orderBy}&_page={page}&access_token=` | `static-{region}` |
| modified-crafting | GET | `/data/wow/modified-crafting/index` | `static-{region}` |
| modified-crafting | GET | `/data/wow/modified-crafting/category/index` | `static-{region}` |
| modified-crafting | GET | `/data/wow/modified-crafting/category/{categoryID}` | `static-{region}` |
| modified-crafting | GET | `/data/wow/modified-crafting/reagent-slot-type/index` | `static-{region}` |
| modified-crafting | GET | `/data/wow/modified-crafting/reagent-slot-type/{slotTypeID}` | `static-{region}` |
| mount | GET | `/data/wow/mount/index` | `static-{region}` |
| mount | GET | `/data/wow/mount/{mountID}` | `static-{region}` |
| mount | GET | `/data/wow/search/mount?<search params>` | `static-{region}` |
| mythic-keystone | GET | `/data/wow/mythic-keystone/dungeon/index` | `dynamic-{region}` |
| mythic-keystone | GET | `/data/wow/mythic-keystone/dungeon/{dungeonID}` | `dynamic-{region}` |
| mythic-keystone | GET | `/data/wow/mythic-keystone/index` | `dynamic-{region}` |
| mythic-keystone | GET | `/data/wow/mythic-keystone/period/index` | `dynamic-{region}` |
| mythic-keystone | GET | `/data/wow/mythic-keystone/period/{periodID}` | `dynamic-{region}` |
| mythic-keystone | GET | `/data/wow/mythic-keystone/season/index` | `dynamic-{region}` |
| mythic-keystone | GET | `/data/wow/mythic-keystone/season/{seasonID}` | `dynamic-{region}` |
| pet | GET | `/data/wow/pet/index` | `static-{region}` |
| pet | GET | `/data/wow/pet/{petID}` | `static-{region}` |
| pet | GET | `/data/wow/media/pet/{petID}` | `static-{region}` |
| pet-ability | GET | `/data/wow/pet-ability/index` | `static-{region}` |
| pet-ability | GET | `/data/wow/pet-ability/{petAbilityID}` | `static-{region}` |
| pet-ability | GET | `/data/wow/media/pet-ability/{petAbilityID}` | `static-{region}` |
| playable-class | GET | `/data/wow/playable-class/index` | `static-{region}` |
| playable-class | GET | `/data/wow/playable-class/{classID}` | `static-{region}` |
| playable-class | GET | `/data/wow/media/playable-class/{classID}` | `static-{region}` |
| playable-class | GET | `/data/wow/playable-class/{classID}/pvp-talent-slots` | `static-{region}` |
| playable-race | GET | `/data/wow/playable-race/index` | `static-{region}` |
| playable-race | GET | `/data/wow/playable-race/{raceID}` | `static-{region}` |
| playable-specialization | GET | `/data/wow/playable-specialization/index` | `static-{region}` |
| playable-specialization | GET | `/data/wow/playable-specialization/{specID}` | `static-{region}` |
| playable-specialization | GET | `/data/wow/media/playable-specialization/{specID}` | `static-{region}` |
| power-type | GET | `/data/wow/power-type/index` | `static-{region}` |
| power-type | GET | `/data/wow/power-type/{powerTypeID}` | `static-{region}` |
| profession | GET | `/data/wow/profession/index` | `static-{region}` |
| profession | GET | `/data/wow/profession/{professionID}` | `static-{region}` |
| profession | GET | `/data/wow/media/profession/{professionID}` | `static-{region}` |
| profession | GET | `/data/wow/profession/{professionID}/skill-tier/{skillTierID}` | `static-{region}` |
| pvp-season | GET | `/data/wow/pvp-season/index` | `dynamic-{region}` |
| pvp-season | GET | `/data/wow/pvp-season/{pvpSeasonID}` | `dynamic-{region}` |
| pvp-season | GET | `/data/wow/pvp-season/{pvpSeasonID}/pvp-leaderboard/index` | `dynamic-{region}` |
| pvp-season | GET | `/data/wow/pvp-season/{pvpSeasonID}/pvp-leaderboard/{pvpBracket}` | `dynamic-{region}` |
| pvp-season | GET | `/data/wow/pvp-season/{pvpSeasonID}/pvp-reward/index` | `dynamic-{region}` |
| pvp-talent | GET | `/data/wow/pvp-talent/` | `static-{region}` |
| pvp-talent | GET | `/data/wow/pvp-talent/{pvpTalentID}` | `static-{region}` |
| pvp-tier | GET | `/data/wow/media/pvp-tier/{pvpTierID}` | `static-{region}` |
| pvp-tier | GET | `/data/wow/pvp-tier/index` | `static-{region}` |
| pvp-tier | GET | `/data/wow/pvp-tier/{pvpTierID}` | `static-{region}` |
| pvp-tier | GET | `/data/wow/pvp-tier/{reputationFactionID}` | `static-{region}` |
| quest | GET | `/data/wow/quest/index` | `static-{region}` |
| quest | GET | `/data/wow/quest/{questID}` | `static-{region}` |
| quest | GET | `/data/wow/quest/category/index` | `static-{region}` |
| quest | GET | `/data/wow/quest/category/{questCategoryID}` | `static-{region}` |
| quest | GET | `/data/wow/quest/area/index` | `static-{region}` |
| quest | GET | `/data/wow/quest/area/{questAreaID}` | `static-{region}` |
| quest | GET | `/data/wow/quest/type/index` | `static-{region}` |
| quest | GET | `/data/wow/quest/type/{questTypeID}` | `static-{region}` |
| realm | GET | `/data/wow/realm/index` | `dynamic-{region}` |
| realm | GET | `/data/wow/realm/{realmSlug}` | `dynamic-{region}` |
| realm | GET | `/data/wow/search/realm?<search params>` | `dynamic-classic-{region}` |
| recipe | GET | `/data/wow/recipe/{recipeID}` | `static-{region}` |
| recipe | GET | `/data/wow/media/recipe/{recipeID}` | `static-{region}` |
| region | GET | `/data/wow/region/index` | `dynamic-{region}` |
| region | GET | `/data/wow/region/{regionID}` | `dynamic-{region}` |
| reputation-faction | GET | `/data/wow/reputation-faction/index` | `static-{region}` |
| reputation-tiers | GET | `/data/wow/reputation-tiers/index` | `static-{region}` |
| reputation-tiers | GET | `/data/wow/reputation-tiers/{reputationTiersID}` | `static-{region}` |
| spell | GET | `/data/wow/spell/{spellID}` | `static-{region}` |
| spell | GET | `/data/wow/media/spell/{spellID}` | `static-{region}` |
| spell | GET | `/data/wow/search/spell?<search params>` | `static-{region}` |
| talent | GET | `/data/wow/talent/` | `static-{region}` |
| talent | GET | `/data/wow/talent/{talentID}` | `static-{region}` |
| tech-talent | GET | `/data/wow/tech-talent/index` | `static-{region}` |
| tech-talent | GET | `/data/wow/tech-talent/{techTalentID}` | `static-{region}` |
| tech-talent | GET | `/data/wow/media/tech-talent/{techTalentID}` | `static-{region}` |
| tech-talent-tree | GET | `/data/wow/tech-talent-tree/index` | `static-{region}` |
| tech-talent-tree | GET | `/data/wow/tech-talent-tree/{techTalentTreeID}` | `static-{region}` |
| title | GET | `/data/wow/title/index` | `static-{region}` |
| title | GET | `/data/wow/title/{titleID}` | `static-{region}` |
| token | GET | `/data/wow/token/index` | `dynamic-{region}` |
| toy | GET | `/data/wow/toy/index` | `static-{region}` |
| toy | GET | `/data/wow/toy/{toyID}` | `static-{region}` |

## Classic Era Game Data (Vanilla 1.15 realms, incl. Hardcore)

Same paths as the progression Classic set, but with the `classic1x` namespaces.

| Area | Method | Path | Namespace |
|---|---|---|---|
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}/auctions/index` | `dynamic-classic1x-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}/auctions/{auctionHouseID}` | `dynamic-classic1x-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/index` | `dynamic-classic1x-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}` | `dynamic-classic1x-{region}` |
| connected-realm | GET | `/data/wow/search/connected-realm?<search params>` | `dynamic-classic1x-{region}` |
| creature | GET | `/data/wow/creature/{creatureID}` | `static-classic1x-{region}` |
| creature-display | GET | `/data/wow/media/creature-display/{creatureDisplayID}` | `static-classic1x-{region}` |
| creature-family | GET | `/data/wow/creature-family/index` | `static-classic1x-{region}` |
| creature-family | GET | `/data/wow/creature-family/{creatureFamilyID}` | `static-classic1x-{region}` |
| creature-family | GET | `/data/wow/media/creature-family/{creatureFamilyID}` | `static-classic1x-{region}` |
| creature-type | GET | `/data/wow/creature-type/index` | `static-classic1x-{region}` |
| creature-type | GET | `/data/wow/creature-type/{creatureTypeID}` | `static-classic1x-{region}` |
| guild-crest | GET | `/data/wow/guild-crest/index` | `static-classic1x-{region}` |
| guild-crest | GET | `/data/wow/media/guild-crest/border/{borderID}` | `static-classic1x-{region}` |
| guild-crest | GET | `/data/wow/media/guild-crest/emblem/{emblemID}` | `static-classic1x-{region}` |
| item | GET | `/data/wow/item/{itemID}` | `static-classic1x-{region}` |
| item | GET | `/data/wow/media/item/{itemID}` | `static-classic1x-{region}` |
| item-class | GET | `/data/wow/item-class/index` | `static-classic1x-{region}` |
| item-class | GET | `/data/wow/item-class/{itemClassID}` | `static-classic1x-{region}` |
| item-class | GET | `/data/wow/item-class/{itemClassID}/item-subclass/{itemSubclassID}` | `static-classic1x-{region}` |
| playable-class | GET | `/data/wow/playable-class/index` | `static-classic1x-{region}` |
| playable-class | GET | `/data/wow/playable-class/{classID}` | `static-classic1x-{region}` |
| playable-class | GET | `/data/wow/media/playable-class/{playableClassID}` | `static-classic1x-{region}` |
| playable-race | GET | `/data/wow/playable-race/index` | `static-classic1x-{region}` |
| playable-race | GET | `/data/wow/playable-race/{raceID}` | `static-classic1x-{region}` |
| power-type | GET | `/data/wow/power-type/index` | `static-classic1x-{region}` |
| power-type | GET | `/data/wow/power-type/{powerTypeID}` | `static-classic1x-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/index` | `dynamic-classic1x-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/index` | `dynamic-classic1x-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/{pvpSeasonID}` | `dynamic-classic1x-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/{pvpSeasonID}/pvp-leaderboard/index` | `dynamic-classic1x-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/{pvpSeasonID}/pvp-leaderboard/{pvpBracket}` | `dynamic-classic1x-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/{pvpSeasonID}/pvp-reward/index` | `dynamic-classic1x-{region}` |
| pvp-season | GET | `/data/wow/pvp-season/index` | `dynamic-classic1x-{region}` |
| pvp-season | GET | `/data/wow/pvp-season/{pvpSeasonID}` | `dynamic-classic1x-{region}` |
| realm | GET | `/data/wow/realm/index` | `dynamic-classic1x-{region}` |
| realm | GET | `/data/wow/realm/{realmSlug}` | `dynamic-classic1x-{region}` |
| realm | GET | `/data/wow/search/realm?<search params>` | `dynamic-classic1x-{region}` |
| region | GET | `/data/wow/region/index` | `dynamic-classic1x-{region}` |
| region | GET | `/data/wow/region/{regionID}` | `dynamic-classic1x-{region}` |

## Anniversary realms Game Data

Same paths with the `classicann` namespaces. **Unverified guess:** the namespace name is taken from the client library listed below, not from Blizzard's page.

| Area | Method | Path | Namespace |
|---|---|---|---|
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}/auctions/index` | `dynamic-classicann-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}/auctions/{auctionHouseID}` | `dynamic-classicann-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/index` | `dynamic-classicann-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}` | `dynamic-classicann-{region}` |
| connected-realm | GET | `/data/wow/search/connected-realm?<search params>` | `dynamic-classicann-{region}` |
| creature | GET | `/data/wow/creature/{creatureID}` | `static-classicann-{region}` |
| creature-display | GET | `/data/wow/media/creature-display/{creatureDisplayID}` | `static-classicann-{region}` |
| creature-family | GET | `/data/wow/creature-family/index` | `static-classicann-{region}` |
| creature-family | GET | `/data/wow/creature-family/{creatureFamilyID}` | `static-classicann-{region}` |
| creature-family | GET | `/data/wow/media/creature-family/{creatureFamilyID}` | `static-classicann-{region}` |
| creature-type | GET | `/data/wow/creature-type/index` | `static-classicann-{region}` |
| creature-type | GET | `/data/wow/creature-type/{creatureTypeID}` | `static-classicann-{region}` |
| guild-crest | GET | `/data/wow/guild-crest/index` | `static-classicann-{region}` |
| guild-crest | GET | `/data/wow/media/guild-crest/border/{borderID}` | `static-classicann-{region}` |
| guild-crest | GET | `/data/wow/media/guild-crest/emblem/{emblemID}` | `static-classicann-{region}` |
| item | GET | `/data/wow/item/{itemID}` | `static-classicann-{region}` |
| item | GET | `/data/wow/media/item/{itemID}` | `static-classicann-{region}` |
| item-class | GET | `/data/wow/item-class/{itemClassID}/item-subclass/{itemSubclassID}` | `static-classicann-{region}` |
| item-class | GET | `/data/wow/item-class/index` | `static-classicann-{region}` |
| item-class | GET | `/data/wow/item-class/{itemClassID}` | `static-classicann-{region}` |
| playable-class | GET | `/data/wow/playable-class/index` | `static-classicann-{region}` |
| playable-class | GET | `/data/wow/playable-class/{classID}` | `static-classicann-{region}` |
| playable-class | GET | `/data/wow/media/playable-class/{playableClassID}` | `static-classicann-{region}` |
| playable-race | GET | `/data/wow/playable-race/index` | `static-classicann-{region}` |
| playable-race | GET | `/data/wow/playable-race/{raceID}` | `static-classicann-{region}` |
| power-type | GET | `/data/wow/power-type/index` | `static-classicann-{region}` |
| power-type | GET | `/data/wow/power-type/{powerTypeID}` | `static-classicann-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/index` | `dynamic-classicann-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/index` | `dynamic-classicann-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/{pvpSeasonID}` | `dynamic-classicann-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/{pvpSeasonID}/pvp-leaderboard/index` | `dynamic-classicann-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/{pvpSeasonID}/pvp-leaderboard/{pvpBracket}` | `dynamic-classicann-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/{pvpSeasonID}/pvp-reward/index` | `dynamic-classicann-{region}` |
| pvp-season | GET | `/data/wow/pvp-season/index` | `dynamic-classicann-{region}` |
| pvp-season | GET | `/data/wow/pvp-season/{pvpSeasonID}` | `dynamic-classicann-{region}` |
| realm | GET | `/data/wow/realm/index` | `dynamic-classicann-{region}` |
| realm | GET | `/data/wow/realm/{realmSlug}` | `dynamic-classicann-{region}` |
| realm | GET | `/data/wow/search/realm?<search params>` | `dynamic-classicann-{region}` |
| region | GET | `/data/wow/region/index` | `dynamic-classicann-{region}` |
| region | GET | `/data/wow/region/{regionID}` | `dynamic-classicann-{region}` |

## Progression Classic Game Data (MoP Classic and earlier progression realms)

`static-classic-*` / `dynamic-classic-*` namespaces.

| Area | Method | Path | Namespace |
|---|---|---|---|
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}/auctions/index` | `dynamic-classic-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}/auctions/{auctionHouseID}` | `dynamic-classic-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/index` | `dynamic-classic-{region}` |
| connected-realm | GET | `/data/wow/connected-realm/{connectedRealmID}` | `dynamic-classic-{region}` |
| connected-realm | GET | `/data/wow/search/connected-realm?<search params>` | `dynamic-classic-{region}` |
| creature | GET | `/data/wow/creature/{creatureID}` | `static-classic-{region}` |
| creature-display | GET | `/data/wow/media/creature-display/{creatureDisplayID}` | `static-classic-{region}` |
| creature-family | GET | `/data/wow/creature-family/index` | `static-classic-{region}` |
| creature-family | GET | `/data/wow/creature-family/{creatureFamilyID}` | `static-classic-{region}` |
| creature-family | GET | `/data/wow/media/creature-family/{creatureFamilyID}` | `static-classic-{region}` |
| creature-type | GET | `/data/wow/creature-type/index` | `static-classic-{region}` |
| creature-type | GET | `/data/wow/creature-type/{creatureTypeID}` | `static-classic-{region}` |
| guild-crest | GET | `/data/wow/guild-crest/index` | `static-classic-{region}` |
| guild-crest | GET | `/data/wow/media/guild-crest/border/{borderID}` | `static-classic-{region}` |
| guild-crest | GET | `/data/wow/media/guild-crest/emblem/{emblemID}` | `static-classic-{region}` |
| item | GET | `/data/wow/item/{itemID}` | `static-classic-{region}` |
| item | GET | `/data/wow/media/item/{itemID}` | `static-classic-{region}` |
| item-class | GET | `/data/wow/item-class/index` | `static-classic-{region}` |
| item-class | GET | `/data/wow/item-class/{itemClassID}` | `static-classic-{region}` |
| item-class | GET | `/data/wow/item-class/{itemClassID}/item-subclass/{itemSubclassID}` | `static-classic-{region}` |
| playable-class | GET | `/data/wow/playable-class/index` | `static-classic-{region}` |
| playable-class | GET | `/data/wow/playable-class/{classID}` | `static-classic-{region}` |
| playable-class | GET | `/data/wow/media/playable-class/{playableClassID}` | `static-classic-{region}` |
| playable-race | GET | `/data/wow/playable-race/index` | `static-classic-{region}` |
| playable-race | GET | `/data/wow/playable-race/{raceID}` | `static-classic-{region}` |
| power-type | GET | `/data/wow/power-type/index` | `static-classic-{region}` |
| power-type | GET | `/data/wow/power-type/{powerTypeID}` | `static-classic-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/index` | `dynamic-classic-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/index` | `dynamic-classic-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/{pvpSeasonID}` | `dynamic-classic-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/{pvpSeasonID}/pvp-leaderboard/index` | `dynamic-classic-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/{pvpSeasonID}/pvp-leaderboard/{pvpBracket}` | `dynamic-classic-{region}` |
| pvp-region | GET | `/data/wow/pvp-region/{pvpRegionID}/pvp-season/{pvpSeasonID}/pvp-reward/index` | `dynamic-classic-{region}` |
| pvp-season | GET | `/data/wow/pvp-season/index` | `dynamic-classic-{region}` |
| pvp-season | GET | `/data/wow/pvp-season/{pvpSeasonID}` | `dynamic-classic-{region}` |
| realm | GET | `/data/wow/realm/index` | `dynamic-classic-{region}` |
| realm | GET | `/data/wow/realm/{realmSlug}` | `dynamic-classic-{region}` |
| realm | GET | `/data/wow/search/realm?<search params>` | `dynamic-classic-{region}` |
| region | GET | `/data/wow/region/index` | `dynamic-classic-{region}` |
| region | GET | `/data/wow/region/{regionID}` | `dynamic-classic-{region}` |

## Profile APIs (Retail; Classic uses the same paths with profile-classic*/profile-classic1x* namespaces)

`/profile/user/wow` needs a user OAuth token (authorization code flow, scope `wow.profile`); the character endpoints work with client credentials.

| Area | Method | Path | Namespace |
|---|---|---|---|
| Profile: character | GET | `/profile/wow/character/{realmSlug}/{characterName}` | `profile-{region}` |
| Profile: user/wow | GET | `/profile/user/wow` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/achievements` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/achievements/statistics` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/appearance` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/collections` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/collections/decor` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/collections/heirlooms` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/collections/mounts` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/collections/pets` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/collections/toys` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/collections/transmogs` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/encounters` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/encounters/dungeons` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/encounters/raids` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/equipment` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/hunter-pets` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/character-media` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/mythic-keystone-profile` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/mythic-keystone-profile/season/{seasonID}` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/professions` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/status` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/mythic-keystone-profile` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/mythic-keystone-profile/season/{seasonID}` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/pvp-bracket/{pvpBracket}` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/pvp-summary` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/quests` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/quests/completed` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/reputations` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/soulbinds` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/specializations` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/statistics` | `profile-{region}` |
| Profile: {realmSlug} | GET | `/profile/wow/character/{realmSlug}/{characterName}/titles` | `profile-{region}` |
| guild | GET | `/data/wow/guild/{realmSlug}/{nameSlug}` | `profile-{region}` |
| guild | GET | `/data/wow/guild/{realmSlug}/{nameSlug}/activity` | `profile-{region}` |
| guild | GET | `/data/wow/guild/{realmSlug}/{nameSlug}/achievements` | `profile-{region}` |
| guild | GET | `/data/wow/guild/{realmSlug}/{nameSlug}/roster` | `profile-{region}` |
