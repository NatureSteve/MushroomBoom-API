# Retail Game Data APIs (Battle.net web API)

Converted from a saved copy of Blizzard's developer portal page (saved 2026-11-27). Overview, hosts, namespaces and auth: [README.md](README.md). Example values are the defaults the portal's *Try It* form shows.


## Achievement API

**Achievements Index**: `GET /data/wow/achievement/index`

Returns an index of achievements.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Achievement**: `GET /data/wow/achievement/{achievementId}`

Returns an achievement by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{achievementId}` | integer | yes | `6` | The ID of the achievement. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Achievement Media**: `GET /data/wow/media/achievement/{achievementId}`

Returns media for an achievement by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{achievementId}` | integer | yes | `6` | The ID of the achievement. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Achievement Categories Index**: `GET /data/wow/achievement-category/index`

Returns an index of achievement categories.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Achievement Category**: `GET /data/wow/achievement-category/{achievementCategoryId}`

Returns an achievement category by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{achievementCategoryId}` | integer | yes | `81` | The ID of the achievement category. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Auction House API

**Auctions**: `GET /data/wow/connected-realm/{connectedRealmId}/auctions`

Returns all active auctions for a connected realm. See the Connected Realm API for information about retrieving a list of connected realm IDs. Auction house data updates at a set interval. The value was initially set at 1 hour; however, it might change over time without notice. Depending on the number of active auctions on the specified connected realm, the response from this endpoint may be rather large, sometimes exceeding 10 MB.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{connectedRealmId}` | integer | yes | `1146` | The ID of the connected realm. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Commodities**: `GET /data/wow/auctions/commodities`

Returns all active auctions for commodity items for the entire game region. Auction house data updates at a set interval. The value was initially set at 1 hour; however, it might change over time without notice. Depending on the number of active auctions on the specified connected realm, the response from this endpoint may be rather large, sometimes exceeding 10 MB.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Azerite Essence API

**Azerite Essences Index**: `GET /data/wow/azerite-essence/index`

Returns an index of azerite essences.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Azerite Essence**: `GET /data/wow/azerite-essence/{azeriteEssenceId}`

Returns an azerite essence by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{azeriteEssenceId}` | string | yes | `2` | The ID of the azerite essence. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Azerite Essence Search**: `GET /data/wow/search/azerite-essence`

Performs a search of azerite essences. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `allowed_specializations.id` | integer |  | `65` | The playable specialization ID that can use this essence. (example search field) |
| `orderby` | string |  | `name` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

**Azerite Essence Media**: `GET /data/wow/media/azerite-essence/{azeriteEssenceId}`

Returns media for an azerite essence by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{azeriteEssenceId}` | integer | yes | `2` | The ID of the azerite essence. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Connected Realm API

**Connected Realms Index**: `GET /data/wow/connected-realm/index`

Returns an index of connected realms.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Connected Realm**: `GET /data/wow/connected-realm/{connectedRealmId}`

Returns a connected realm by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{connectedRealmId}` | integer | yes | `11` | The ID of the connected realm. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Connected Realm Search**: `GET /data/wow/search/connected-realm`

Performs a search of connected realms. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `status.type` | string |  | `UP` | The status of the connected realm, UP or DOWN. (example search field) |
| `realms.timezone` | string |  | `America/New_York` | The timezone of the realm. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

## Covenant API

**Covenant Index**: `GET /data/wow/covenant/index`

Returns an index of covenants.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Covenant**: `GET /data/wow/covenant/{covenantId}`

Returns a covenant by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{covenantId}` | integer | yes | `1` | The ID of the covenant. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Covenant Media**: `GET /data/wow/media/covenant/{covenantId}`

Returns media for a covenant by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{covenantId}` | integer | yes | `1` | The ID of the covenant. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Soulbind Index**: `GET /data/wow/covenant/soulbind/index`

Returns an index of soulbinds.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Soulbind**: `GET /data/wow/covenant/soulbind/{soulbindId}`

Returns a soulbind by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{soulbindId}` | integer | yes | `1` | The ID of the soulbind. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Conduit Index**: `GET /data/wow/covenant/conduit/index`

