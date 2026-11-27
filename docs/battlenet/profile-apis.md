# Retail Profile APIs (Battle.net web API)

Converted from a saved copy of Blizzard's developer portal page (saved 2026-11-27). Overview, hosts, namespaces and auth: [README.md](README.md). Example values are the defaults the portal's *Try It* form shows.


## Account Profile API

**Account Profile Summary**: `GET /profile/user/wow`

Returns a profile summary for an account. Because this endpoint provides data about the current logged-in user's World of Warcraft account, it requires an access token with the wow.profile scope acquired via the Authorization Code Flow.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Protected Character Profile Summary**: `GET /profile/user/wow/protected-character/{realmId}-{characterId}`

Returns a protected profile summary for a character. Because this endpoint provides data about the current logged-in user's World of Warcraft account, it requires an access token with the wow.profile scope acquired via the Authorization Code Flow.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmId}` | integer | yes | `1` | The ID of the character's realm. |
| `{characterId}` | integer | yes | `12345` | The ID of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Account Collections Index**: `GET /profile/user/wow/collections`

Returns an index of collection types for an account. Because this endpoint provides data about the current logged-in user's World of Warcraft account, it requires an access token with the wow.profile scope acquired via the Authorization Code Flow.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Account Decor Collection Summary**: `GET /profile/user/wow/collections/decor`

Returns a summary of the housing decor an account has collected. Because this endpoint provides data about the current logged-in user's World of Warcraft account, it requires an access token with the wow.profile scope acquired via the Authorization Code Flow.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Account Heirlooms Collection Summary**: `GET /profile/user/wow/collections/heirlooms`

Returns a summary of the heirlooms an account has obtained. Because this endpoint provides data about the current logged-in user's World of Warcraft account, it requires an access token with the wow.profile scope acquired via the Authorization Code Flow.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Account Mounts Collection Summary**: `GET /profile/user/wow/collections/mounts`

Returns a summary of the mounts an account has obtained. Because this endpoint provides data about the current logged-in user's World of Warcraft account, it requires an access token with the wow.profile scope acquired via the Authorization Code Flow.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Account Pets Collection Summary**: `GET /profile/user/wow/collections/pets`

Returns a summary of the battle pets an account has obtained. Because this endpoint provides data about the current logged-in user's World of Warcraft account, it requires an access token with the wow.profile scope acquired via the Authorization Code Flow.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Account Toys Collection Summary**: `GET /profile/user/wow/collections/toys`

Returns a summary of the toys an account has obtained. Because this endpoint provides data about the current logged-in user's World of Warcraft account, it requires an access token with the wow.profile scope acquired via the Authorization Code Flow.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Account Transmog Collection Summary**: `GET /profile/user/wow/collections/transmogs`

Returns a summary of the transmog unlocks an account has obtained. Because this endpoint provides data about the current logged-in user's World of Warcraft account, it requires an access token with the wow.profile scope acquired via the Authorization Code Flow.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Achievements API

**Character Achievements Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/achievements`

Returns a summary of the achievements a character has completed.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character Achievement Statistics**: `GET /profile/wow/character/{realmSlug}/{characterName}/achievements/statistics`

Returns a character's statistics as they pertain to achievements.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Appearance API

**Character Appearance Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/appearance`

Returns a summary of a character's appearance settings.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Collections API

**Character Collections Index**: `GET /profile/wow/character/{realmSlug}/{characterName}/collections`

Returns an index of collection types for a character.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character Decor Collection Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/collections/decor`

Returns a summary of the housing decor collection a character has obtained.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character Heirlooms Collection Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/collections/heirlooms`

Returns a summary of the heirlooms a character has obtained.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character Mounts Collection Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/collections/mounts`

Returns a summary of the mounts a character has obtained.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character Pets Collection Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/collections/pets`

Returns a summary of the battle pets a character has obtained.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character Toys Collection Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/collections/toys`

Returns a summary of the toys a character has obtained.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character Transmog Collection Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/collections/transmogs`

Returns a summary of the transmog unlocks a character has obtained.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Encounters API

**Character Encounters Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/encounters`

Returns a summary of a character's encounters.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character Dungeons**: `GET /profile/wow/character/{realmSlug}/{characterName}/encounters/dungeons`

Returns a summary of a character's completed dungeons.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character Raids**: `GET /profile/wow/character/{realmSlug}/{characterName}/encounters/raids`

Returns a summary of a character's completed raids.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Equipment API

**Character Equipment Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/equipment`

Returns a summary of the items equipped by a character.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character House API

