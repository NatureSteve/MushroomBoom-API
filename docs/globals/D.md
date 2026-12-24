# Global functions: D

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `debuglocals` | ✓ | ✓ | ✓ | ✓ | ✓ | `locals = debuglocals(level)` | [wiki](https://warcraft.wiki.gg/wiki/API_debuglocals) · [Wowpedia notes](../../docs/wowpedia/D.md#debuglocals) |
| `debugprofilestart` | ✓ | ✓ | ✓ | ✓ | ✓ | `debugprofilestart()` | [Blizzard docs](../api/FrameScript.md#debugprofilestart) |
| `debugprofilestop` | ✓ | ✓ | ✓ | ✓ | ✓ | `elapsedMilliseconds = debugprofilestop()` | [Blizzard docs](../api/FrameScript.md#debugprofilestop) |
| `debugstack` | ✓ | ✓ | ✓ | ✓ | ✓ | `description = debugstack(coroutine, start, count1, count2)` | [wiki](https://warcraft.wiki.gg/wiki/API_debugstack) · [Wowpedia notes](../../docs/wowpedia/D.md#debugstack) |
| `DeclineArenaTeam` | · | · | ✓ | ✓ | ✓ | `DeclineArenaTeam()` | [Blizzard docs](../api/ArenaTeam.md#declinearenateam) |
| `DeclineChannelInvite` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeclineChannelInvite(channel)` | [wiki](https://warcraft.wiki.gg/wiki/API_DeclineChannelInvite) · [Wowpedia notes](../../docs/wowpedia/D.md#declinechannelinvite) |
| `DeclineGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeclineGroup()` | [wiki](https://warcraft.wiki.gg/wiki/API_DeclineGroup) · [Wowpedia notes](../../docs/wowpedia/D.md#declinegroup) |
| `DeclineGuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeclineGuild()` | [Blizzard docs](../api/PlayerScript.md#declineguild) |
| `DeclineName` | ✓ | ✓ | ✓ | ✓ | ✓ | `declinedNames, ... = DeclineName(name, gender?, declensionSet, namePartType?)` | [Blizzard docs](../api/Localization.md#declinename) |
| `DeclineQuest` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeclineQuest()` | [wiki](https://warcraft.wiki.gg/wiki/API_DeclineQuest) · [Wowpedia notes](../../docs/wowpedia/D.md#declinequest) |
| `DeclineResurrect` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeclineResurrect()` | [Blizzard docs](../api/PlayerScript.md#declineresurrect) |
| `DeclineSpellConfirmationPrompt` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeclineSpellConfirmationPrompt(spellID)` | Forever client 1.60.1 (71346): `DeclineSpellConfirmationPrompt(spellID)` · [wiki](https://warcraft.wiki.gg/wiki/API_DeclineSpellConfirmationPrompt) · [Wowpedia notes](../../docs/wowpedia/D.md#declinespellconfirmationprompt) |
| `DeleteCursorItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeleteCursorItem()` | [Blizzard docs](../api/GameCursor.md#deletecursoritem) |
| `DeleteGMTicket` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeleteGMTicket()` | [wiki](https://warcraft.wiki.gg/wiki/API_DeleteGMTicket) |
| `DeleteInboxItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeleteInboxItem(index)` | Forever client 1.60.1 (71346): `DeleteInboxItem(index)` · [wiki](https://warcraft.wiki.gg/wiki/API_DeleteInboxItem) · [Wowpedia notes](../../docs/wowpedia/D.md#deleteinboxitem) |
| `DeleteMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeleteMacro(indexOrName)` | [wiki](https://warcraft.wiki.gg/wiki/API_DeleteMacro) · [Wowpedia notes](../../docs/wowpedia/D.md#deletemacro) |
| `DeleteRaidProfile` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeleteRaidProfile(profile)` | Forever client 1.60.1 (71346): `DeleteRaidProfile("profile")` · [wiki](https://warcraft.wiki.gg/wiki/API_DeleteRaidProfile) |
| `DepositGuildBankMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `DepositGuildBankMoney(money)` | Forever client 1.60.1 (71346): `DepositGuildBankMoney(money)` · [wiki](https://warcraft.wiki.gg/wiki/API_DepositGuildBankMoney) |
| `DescendStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `DescendStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_DescendStop) · [Wowpedia notes](../../docs/wowpedia/D.md#descendstop) |
| `DestroyTotem` | ✓ | ✓ | ✓ | ✓ | ✓ | `DestroyTotem(slot)` | [Blizzard docs](../api/Totem.md#destroytotem) |
| `DetectWowMouse` | ✓ | ✓ | ✓ | ✓ | ✓ | `DetectWowMouse()` | [wiki](https://warcraft.wiki.gg/wiki/API_DetectWowMouse) |
| `DisableSpellAutocast` | · | · | ✓ | ✓ | ✓ | `EnableSpellAutocast/DisableSpellAutocast(spellID/name) = C_Spell.SetSpellAutoCastEnabled(spellIdentifier, bool)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:81`) · [wiki](https://warcraft.wiki.gg/wiki/API_DisableSpellAutocast) |
| `DismissCompanion` | ✓ | ✓ | ✓ | ✓ | ✓ | `DismissCompanion(type)` | Forever client 1.60.1 (71346): `DismissCompanion(type)` · [wiki](https://warcraft.wiki.gg/wiki/API_DismissCompanion) · [Wowpedia notes](../../docs/wowpedia/D.md#dismisscompanion) |
| `Dismount` | ✓ | ✓ | ✓ | ✓ | ✓ | `Dismount()` | [Blizzard docs](../api/PlayerScript.md#dismount) |
| `DisplayChannelOwner` | ✓ | ✓ | ✓ | ✓ | ✓ | `DisplayChannelOwner(channelName)` | [wiki](https://warcraft.wiki.gg/wiki/API_DisplayChannelOwner) · [Wowpedia notes](../../docs/wowpedia/D.md#displaychannelowner) |
| `DoCraft` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_DoCraft) |
| `DoesCurrentLocaleSellExpansionLevels` | ✓ | ✓ | ✓ | ✓ | ✓ | `regionSellsExpansions = DoesCurrentLocaleSellExpansionLevels()` | [Blizzard docs](../api/Expansion.md#doescurrentlocalesellexpansionlevels) |
| `DoesSpellExist` | · | · | ✓ | ✓ | ✓ | `spellExists = DoesSpellExist(spellName)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/D.md#doesspellexist) |
| `DoesTemplateExist` | ✓ | ✓ | ✓ | ✓ | ✓ | `DoesTemplateExist(template)` | Forever client 1.60.1 (71346): `DoesTemplateExist("template")` · [wiki](https://warcraft.wiki.gg/wiki/API_DoesTemplateExist) |
| `DoMasterLootRoll` | ✓ | ✓ | · | · | · | `DoMasterLootRoll(slot)` | Forever client 1.60.1 (71346): `DoMasterLootRoll(slot)` · [wiki](https://warcraft.wiki.gg/wiki/API_DoMasterLootRoll) |
| `DoTradeSkill` | · | · | ✓ | ✓ | ✓ | `DoTradeSkill(index, repeat)` | Wowpedia · [Wowpedia notes](../../docs/wowpedia/D.md#dotradeskill) |
| `DropCursorMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `DropCursorMoney()` | [Blizzard docs](../api/GameCursor.md#dropcursormoney) |
| `dropsecretaccess` | ✓ | ✓ | ✓ | ✓ | ✓ | `dropsecretaccess()` | [Blizzard docs](../api/FrameScript.md#dropsecretaccess) |
| `dumpobject` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = dumpobject(value?)` | [Blizzard docs](../api/FrameScript.md#dumpobject) |
| `DungeonAppearsInRandomLFD` | ✓ | ✓ | ✓ | ✓ | ✓ | `DungeonAppearsInRandomLFD(dungeonID)` | Forever client 1.60.1 (71346): `DungeonAppearsInRandomLFD(dungeonID)` · [wiki](https://warcraft.wiki.gg/wiki/API_DungeonAppearsInRandomLFD) |