Returns an index of conduits.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Conduit**: `GET /data/wow/covenant/conduit/{conduitId}`

Returns a conduit by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{conduitId}` | integer | yes | `1` | The ID of the conduit. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Creature API

**Creature**: `GET /data/wow/creature/{creatureId}`

Returns a creature by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{creatureId}` | integer | yes | `42722` | The ID of the creature. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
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
| `{creatureDisplayId}` | integer | yes | `30221` | The ID of the creature display. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Creature Families Index**: `GET /data/wow/creature-family/index`

Returns an index of creature families.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Creature Family**: `GET /data/wow/creature-family/{creatureFamilyId}`

Returns a creature family by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{creatureFamilyId}` | integer | yes | `1` | The ID of the creature family. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Creature Family Media**: `GET /data/wow/media/creature-family/{creatureFamilyId}`

Returns media for a creature family by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{creatureFamilyId}` | integer | yes | `1` | The ID of the creature family. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Creature Types Index**: `GET /data/wow/creature-type/index`

Returns an index of creature types.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Creature Type**: `GET /data/wow/creature-type/{creatureTypeId}`

Returns a creature type by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{creatureTypeId}` | integer | yes | `1` | The ID of the creature type. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Guild Crest API

**Guild Crest Components Index**: `GET /data/wow/guild-crest/index`

Returns an index of guild crest media.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Guild Crest Border Media**: `GET /data/wow/media/guild-crest/border/{borderId}`

Returns media for a guild crest border by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{borderId}` | integer | yes | `0` | The ID of the guild crest border. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Guild Crest Emblem Media**: `GET /data/wow/media/guild-crest/emblem/{emblemId}`

Returns media for a guild crest emblem by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{emblemId}` | integer | yes | `0` | The ID of the guild crest emblem. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Heirloom API

**Heirloom Index**: `GET /data/wow/heirloom/index`

Returns an index of heirlooms.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Heirloom**: `GET /data/wow/heirloom/{heirloomId}`

Returns an heirloom by id.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{heirloomId}` | integer | yes | `1` | The ID of the heirloom. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Housing Decor API

**Decor Index**: `GET /data/wow/decor/index`

Returns an index of decor.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Decor**: `GET /data/wow/decor/{decorId}`

Returns a decor by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{decorId}` | string | yes | `80` | The ID of the decor. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Decor Search**: `GET /data/wow/search/decor`

Performs a search of decor. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `name.en_US` | string |  | `Fireplace` | The name of the decor. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

**Fixture Index**: `GET /data/wow/fixture/index`

Returns an index of fixtures.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Fixture**: `GET /data/wow/fixture/{fixtureId}`

Returns a fixture by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{decorId}` | string | yes | `141` | The ID of the fixture. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Fixture Search**: `GET /data/wow/search/fixture`

Performs a search of fixtures. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `name.en_US` | string |  | `Roof` | The name of the decor. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

**Fixture Hook Index**: `GET /data/wow/fixture-hook/index`

Returns an index of fixture hooks.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Fixture Hook**: `GET /data/wow/fixture-hook/{fixtureHookId}`

Returns a fixture hook by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{fixtureHookId}` | string | yes | `2503` | The ID of the fixture hook. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Fixture Hook Search**: `GET /data/wow/search/fixture-hook`

Performs a search of fixture hooks. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

**Room Index**: `GET /data/wow/room/index`

Returns an index of rooms.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Room**: `GET /data/wow/room/{roomId}`

Returns a room by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{roomId}` | string | yes | `1` | The ID of the room. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Room Search**: `GET /data/wow/search/room`

Performs a search of rooms. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `name.en_US` | string |  | `Square` | The name of the room. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

## Item API

**Item**: `GET /data/wow/item/{itemId}`