**Character House Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/house/house-{houseNumber}`

Returns a summary of a house a character has built.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `{houseNumber}` | integer | yes | `1` | The number of the character's house. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Hunter Pets API

**Character Hunter Pets Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/hunter-pets`

If the character is a hunter, returns a summary of the character's hunter pets. Otherwise, returns an HTTP 404 Not Found error.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Media API

**Character Media Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/character-media`

Returns a summary of the media assets available for a character (such as an avatar render).

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Mythic Keystone Profile API

**Character Mythic Keystone Profile Index**: `GET /profile/wow/character/{realmSlug}/{characterName}/mythic-keystone-profile`

Returns the Mythic Keystone profile index for a character.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character Mythic Keystone Season Details**: `GET /profile/wow/character/{realmSlug}/{characterName}/mythic-keystone-profile/season/{seasonId}`

Returns the Mythic Keystone season details for a character. Returns a 404 Not Found for characters that have not yet completed a Mythic Keystone dungeon for the specified season.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `{seasonId}` | string | yes | `1` | The ID of the Mythic Keystone season. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Professions API

**Character Professions Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/professions`

Returns a summary of professions for a character.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Profile API

**Character Profile Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}`

Returns a profile summary for a character.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character Profile Status**: `GET /profile/wow/character/{realmSlug}/{characterName}/status`

Returns the status and a unique ID for a character. A client should delete information about a character from their application if any of the following conditions occur:an HTTP 404 Not Found error is returnedthe is_valid value is falsethe returned character ID doesn't match the previously recorded value for the characterThe following example illustrates how to use this endpoint:A client requests and stores information about a character, including its unique character ID and the timestamp of the request.After 30 days, the client makes a request to the status endpoint to verify if the character information is still valid.If character cannot be found, is not valid, or the characters IDs do not match, the client removes the information from their application.If the character is valid and the character IDs match, the client retains the data for another 30 days.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character PvP API

**Character PvP Bracket Statistics**: `GET /profile/wow/character/{realmSlug}/{characterName}/pvp-bracket/{pvpBracket}`

Returns the PvP bracket statistics for a character.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `{pvpBracket}` | string | yes | `3v3` | The PvP bracket type. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character PvP Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/pvp-summary`

Returns a PvP summary for a character.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Quests API

**Character Quests**: `GET /profile/wow/character/{realmSlug}/{characterName}/quests`

Returns a character's active quests as well as a link to the character's completed quests.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Character Completed Quests**: `GET /profile/wow/character/{realmSlug}/{characterName}/quests/completed`

Returns a list of quests that a character has completed.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Reputations API

**Character Reputations Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/reputations`

Returns a summary of a character's reputations.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Soulbinds API

**Character Soulbinds**: `GET /profile/wow/character/{realmSlug}/{characterName}/soulbinds`

Returns a character's soulbinds.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Specializations API

**Character Specializations Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/specializations`

Returns a summary of a character's specializations.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Statistics API

**Character Statistics Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/statistics`

Returns a statistics summary for a character.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Character Titles API

**Character Titles Summary**: `GET /profile/wow/character/{realmSlug}/{characterName}/titles`

Returns a summary of titles a character has obtained.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{characterName}` | string | yes | `charactername` | The lowercase name of the character. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

## Guild API

**Guild**: `GET /data/wow/guild/{realmSlug}/{nameSlug}`

Returns a single guild by its name and realm.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{nameSlug}` | string | yes | `guild-slug` | The slug of the guild. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Guild Activity**: `GET /data/wow/guild/{realmSlug}/{nameSlug}/activity`

Returns a single guild's activity by name and realm.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{nameSlug}` | string | yes | `guild-slug` | The slug of the guild. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Guild Achievements**: `GET /data/wow/guild/{realmSlug}/{nameSlug}/achievements`

Returns a single guild's achievements by name and realm.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{nameSlug}` | string | yes | `guild-slug` | The slug of the guild. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

**Guild Roster**: `GET /data/wow/guild/{realmSlug}/{nameSlug}/roster`

Returns a single guild's roster by its name and realm.

| Parameter | Type | Required | Example value | Description |
|---|---|---|---|---|
| `:region` | string | yes | `us` | The region of the data to retrieve. |
| `{realmSlug}` | string | yes | `tichondrius` | The slug of the realm. |
| `{nameSlug}` | string | yes | `guild-slug` | The slug of the guild. |
| `namespace` | string | yes | `profile-us` | The namespace to use to locate this document. |
| `locale` | string |  | `en_US` | The locale to reflect in localized data. |

