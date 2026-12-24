# Global functions: H

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `HandleAtlasMemberCommand` | ✓ | ✓ | ✓ | ✓ | ✓ | `HandleAtlasMemberCommand()` | Forever client 1.60.1 (71346): `HandleAtlasMemberCommand(atlas)` · [wiki](https://warcraft.wiki.gg/wiki/API_HandleAtlasMemberCommand) |
| `hasanysecretvalues` | ✓ | ✓ | ✓ | ✓ | ✓ | `isAnyValueSecret = hasanysecretvalues(values)` | [Blizzard docs](../api/FrameScript.md#hasanysecretvalues) |
| `HasAPEffectsSpellPower` | ✓ | ✓ | · | · | · | `result = HasAPEffectsSpellPower()` | [Blizzard docs](../api/PlayerScript.md#hasapeffectsspellpower) |
| `HasArtifactEquipped` | ✓ | ✓ | · | · | · | `HasArtifactEquipped()` | [wiki](https://warcraft.wiki.gg/wiki/API_HasArtifactEquipped) |
| `HasAttachedGlyph` | ✓ | ✓ | · | · | ✓ | `HasAttachedGlyph(spellID)` | Forever client 1.60.1 (71346): `HasAttachedGlyph(spellID)` · [wiki](https://warcraft.wiki.gg/wiki/API_HasAttachedGlyph) |
| `HasCompletedAnyAchievement` | ✓ | ✓ | ✓ | ✓ | ✓ | `HasCompletedAnyAchievement(achievementID)` | [wiki](https://warcraft.wiki.gg/wiki/API_HasCompletedAnyAchievement) |
| `HasDualWieldPenalty` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = HasDualWieldPenalty()` | [Blizzard docs](../api/PlayerScript.md#hasdualwieldpenalty) |
| `HasFilledPetition` | · | · | ✓ | ✓ | ✓ | `if ( HasFilledPetition() ) then` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/ArenaRegistrarFrame.lua:22`) · [wiki](https://warcraft.wiki.gg/wiki/API_HasFilledPetition) |
| `HasFullControl` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = HasFullControl()` | [Blizzard docs](../api/PlayerScript.md#hasfullcontrol) |
| `HasIgnoreDualWieldWeapon` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = HasIgnoreDualWieldWeapon()` | [Blizzard docs](../api/PlayerScript.md#hasignoredualwieldweapon) |
| `HasInboxItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `HasInboxItem()` | Forever client 1.60.1 (71346): `HasInboxItem(messageIndex, attachIndex)` · [wiki](https://warcraft.wiki.gg/wiki/API_HasInboxItem) |
| `HasInspectHonorData` | · | · | ✓ | ✓ | ✓ | `hasData = HasInspectHonorData()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/H.md#hasinspecthonordata) |
| `HasKey` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasKey = HasKey()` | [Blizzard docs](../api/PlayerScript.md#haskey) |
| `HasLFGRestrictions` | ✓ | ✓ | ✓ | ✓ | ✓ | `isRestricted = HasLFGRestrictions()` | [wiki](https://warcraft.wiki.gg/wiki/API_HasLFGRestrictions) · [Wowpedia notes](../../docs/wowpedia/H.md#haslfgrestrictions) |
| `HasLoadedCUFProfiles` | ✓ | ✓ | ✓ | ✓ | ✓ | `HasLoadedCUFProfiles()` | [wiki](https://warcraft.wiki.gg/wiki/API_HasLoadedCUFProfiles) |
| `HasLootSpecializations` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasLootSpecializations = HasLootSpecializations()` | [Blizzard docs](../api/SpecializationShared.md#haslootspecializations) |
| `HasNewMail` | ✓ | ✓ | ✓ | ✓ | ✓ | `HasNewMail()` | [wiki](https://warcraft.wiki.gg/wiki/API_HasNewMail) |
| `HasNoReleaseAura` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasCannotReleaseEffect, longestDuration, hasUntilCancelledDuration = HasNoReleaseAura()` | [Blizzard docs](../api/PlayerScript.md#hasnoreleaseaura) |
| `HasPendingGlyphCast` | ✓ | ✓ | · | · | ✓ | `HasPendingGlyphCast()` | [wiki](https://warcraft.wiki.gg/wiki/API_HasPendingGlyphCast) |
| `HasPetSpells` | · | · | ✓ | ✓ | ✓ | `hasPetSpells, petToken = HasPetSpells()` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/H.md#haspetspells) |
| `HasPetUI` | ✓ | ✓ | ✓ | ✓ | ✓ | `hasUI, isHunterPet = HasPetUI()` | [wiki](https://warcraft.wiki.gg/wiki/API_HasPetUI) · [Wowpedia notes](../../docs/wowpedia/H.md#haspetui) |
| `HasSendMailItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `HasSendMailItem(index)` | Forever client 1.60.1 (71346): `HasSendMailItem(sendMailIndex)` · [wiki](https://warcraft.wiki.gg/wiki/API_HasSendMailItem) |
| `HasSPEffectsAttackPower` | ✓ | ✓ | · | · | · | `result = HasSPEffectsAttackPower()` | [Blizzard docs](../api/PlayerScript.md#hasspeffectsattackpower) |
| `HasWandEquipped` | ✓ | ✓ | ✓ | ✓ | ✓ | `wandEquipped = HasWandEquipped()` | [wiki](https://warcraft.wiki.gg/wiki/API_HasWandEquipped) · [Wowpedia notes](../../docs/wowpedia/H.md#haswandequipped) |
| `HaveQuestData` | ✓ | ✓ | ✓ | ✓ | ✓ | `HaveQuestData(questID)` | [wiki](https://warcraft.wiki.gg/wiki/API_HaveQuestData) |
| `HaveQuestRewardData` | ✓ | ✓ | ✓ | ✓ | ✓ | `HaveQuestRewardData(questID)` | Forever client 1.60.1 (71346): `HaveQuestRewardData(questID)` · [wiki](https://warcraft.wiki.gg/wiki/API_HaveQuestRewardData) |
| `HearthAndResurrectFromArea` | ✓ | ✓ | ✓ | ✓ | ✓ | `HearthAndResurrectFromArea()` | [wiki](https://warcraft.wiki.gg/wiki/API_HearthAndResurrectFromArea) |
| `HideRepairCursor` | ✓ | ✓ | ✓ | ✓ | ✓ | `HideRepairCursor()` | [wiki](https://warcraft.wiki.gg/wiki/API_HideRepairCursor) · [Wowpedia notes](../../docs/wowpedia/H.md#hiderepaircursor) |
| `HonorSystemEnabled` | · | · | ✓ | ✓ | ✓ | `if ( tab == "HonorFrame" and not HonorSystemEnabled() and not HonorFrame:IsVisible() ) then` | inferred from Blizzard UI (Era `Blizzard_CharacterFrame/Vanilla/CharacterFrame.lua:11`) · [wiki](https://warcraft.wiki.gg/wiki/API_HonorSystemEnabled) |
| `hooksecurefunc` | ✓ | ✓ | ✓ | ✓ | ✓ | `hooksecurefunc(tbl, name, hook)` | Forever client 1.60.1 (71346): `hooksecurefunc([table,] "function", hookfunc)` · [wiki](https://warcraft.wiki.gg/wiki/API_hooksecurefunc) · [Wowpedia notes](../../docs/wowpedia/H.md#hooksecurefunc) |