Returns an item by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{itemId}` | string | yes | `19019` | The ID of the item. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Search**: `GET /data/wow/search/item`

Performs a search of items. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `name.en_US` | string |  | `Garrosh` | The name of the item. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

**Item Media**: `GET /data/wow/media/item/{itemId}`

Returns media for an item by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{itemId}` | integer | yes | `19019` | The ID of the item. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Classes Index**: `GET /data/wow/item-class/index`

Returns an index of item classes.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Class**: `GET /data/wow/item-class/{itemClassId}`

Returns an item class by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{itemClassId}` | string | yes | `0` | The ID of the item class. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Sets Index**: `GET /data/wow/item-set/index`

Returns an index of item sets.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Set**: `GET /data/wow/item-set/{itemSetId}`

Returns an item set by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{itemSetId}` | integer | yes | `1` | The ID of the item set. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Subclass**: `GET /data/wow/item-class/{itemClassId}/item-subclass/{itemSubclassId}`

Returns an item subclass by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{itemClassId}` | string | yes | `0` | The ID of the item class. |
| `{itemSubclassId}` | string | yes | `0` | The ID of the item subclass. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Item Appearance API

**Item Appearance**: `GET /data/wow/item-appearance/{appearanceId}`

Returns an item appearance by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{appearanceId}` | string | yes | `321` | The ID of the item appearance. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Appearance Search**: `GET /data/wow/search/item-appearance`

Performs a search of item appearances. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `slot.type` | string |  | `HEAD` | The slot type of the item appearance. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

**Item Appearance Sets Index**: `GET /data/wow/item-appearance/set/index`

Returns an index of item appearance sets.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Appearance Set**: `GET /data/wow/item-appearance/set/{appearanceSetId}`

Returns an item appearance set by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{appearanceSetId}` | integer | yes | `13` | The ID of the item appearance set. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Appearance Slot Index**: `GET /data/wow/item-appearance/slot/index`

Returns an index of item appearance slots.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Item Appearance Slot**: `GET /data/wow/item-appearance/slot/{slotType}`

Returns an item appearance slot slot type.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{slotType}` | string | yes | `HEAD` | The slot type of the item appearance slot. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Journal API

**Journal Expansions Index**: `GET /data/wow/journal-expansion/index`

Returns an index of journal expansions.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Journal Expansion**: `GET /data/wow/journal-expansion/{journalExpansionId}`

Returns a journal expansion by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{journalExpansionId}` | integer | yes | `68` | The ID of the journal expansion. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Journal Encounters Index**: `GET /data/wow/journal-encounter/index`

Returns an index of journal encounters.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Journal Encounter**: `GET /data/wow/journal-encounter/{journalEncounterId}`

Returns a journal encounter by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{journalEncounterId}` | integer | yes | `89` | The ID of the journal encounter. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Journal Encounter Search**: `GET /data/wow/search/journal-encounter`

Performs a search of journal encounters. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `instance.name.en_US` | string |  | `Deadmines` | The instance name where an encounter appears. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

**Journal Instances Index**: `GET /data/wow/journal-instance/index`

Returns an index of journal instances.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Journal Instance**: `GET /data/wow/journal-instance/{journalInstanceId}`

Returns a journal instance.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{journalInstanceId}` | integer | yes | `63` | The ID of the journal instance. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Journal Instance Media**: `GET /data/wow/media/journal-instance/{journalInstanceId}`

Returns media for a journal instance by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{journalInstanceId}` | integer | yes | `63` | The ID of the journal instance. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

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

## Modified Crafting API

**Modified Crafting Index**: `GET /data/wow/modified-crafting/index`

Returns the parent index for Modified Crafting.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Modified Crafting Category Index**: `GET /data/wow/modified-crafting/category/index`

Returns the index of Modified Crafting categories.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Modified Crafting Category**: `GET /data/wow/modified-crafting/category/{categoryId}`

