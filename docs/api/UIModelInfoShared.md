# UIModelInfoShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** UIModelInfoShared
- **Source file(s):** `UIModelInfoSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### ItemTryOnReason

Lua: `Enum.ItemTryOnReason`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `WrongRace` | 1 |
| `NotEquippable` | 2 |
| `DataPending` | 3 |

### ModelSceneSetting

Lua: `Enum.ModelSceneSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `AlignLightToOrbitDelta` | 1 |

### ModelSceneType

Lua: `Enum.ModelSceneType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `MountJournal` | 0 |
| `PetJournalCard` | 1 |
| `ShopCard` | 2 |
| `EncounterJournal` | 3 |
| `PetJournalLoadout` | 4 |
| `ArtifactTier2` | 5 |
| `ArtifactTier2ForgingScene` | 6 |
| `ArtifactTier2SlamEffect` | 7 |
| `CommentatorVictoryFanfare` | 8 |
| `ArtifactRelicTalentEffect` | 9 |
| `PvPWarModeOrb` | 10 |
| `PvPWarModeFire` | 11 |
| `PartyPose` | 12 |
| `AzeriteItemLevelUpToast` | 13 |
| `AzeritePowers` | 14 |
| `AzeriteRewardGlow` | 15 |
| `HeartOfAzeroth` | 16 |
| `WorldMapThreat` | 17 |
| `Soulbinds` | 18 |
| `JailersTowerAnimaGlow` | 19 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `MountJournal` | 0 |
| `PetJournalCard` | 1 |
| `ShopCard` | 2 |
| `EncounterJournal` | 3 |
| `PetJournalLoadout` | 4 |
| `ArtifactTier2` | 5 |
| `ArtifactTier2ForgingScene` | 6 |
| `ArtifactTier2SlamEffect` | 7 |
| `CommentatorVictoryFanfare` | 8 |
| `ArtifactRelicTalentEffect` | 9 |
| `PvPWarModeOrb` | 10 |
| `PvPWarModeFire` | 11 |
| `PartyPose` | 12 |
| `AzeriteItemLevelUpToast` | 13 |
| `AzeritePowers` | 14 |
| `AzeriteRewardGlow` | 15 |

### UIModelSceneActorFlag

Lua: `Enum.UIModelSceneActorFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Deprecated1` | 1 |
| `UseCenterForOriginX` | 2 |
| `UseCenterForOriginY` | 4 |
| `UseCenterForOriginZ` | 8 |

**In Retail:**

| Name | Value |
|---|---|
| `Deprecated1` | 1 |
| `UseCenterForOriginX` | 2 |
| `UseCenterForOriginY` | 4 |
| `UseCenterForOriginZ` | 8 |
| `AddDropShadowAtM2Feet` | 16 |
| `ShowFloatingProjectedTextures` | 32 |
