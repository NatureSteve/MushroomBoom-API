# Classic Game Data APIs (Battle.net web API)

Converted from a saved copy of Blizzard's developer portal page (saved 2026-11-27). Overview, hosts, namespaces and auth: [README.md](README.md). Example values are the defaults the portal's *Try It* form shows.


## Auction House API

**Auction House Index**: `GET /data/wow/connected-realm/{connectedRealmId}/auctions/index`

Returns an index of auction houses for a connected realm. See the Connected Realm API for information about retrieving a list of connected realm IDs.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{connectedRealmId}` | integer | yes | `4372` | The ID of the connected realm. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Auctions**: `GET /data/wow/connected-realm/{connectedRealmId}/auctions/{auctionHouseId}`

Returns all active auctions for a specific auction house on a connected realm. See the Connected Realm API for information about retrieving a list of connected realm IDs. Auction house data updates at a set interval. The value was initially set at 1 hour; however, it might change over time without notice. Depending on the number of active auctions on the specified connected realm, the response from this endpoint may be rather large, sometimes exceeding 10 MB.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{connectedRealmId}` | integer | yes | `4372` | The ID of the connected realm. |
| `{auctionHouseId}` | integer | yes | `2` | The ID of the auction house. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Connected Realm API

**Connected Realms Index**: `GET /data/wow/connected-realm/index`

Returns an index of connected realms.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Connected Realm**: `GET /data/wow/connected-realm/{connectedRealmId}`

Returns a connected realm by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{connectedRealmId}` | integer | yes | `4388` | The ID of the connected realm. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Connected Realms Search**: `GET /data/wow/search/connected-realm`

Performs a search of connected realms. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `status.type` | string |  | `UP` | The status of the connected realm, UP or DOWN. (example search field) |
| `realms.timezone` | string |  | `America/New_York` | The timezone of the realm. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

## Creature API

**Creature Families Index**: `GET /data/wow/creature-family/index`

Returns an index of creature families.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Creature Family**: `GET /data/wow/creature-family/{creatureFamilyId}`

Returns a creature family by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{creatureFamilyId}` | integer | yes | `1` | The ID of the creature family. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Creature Types Index**: `GET /data/wow/creature-type/index`

Returns an index of creature types.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Creature Type**: `GET /data/wow/creature-type/{creatureTypeId}`

Returns a creature type by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{creatureTypeId}` | integer | yes | `1` | The ID of the creature type. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Creature**: `GET /data/wow/creature/{creatureId}`

Returns a creature by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{creatureId}` | integer | yes | `30` | The ID of the creature. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Creature Search**: `GET /data/wow/search/creature`

Performs a search of creatures. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `name.en_US` | string |  | `Dragon` | The name of the creature. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

**Creature Display Media**: `GET /data/wow/media/creature-display/{creatureDisplayId}`

Returns media for a creature display by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{creatureDisplayId}` | integer | yes | `30` | The ID of the creature display. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Creature Family Media**: `GET /data/wow/media/creature-family/{creatureFamilyId}`

Returns media for a creature family by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{creatureFamilyId}` | integer | yes | `1` | The ID of the creature family. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Guild Crest API

**Guild Crest Components Index**: `GET /data/wow/guild-crest/index`

Returns an index of guild crest media.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Guild Crest Border Media**: `GET /data/wow/media/guild-crest/border/{borderId}`

Returns media for a guild crest border by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{borderId}` | integer | yes | `0` | The ID of the guild crest border. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Guild Crest Emblem Media**: `GET /data/wow/media/guild-crest/emblem/{emblemId}`

Returns media for a guild crest emblem by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{emblemId}` | integer | yes | `0` | The ID of the guild crest emblem. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Item API

**Item Classes Index**: `GET /data/wow/item-class/index`

Returns an index of item classes.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Class**: `GET /data/wow/item-class/{itemClassId}`

Returns an item class by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{itemClassId}` | string | yes | `0` | The ID of the item class. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Subclass**: `GET /data/wow/item-class/{itemClassId}/item-subclass/{itemSubclassId}`

Returns an item subclass by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{itemClassId}` | string | yes | `0` | The ID of the item class. |
| `{itemSubclassId}` | string | yes | `0` | The ID of the item subclass. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item**: `GET /data/wow/item/{itemId}`

Returns an item by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{itemId}` | string | yes | `19019` | The ID of the item. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Media**: `GET /data/wow/media/item/{itemId}`

Returns media for an item by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{itemId}` | integer | yes | `19019` | The ID of the item. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Search**: `GET /data/wow/search/item`