Returns a Modified Crafting category by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{categoryId}` | integer | yes | `1` | The ID of the Modified Crafting category. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Modified Crafting Reagent Slot Type Index**: `GET /data/wow/modified-crafting/reagent-slot-type/index`

Returns the index of Modified Crafting reagent slot types.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Modified Crafting Reagent Slot Type**: `GET /data/wow/modified-crafting/reagent-slot-type/{slotTypeId}`

Returns a Modified Crafting reagent slot type by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{slotTypeId}` | integer | yes | `16` | The ID of the Modified Crafting reagent slot type. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Mount API

**Mounts Index**: `GET /data/wow/mount/index`

Returns an index of mounts.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Mount**: `GET /data/wow/mount/{mountId}`

Returns a mount by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{mountId}` | integer | yes | `6` | The ID of the mount. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Mount Search**: `GET /data/wow/search/mount`

Performs a search of mounts. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `name.en_US` | string |  | `Turtle` | The name of the mount. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

## Mythic Keystone Affix API

**Mythic Keystone Affixes Index**: `GET /data/wow/keystone-affix/index`

Returns an index of mythic keystone affixes.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Mythic Keystone Affix**: `GET /data/wow/keystone-affix/{keystoneAffixId}`

Returns a mythic keystone affix by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{keystoneAffixId}` | integer | yes | `1` | The ID of the mythic keystone affix. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Mythic Keystone Affix Media**: `GET /data/wow/media/keystone-affix/{keystoneAffixId}`

Returns media for a mythic keystone affix by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{keystoneAffixId}` | integer | yes | `1` | The ID of the mythic keystone affix. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Mythic Keystone Dungeon API

**Mythic Keystone Index**: `GET /data/wow/mythic-keystone/index`

Returns an index of links to other documents related to Mythic Keystone dungeons.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Mythic Keystone Dungeons Index**: `GET /data/wow/mythic-keystone/dungeon/index`

Returns an index of Mythic Keystone dungeons.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Mythic Keystone Dungeon**: `GET /data/wow/mythic-keystone/dungeon/{dungeonId}`

Returns a Mythic Keystone dungeon by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{dungeonId}` | integer | yes | `197` | The ID of the dungeon. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Mythic Keystone Periods Index**: `GET /data/wow/mythic-keystone/period/index`

Returns an index of Mythic Keystone periods.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Mythic Keystone Period**: `GET /data/wow/mythic-keystone/period/{periodId}`

Returns a Mythic Keystone period by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{periodId}` | integer | yes | `880` | The ID of the Mythic Keystone season period. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Mythic Keystone Seasons Index**: `GET /data/wow/mythic-keystone/season/index`

Returns an index of Mythic Keystone seasons.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Mythic Keystone Season**: `GET /data/wow/mythic-keystone/season/{seasonId}`

Returns a Mythic Keystone season by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{seasonId}` | integer | yes | `8` | The ID of the Mythic Keystone season. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Mythic Keystone Leaderboard API

**Mythic Keystone Leaderboards Index**: `GET /data/wow/connected-realm/{connectedRealmId}/mythic-leaderboard/index`

Returns an index of Mythic Keystone Leaderboard dungeon instances for a connected realm.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{connectedRealmId}` | integer | yes | `11` | The ID of the connected realm. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Mythic Keystone Leaderboard**: `GET /data/wow/connected-realm/{connectedRealmId}/mythic-leaderboard/{dungeonId}/period/{period}`

Returns a weekly Mythic Keystone Leaderboard by period.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{connectedRealmId}` | integer | yes | `11` | The ID of the connected realm. |
| `{dungeonId}` | integer | yes | `197` | The ID of the dungeon. |
| `{period}` | integer | yes | `641` | The unique identifier for the leaderboard period. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Mythic Raid Leaderboard API

**Mythic Raid Leaderboard**: `GET /data/wow/leaderboard/hall-of-fame/{raid}/{faction}`

