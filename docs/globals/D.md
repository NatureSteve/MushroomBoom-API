# Global functions: D

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `debuglocals` | ✓ | ✓ | ✓ | ✓ | ✓ | `locals = debuglocals(level)` | [wiki](https://warcraft.wiki.gg/wiki/API_debuglocals) |
| `debugprofilestart` | ✓ | ✓ | ✓ | ✓ | ✓ | `debugprofilestart()` | [Blizzard docs](../api/FrameScript.md#debugprofilestart) |
| `debugprofilestop` | ✓ | ✓ | ✓ | ✓ | ✓ | `elapsedMilliseconds = debugprofilestop()` | [Blizzard docs](../api/FrameScript.md#debugprofilestop) |
| `debugstack` | ✓ | ✓ | ✓ | ✓ | ✓ | `description = debugstack(coroutine, start, count1, count2)` | [wiki](https://warcraft.wiki.gg/wiki/API_debugstack) |
| `DeclineArenaTeam` | · | · | ✓ | ✓ | ✓ | `DeclineArenaTeam()` | [Blizzard docs](../api/ArenaTeam.md#declinearenateam) |
| `DeclineChannelInvite` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeclineChannelInvite(channel)` | [wiki](https://warcraft.wiki.gg/wiki/API_DeclineChannelInvite) |
| `DeclineGroup` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeclineGroup()` | [wiki](https://warcraft.wiki.gg/wiki/API_DeclineGroup) |
| `DeclineGuild` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeclineGuild()` | [Blizzard docs](../api/PlayerScript.md#declineguild) |
| `DeclineName` | ✓ | ✓ | ✓ | ✓ | ✓ | `declinedNames = DeclineName(name, gender?, declensionSet, namePartType?)` | [Blizzard docs](../api/Localization.md#declinename) |
| `DeclineQuest` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeclineQuest()` | [wiki](https://warcraft.wiki.gg/wiki/API_DeclineQuest) |
| `DeclineResurrect` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeclineResurrect()` | [Blizzard docs](../api/PlayerScript.md#declineresurrect) |
| `DeclineSpellConfirmationPrompt` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeclineSpellConfirmationPrompt(spellID)` | [wiki](https://warcraft.wiki.gg/wiki/API_DeclineSpellConfirmationPrompt) |
| `DeleteCursorItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeleteCursorItem()` | [Blizzard docs](../api/GameCursor.md#deletecursoritem) |
| `DeleteGMTicket` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeleteGMTicket()` | [wiki](https://warcraft.wiki.gg/wiki/API_DeleteGMTicket) |
| `DeleteInboxItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeleteInboxItem(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_DeleteInboxItem) |
| `DeleteMacro` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeleteMacro(indexOrName)` | [wiki](https://warcraft.wiki.gg/wiki/API_DeleteMacro) |
| `DeleteRaidProfile` | ✓ | ✓ | ✓ | ✓ | ✓ | `DeleteRaidProfile(profile)` | [wiki](https://warcraft.wiki.gg/wiki/API_DeleteRaidProfile) |
| `DepositGuildBankMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `DepositGuildBankMoney(money)` | [wiki](https://warcraft.wiki.gg/wiki/API_DepositGuildBankMoney) |
| `DescendStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `DescendStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_DescendStop) |
| `DestroyTotem` | ✓ | ✓ | ✓ | ✓ | ✓ | `DestroyTotem(slot)` | [Blizzard docs](../api/Totem.md#destroytotem) |
| `DetectWowMouse` | ✓ | ✓ | ✓ | ✓ | ✓ | `DetectWowMouse()` | [wiki](https://warcraft.wiki.gg/wiki/API_DetectWowMouse) |
| `DisableSpellAutocast` | · | · | ✓ | ✓ | ✓ | `EnableSpellAutocast/DisableSpellAutocast(spellID/name) = C_Spell.SetSpellAutoCastEnabled(spellIdentifier, bool)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:81`) · [wiki](https://warcraft.wiki.gg/wiki/API_DisableSpellAutocast) |
| `DismissCompanion` | ✓ | ✓ | ✓ | ✓ | ✓ | `DismissCompanion(type)` | [wiki](https://warcraft.wiki.gg/wiki/API_DismissCompanion) |
| `Dismount` | ✓ | ✓ | ✓ | ✓ | ✓ | `Dismount()` | [Blizzard docs](../api/PlayerScript.md#dismount) |
| `DisplayChannelOwner` | ✓ | ✓ | ✓ | ✓ | ✓ | `DisplayChannelOwner(channelName)` | [wiki](https://warcraft.wiki.gg/wiki/API_DisplayChannelOwner) |
| `DoCraft` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_DoCraft) |
| `DoesCurrentLocaleSellExpansionLevels` | ✓ | ✓ | ✓ | ✓ | ✓ | `regionSellsExpansions = DoesCurrentLocaleSellExpansionLevels()` | [Blizzard docs](../api/Expansion.md#doescurrentlocalesellexpansionlevels) |
| `DoesSpellExist` | · | · | ✓ | ✓ | ✓ | `DoesSpellExist(spellID/name) = C_Spell.DoesSpellExist(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:99`) · [wiki](https://warcraft.wiki.gg/wiki/API_DoesSpellExist) |
| `DoesTemplateExist` | ✓ | ✓ | ✓ | ✓ | ✓ | `DoesTemplateExist(template)` | [wiki](https://warcraft.wiki.gg/wiki/API_DoesTemplateExist) |
| `DoMasterLootRoll` | ✓ | ✓ | · | · | · | `DoMasterLootRoll(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_DoMasterLootRoll) |
| `DoTradeSkill` | · | · | ✓ | ✓ | ✓ |  | none · [wiki](https://warcraft.wiki.gg/wiki/API_DoTradeSkill) |
| `DropCursorMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `DropCursorMoney()` | [Blizzard docs](../api/GameCursor.md#dropcursormoney) |
| `dropsecretaccess` | ✓ | ✓ | ✓ | ✓ | ✓ | `dropsecretaccess()` | [Blizzard docs](../api/FrameScript.md#dropsecretaccess) |
| `dumpobject` | ✓ | ✓ | ✓ | ✓ | ✓ | `result = dumpobject(value?)` | [Blizzard docs](../api/FrameScript.md#dumpobject) |
| `DungeonAppearsInRandomLFD` | ✓ | ✓ | ✓ | ✓ | ✓ | `DungeonAppearsInRandomLFD(dungeonID)` | [wiki](https://warcraft.wiki.gg/wiki/API_DungeonAppearsInRandomLFD) |
