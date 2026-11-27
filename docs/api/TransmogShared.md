# TransmogShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** TransmogShared
- **Source file(s):** `TransmogSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### TransmogCollectionType

Lua: `Enum.TransmogCollectionType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Head` | 1 |
| `Shoulder` | 2 |
| `Back` | 3 |
| `Chest` | 4 |
| `Shirt` | 5 |
| `Tabard` | 6 |
| `Wrist` | 7 |
| `Hands` | 8 |
| `Waist` | 9 |
| `Legs` | 10 |
| `Feet` | 11 |
| `Wand` | 12 |
| `OneHAxe` | 13 |
| `OneHSword` | 14 |
| `OneHMace` | 15 |
| `Dagger` | 16 |
| `Fist` | 17 |
| `Shield` | 18 |
| `Holdable` | 19 |
| `TwoHAxe` | 20 |
| `TwoHSword` | 21 |
| `TwoHMace` | 22 |
| `Staff` | 23 |
| `Polearm` | 24 |
| `Bow` | 25 |
| `Gun` | 26 |
| `Crossbow` | 27 |
| `Warglaives` | 28 |
| `Paired` | 29 |

### TransmogIllusionFlags

Lua: `Enum.TransmogIllusionFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `HideUntilCollected` | 1 |
| `PlayerConditionGrantsOnLogin` | 2 |
| `AllowedRangedShieldsHoldables` | 4 |
| `HiddenIllusion` | 8 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `HideUntilCollected` | 1 |
| `PlayerConditionGrantsOnLogin` | 2 |
| `AllowedRangedShieldsHoldables` | 4 |

### TransmogModification

Lua: `Enum.TransmogModification`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Main` | 0 |
| `Secondary` | 1 |

### TransmogSearchType

Lua: `Enum.TransmogSearchType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Items` | 1 |
| `BaseSets` | 2 |
| `UsableSets` | 3 |

### TransmogSource

Lua: `Enum.TransmogSource`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `JournalEncounter` | 1 |
| `Quest` | 2 |
| `Vendor` | 3 |
| `WorldDrop` | 4 |
| `HiddenUntilCollected` | 5 |
| `CantCollect` | 6 |
| `Achievement` | 7 |
| `Profession` | 8 |
| `NotValidForTransmog` | 9 |
| `TradingPost` | 10 |

### TransmogType

Lua: `Enum.TransmogType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Appearance` | 0 |
| `Illusion` | 1 |

### TransmogUseErrorType

Lua: `Enum.TransmogUseErrorType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `PlayerCondition` | 1 |
| `Skill` | 2 |
| `Ability` | 3 |
| `Reputation` | 4 |
| `Holiday` | 5 |
| `HotRecheckFailed` | 6 |
| `Class` | 7 |
| `Race` | 8 |
| `Faction` | 9 |
| `ItemProficiency` | 10 |