Performs a search of items. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `name.en_US` | string |  | `Thunderfury` | The name of the item. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

## Media Search API

**Media Search**: `GET /data/wow/search/media`

Performs a search of all types of media documents. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `tags` | string |  | `item` | The media document type as derived from the URL. For example, /wow/media/item/{id} will have tag 'item'. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

## Playable Class API

**Playable Classes Index**: `GET /data/wow/playable-class/index`

Returns an index of playable classes.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Playable Class**: `GET /data/wow/playable-class/{classId}`

Returns a playable class by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{classId}` | integer | yes | `7` | The ID of the playable class. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Playable Class Media**: `GET /data/wow/media/playable-class/{playableClassId}`

Returns media for a playable class by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{playableClassId}` | integer | yes | `7` | The ID of the playable class. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Playable Race API

**Playable Races Index**: `GET /data/wow/playable-race/index`

Returns an index of playable races.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Playable Race**: `GET /data/wow/playable-race/{playableRaceId}`

Returns a playable race by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{playableRaceId}` | integer | yes | `2` | The ID of the playable race. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Power Type API

**Power Types Index**: `GET /data/wow/power-type/index`

Returns an index of power types.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Power Type**: `GET /data/wow/power-type/{powerTypeId}`

Returns a power type by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{powerTypeId}` | integer | yes | `0` | The ID of the power type. |
| `namespace` | string | yes | `static-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## PvP Season API

**PvP Seasons Index**: `GET /data/wow/pvp-season/index`

Returns an index of PvP seasons.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Season**: `GET /data/wow/pvp-season/{pvpSeasonId}`

Returns a PvP season by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpSeasonId}` | integer | yes | `1` | The ID of the PvP season. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Region Index**: `GET /data/wow/pvp-region/index`

Returns an index of PvP Regions.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Regional Season Index**: `GET /data/wow/pvp-region/{pvpRegionId}/pvp-season/index`

Returns an index of PvP Seasons in a PvP region.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpRegionId}` | integer | yes | `1` | The ID of the PvP region. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Regional Season**: `GET /data/wow/pvp-region/{pvpRegionId}/pvp-season/{pvpSeasonId}`

Returns a PvP season by region ID and season ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpRegionId}` | integer | yes | `1` | The ID of the PvP region. |
| `{pvpSeasonId}` | integer | yes | `1` | The ID of the PvP season. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Leaderboards Index**: `GET /data/wow/pvp-region/{pvpRegionId}/pvp-season/{pvpSeasonId}/pvp-leaderboard/index`

Returns an index of PvP leaderboards for a PvP season in a given PvP region.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpRegionId}` | integer | yes | `1` | The ID of the PvP region. |
| `{pvpSeasonId}` | integer | yes | `1` | The ID of the PvP season. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Leaderboard**: `GET /data/wow/pvp-region/{pvpRegionId}/pvp-season/{pvpSeasonId}/pvp-leaderboard/{pvpBracket}`

Returns the PvP leaderboard of a specific PvP bracket for a PvP season in a given PvP region.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpRegionId}` | integer | yes | `1` | The ID of the PvP region. |
| `{pvpSeasonId}` | integer | yes | `1` | The ID of the PvP season. |
| `{pvpBracket}` | string | yes | `3v3` | The PvP bracket type. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Rewards Index**: `GET /data/wow/pvp-region/{pvpRegionId}/pvp-season/{pvpSeasonId}/pvp-reward/index`

Returns an index of PvP rewards for a PvP season in a given PvP region.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpRegionId}` | integer | yes | `1` | The ID of the PvP region. |
| `{pvpSeasonId}` | integer | yes | `1` | The ID of the PvP season. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Realm API

**Realms Index**: `GET /data/wow/realm/index`

Returns an index of realms.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Realm**: `GET /data/wow/realm/{realmSlug}`

Returns a single realm by slug or ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `westfall` | The slug of the realm. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Realm Search**: `GET /data/wow/search/realm`

Performs a search of realms. The fields below are examples only. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `timezone` | string |  | `America/New_York` | The timezone of the realm. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

## Region API

**Regions Index**: `GET /data/wow/region/index`

Returns an index of regions.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Region**: `GET /data/wow/region/{regionId}`

Returns a region by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{regionId}` | integer | yes | `41` | The ID of the region. |
| `namespace` | string | yes | `dynamic-classic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## WoW Token API

**WoW Token Index (CN)**: `GET /data/wow/token/index`

Returns the WoW Token index.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `namespace` | string | yes | `dynamic-classic-cn` | The namespace to use to locate this document. |
| `locale` | string |  | `zh_CN` | The locale to reflect in localized data. |