Returns the leaderboard for a given raid and faction.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{raid}` | string | yes | `uldir` | The raid for a leaderboard. |
| `{faction}` | string | yes | `alliance` | Player faction (alliance or horde). |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Neighborhood API

**Neighborhood Map Index**: `GET /data/wow/neighborhood-map/index`

Returns an index of neighborhood maps.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Neighborhood Map**: `GET /data/wow/neighborhood-map/{neighborhoodMapId}`

Returns a neighborhood map by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{neighborhoodMapId}` | string | yes | `1` | The ID of the neighborhood map. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Neighborhood**: `GET /data/wow/neighborhood-map/{neighborhoodMapId}/neighborhood/{neighborhoodId}`

Returns a neighborhood by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{neighborhoodMapId}` | string | yes | `2` | The ID of the neighborhood map. |
| `{neighborhoodId}` | string | yes | `17902` | The ID of the neighborhood. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Pet API

**Pets Index**: `GET /data/wow/pet/index`

Returns an index of battle pets.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Pet**: `GET /data/wow/pet/{petId}`

Returns a battle pets by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{petId}` | integer | yes | `39` | The ID of the pet. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Pet Media**: `GET /data/wow/media/pet/{petId}`

Returns media for a battle pet by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{petId}` | integer | yes | `39` | The ID of the pet. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Pet Abilities Index**: `GET /data/wow/pet-ability/index`

Returns an index of pet abilities.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Pet Ability**: `GET /data/wow/pet-ability/{petAbilityId}`

Returns a pet ability by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{petAbilityId}` | integer | yes | `110` | The ID of the pet ability. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Pet Ability Media**: `GET /data/wow/media/pet-ability/{petAbilityId}`

Returns media for a pet ability by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{petAbilityId}` | integer | yes | `110` | The ID of the pet ability. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Playable Class API

**Playable Classes Index**: `GET /data/wow/playable-class/index`

Returns an index of playable classes.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Playable Class**: `GET /data/wow/playable-class/{classId}`

Returns a playable class by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{classId}` | integer | yes | `7` | The ID of the playable class. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Playable Class Media**: `GET /data/wow/media/playable-class/{playableClassId}`

Returns media for a playable class by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{playableClassId}` | integer | yes | `7` | The ID of the playable class. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Talent Slots**: `GET /data/wow/playable-class/{classId}/pvp-talent-slots`

Returns the PvP talent slots for a playable class by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{classId}` | integer | yes | `7` | The ID of the playable class. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Playable Race API

**Playable Races Index**: `GET /data/wow/playable-race/index`

Returns an index of playable races.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Playable Race**: `GET /data/wow/playable-race/{playableRaceId}`

Returns a playable race by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{playableRaceId}` | integer | yes | `2` | The ID of the playable race. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Playable Specialization API

**Playable Specializations Index**: `GET /data/wow/playable-specialization/index`

Returns an index of playable specializations.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Playable Specialization**: `GET /data/wow/playable-specialization/{specId}`

Returns a playable specialization by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{specId}` | integer | yes | `262` | The ID of the playable specialization. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Playable Specialization Media**: `GET /data/wow/media/playable-specialization/{specId}`

Returns media for a playable specialization by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{specId}` | integer | yes | `262` | The ID of the playable specialization. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Power Type API

**Power Types Index**: `GET /data/wow/power-type/index`

Returns an index of power types.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Power Type**: `GET /data/wow/power-type/{powerTypeId}`

Returns a power type by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{powerTypeId}` | integer | yes | `0` | The ID of the power type. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Profession API

**Professions Index**: `GET /data/wow/profession/index`

Returns an index of professions.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Profession**: `GET /data/wow/profession/{professionId}`

Returns a profession by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{professionId}` | integer | yes | `164` | The ID of the profession. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Profession Media**: `GET /data/wow/media/profession/{professionId}`

Returns media for a profession by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{professionId}` | integer | yes | `164` | The ID of the profession. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Profession Skill Tier**: `GET /data/wow/profession/{professionId}/skill-tier/{skillTierId}`

Returns a skill tier for a profession by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{professionId}` | integer | yes | `164` | The ID of the profession. |
| `{skillTierId}` | integer | yes | `2477` | The ID of the skill tier. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Recipe**: `GET /data/wow/recipe/{recipeId}`

Returns a recipe by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{recipeId}` | integer | yes | `1631` | The ID of the recipe. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Recipe Media**: `GET /data/wow/media/recipe/{recipeId}`

Returns media for a recipe by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{recipeId}` | integer | yes | `1631` | The ID of the recipe. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## PvP Season API

**PvP Seasons Index**: `GET /data/wow/pvp-season/index`

Returns an index of PvP seasons.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Season**: `GET /data/wow/pvp-season/{pvpSeasonId}`

Returns a PvP season by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpSeasonId}` | integer | yes | `33` | The ID of the PvP season. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Leaderboards Index**: `GET /data/wow/pvp-season/{pvpSeasonId}/pvp-leaderboard/index`

Returns an index of PvP leaderboards for a PvP season.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpSeasonId}` | integer | yes | `33` | The ID of the PvP season. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Leaderboard**: `GET /data/wow/pvp-season/{pvpSeasonId}/pvp-leaderboard/{pvpBracket}`

Returns the PvP leaderboard of a specific PvP bracket for a PvP season.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpSeasonId}` | integer | yes | `33` | The ID of the PvP season. |
| `{pvpBracket}` | string | yes | `3v3` | The PvP bracket type. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Rewards Index**: `GET /data/wow/pvp-season/{pvpSeasonId}/pvp-reward/index`

Returns an index of PvP rewards for a PvP season.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpSeasonId}` | integer | yes | `33` | The ID of the PvP season. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## PvP Tier API

**PvP Tiers Index**: `GET /data/wow/pvp-tier/index`

Returns an index of PvP tiers.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Tier**: `GET /data/wow/pvp-tier/{pvpTierId}`

Returns a PvP tier by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpTierId}` | integer | yes | `1` | The ID of the PvP tier. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Tier Media**: `GET /data/wow/media/pvp-tier/{pvpTierId}`

Returns media for a PvP tier by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpTierId}` | integer | yes | `1` | The ID of the PvP tier. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Quest API

**Quests Index**: `GET /data/wow/quest/index`

Returns the parent index for quests.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Quest**: `GET /data/wow/quest/{questId}`

Returns a quest by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{questId}` | integer | yes | `2` | The ID of the quest. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Quest Categories Index**: `GET /data/wow/quest/category/index`

Returns an index of quest categories (such as quests for a specific class, profession, or storyline).

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Quest Category**: `GET /data/wow/quest/category/{questCategoryId}`

Returns a quest category by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{questCategoryId}` | string | yes | `1` | The ID of the quest category. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Quest Areas Index**: `GET /data/wow/quest/area/index`

Returns an index of quest areas.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Quest Area**: `GET /data/wow/quest/area/{questAreaId}`

Returns a quest area by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{questAreaId}` | string | yes | `1` | The ID of the quest area. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Quest Types Index**: `GET /data/wow/quest/type/index`

Returns an index of quest types (such as PvP quests, raid quests, or account quests).

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Quest Type**: `GET /data/wow/quest/type/{questTypeId}`

Returns a quest type by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{questTypeId}` | string | yes | `1` | The ID of the quest type. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Realm API

**Realms Index**: `GET /data/wow/realm/index`

Returns an index of realms.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Realm**: `GET /data/wow/realm/{realmSlug}`

Returns a single realm by slug or ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Realm Search**: `GET /data/wow/search/realm`

Performs a search of realms. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `timezone` | string |  | `America/New_York` | The timezone of the realm. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

## Region API

**Regions Index**: `GET /data/wow/region/index`

Returns an index of regions.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Region**: `GET /data/wow/region/{regionId}`

Returns a region by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{regionId}` | integer | yes | `1` | The ID of the region. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Reputations API

**Reputation Factions Index**: `GET /data/wow/reputation-faction/index`

Returns an index of reputation factions.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Reputation Faction**: `GET /data/wow/reputation-faction/{reputationFactionId}`

Returns a single reputation faction by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{reputationFactionId}` | integer | yes | `21` | The ID of the reputation faction. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Reputation Tiers Index**: `GET /data/wow/reputation-tiers/index`

Returns an index of reputation tiers.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Reputation Tiers**: `GET /data/wow/reputation-tiers/{reputationTiersId}`

Returns a single set of reputation tiers by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{reputationTiersId}` | integer | yes | `2` | The ID of the set of reputation tiers. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Spell API

**Spell**: `GET /data/wow/spell/{spellId}`

Returns a spell by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{spellId}` | integer | yes | `196607` | The ID of the spell. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Spell Media**: `GET /data/wow/media/spell/{spellId}`

Returns media for a spell by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{spellId}` | integer | yes | `196607` | The ID of the spell. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Spell Search**: `GET /data/wow/search/spell`

Performs a search of spells. The fields below are provided for example. For more detail see the Search Guide.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `name.en_US` | string |  | `Holy Shield` | The name of the spell. (example search field) |
| `orderby` | string |  | `id` | The field to sort the result set by. |
| `_page` | integer |  | `1` | The result page number. |

## Talent API

**Talent Tree Index**: `GET /data/wow/talent-tree/index`

Returns an index of talent trees.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Talent Tree**: `GET /data/wow/talent-tree/{talentTreeId}/playable-specialization/{specId}`

Returns a talent tree by specialization ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{talentTreeId}` | integer | yes | `786` | The ID of the talent-tree. |
| `{specId}` | integer | yes | `262` | The ID of the playable-specialization. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Talent Tree Nodes**: `GET /data/wow/talent-tree/{talentTreeId}`

Returns all talent tree nodes as well as links to associated playable specializations given a talent tree id. This is useful to generate loadout export codes.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{talentTreeId}` | integer | yes | `786` | The ID of the talent-tree. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Talents Index**: `GET /data/wow/talent/index`

Returns an index of talents.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Talent**: `GET /data/wow/talent/{talentId}`

Returns a talent by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{talentId}` | integer | yes | `117163` | The ID of the talent. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Talents Index**: `GET /data/wow/pvp-talent/index`

Returns an index of PvP talents.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**PvP Talent**: `GET /data/wow/pvp-talent/{pvpTalentId}`

Returns a PvP talent by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{pvpTalentId}` | integer | yes | `40` | The ID of the PvP talent. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Tech Talent API

**Tech Talent Tree Index**: `GET /data/wow/tech-talent-tree/index`

Returns an index of tech talent trees.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Tech Talent Tree**: `GET /data/wow/tech-talent-tree/{techTalentTreeId}`

Returns a tech talent tree by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{techTalentTreeId}` | integer | yes | `275` | The ID of the tech talent tree. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Tech Talent Index**: `GET /data/wow/tech-talent/index`

Returns an index of tech talents.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Tech Talent**: `GET /data/wow/tech-talent/{techTalentId}`

Returns a tech talent by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{techTalentId}` | integer | yes | `863` | The ID of the tech talent. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Tech Talent Media**: `GET /data/wow/media/tech-talent/{techTalentId}`

Returns media for a tech talent by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{techTalentId}` | integer | yes | `863` | The ID of the tech talent. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Title API

**Titles Index**: `GET /data/wow/title/index`

Returns an index of titles.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Title**: `GET /data/wow/title/{titleId}`

Returns a title by ID.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{titleId}` | integer | yes | `1` | The ID of the title. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Toy API

**Toy Index**: `GET /data/wow/toy/index`

Returns an index of toys.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Toy**: `GET /data/wow/toy/{toyId}`

Returns a toy by id.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{toyId}` | integer | yes | `30` | The ID of the toy. |
| `namespace` | string | yes | `static-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## WoW Token API

**WoW Token Index (US, EU, KR, TW)**: `GET /data/wow/token/index`

Returns the WoW Token index.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `dynamic-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**WoW Token Index (CN)**: `GET /data/wow/token/index`

Returns the WoW Token index.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `namespace` | string | yes | `dynamic-cn` | The namespace to use to locate this document. |
| `locale` | string |  | `zh_CN` | The locale to reflect in localized data. |

