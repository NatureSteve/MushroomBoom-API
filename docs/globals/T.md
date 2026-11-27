# Global functions: T

[All letters](INDEX.md)

| Function | Forever | Retail | Era | TBC | MoP | Signature | Source |
|---|---|---|---|---|---|---|---|
| `TakeInboxItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `TakeInboxItem(messageIndex, attachIndex)` | [wiki](https://warcraft.wiki.gg/wiki/API_TakeInboxItem) |
| `TakeInboxMoney` | ✓ | ✓ | ✓ | ✓ | ✓ | `TakeInboxMoney(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_TakeInboxMoney) |
| `TakeInboxTextItem` | ✓ | ✓ | ✓ | ✓ | ✓ | `TakeInboxTextItem(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_TakeInboxTextItem) |
| `TakeTaxiNode` | ✓ | ✓ | ✓ | ✓ | ✓ | `TakeTaxiNode(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_TakeTaxiNode) |
| `TargetDirectionEnemy` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetDirectionEnemy(facing, coneAngle?)` | [Blizzard docs](../api/TargetScript.md#targetdirectionenemy) |
| `TargetDirectionFinished` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetDirectionFinished()` | [Blizzard docs](../api/TargetScript.md#targetdirectionfinished) |
| `TargetDirectionFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetDirectionFriend(facing, coneAngle?)` | [Blizzard docs](../api/TargetScript.md#targetdirectionfriend) |
| `TargetLastEnemy` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetLastEnemy()` | [Blizzard docs](../api/TargetScript.md#targetlastenemy) |
| `TargetLastFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetLastFriend()` | [Blizzard docs](../api/TargetScript.md#targetlastfriend) |
| `TargetLastTarget` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetLastTarget()` | [Blizzard docs](../api/TargetScript.md#targetlasttarget) |
| `TargetNearest` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetNearest(reverse)` | [Blizzard docs](../api/TargetScript.md#targetnearest) |
| `TargetNearestEnemy` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetNearestEnemy(reverse)` | [Blizzard docs](../api/TargetScript.md#targetnearestenemy) |
| `TargetNearestEnemyPlayer` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetNearestEnemyPlayer(reverse)` | [Blizzard docs](../api/TargetScript.md#targetnearestenemyplayer) |
| `TargetNearestFriend` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetNearestFriend(reverse)` | [Blizzard docs](../api/TargetScript.md#targetnearestfriend) |
| `TargetNearestFriendPlayer` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetNearestFriendPlayer(reverse)` | [Blizzard docs](../api/TargetScript.md#targetnearestfriendplayer) |
| `TargetNearestPartyMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetNearestPartyMember(reverse)` | [Blizzard docs](../api/TargetScript.md#targetnearestpartymember) |
| `TargetNearestRaidMember` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetNearestRaidMember(reverse)` | [Blizzard docs](../api/TargetScript.md#targetnearestraidmember) |
| `TargetPriorityHighlightEnd` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetPriorityHighlightEnd()` | [Blizzard docs](../api/TargetScript.md#targetpriorityhighlightend) |
| `TargetPriorityHighlightStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetPriorityHighlightStart(useStartDelay)` | [Blizzard docs](../api/TargetScript.md#targetpriorityhighlightstart) |
| `TargetToggle` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetToggle()` | [Blizzard docs](../api/TargetScript.md#targettoggle) |
| `TargetTotem` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetTotem(slot)` | [Blizzard docs](../api/Totem.md#targettotem) |
| `TargetUnit` | ✓ | ✓ | ✓ | ✓ | ✓ | `TargetUnit(name, exactMatch)` | [Blizzard docs](../api/TargetScript.md#targetunit) |
| `TaxiGetDestX` | ✓ | ✓ | ✓ | ✓ | ✓ | `dX = TaxiGetDestX(destinationIndex?, routeIndex?)` | [wiki](https://warcraft.wiki.gg/wiki/API_TaxiGetDestX) |
| `TaxiGetDestY` | ✓ | ✓ | ✓ | ✓ | ✓ | `dY = TaxiGetDestY(destinationIndex?, routeIndex?)` | [wiki](https://warcraft.wiki.gg/wiki/API_TaxiGetDestY) |
| `TaxiGetNodeSlot` | ✓ | ✓ | ✓ | ✓ | ✓ | `TaxiGetNodeSlot()` | [wiki](https://warcraft.wiki.gg/wiki/API_TaxiGetNodeSlot) |
| `TaxiGetSrcX` | ✓ | ✓ | ✓ | ✓ | ✓ | `sX = TaxiGetSrcX(destinationIndex?, routeIndex?)` | [wiki](https://warcraft.wiki.gg/wiki/API_TaxiGetSrcX) |
| `TaxiGetSrcY` | ✓ | ✓ | ✓ | ✓ | ✓ | `sY = TaxiGetSrcY(destinationIndex?, routeIndex?)` | [wiki](https://warcraft.wiki.gg/wiki/API_TaxiGetSrcY) |
| `TaxiIsDirectFlight` | ✓ | ✓ | ✓ | ✓ | ✓ | `TaxiIsDirectFlight()` | [wiki](https://warcraft.wiki.gg/wiki/API_TaxiIsDirectFlight) |
| `TaxiNodeCost` | ✓ | ✓ | ✓ | ✓ | ✓ | `cost = TaxiNodeCost(slot)` | [wiki](https://warcraft.wiki.gg/wiki/API_TaxiNodeCost) |
| `TaxiNodeGetType` | ✓ | ✓ | ✓ | ✓ | ✓ | `type = TaxiNodeGetType(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_TaxiNodeGetType) |
| `TaxiNodeName` | ✓ | ✓ | ✓ | ✓ | ✓ | `name = TaxiNodeName(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_TaxiNodeName) |
| `TaxiNodePosition` | ✓ | ✓ | ✓ | ✓ | ✓ | `x, y = TaxiNodePosition(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_TaxiNodePosition) |
| `TaxiRequestEarlyLanding` | ✓ | ✓ | ✓ | ✓ | ✓ | `TaxiRequestEarlyLanding()` | [wiki](https://warcraft.wiki.gg/wiki/API_TaxiRequestEarlyLanding) |
| `TimeoutResurrect` | ✓ | ✓ | ✓ | ✓ | ✓ | `TimeoutResurrect()` | [Blizzard docs](../api/PlayerScript.md#timeoutresurrect) |
| `ToggleAutoRun` | ✓ | ✓ | ✓ | ✓ | ✓ | `ToggleAutoRun()` | [wiki](https://warcraft.wiki.gg/wiki/API_ToggleAutoRun) |
| `ToggleGlyphFilter` | · | · | · | · | ✓ | `ToggleGlyphFilter(filter);` | inferred from Blizzard UI (Era `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:76`) · [wiki](https://warcraft.wiki.gg/wiki/API_ToggleGlyphFilter) |
| `TogglePetAutocast` | ✓ | ✓ | ✓ | ✓ | ✓ | `TogglePetAutocast(index)` | [wiki](https://warcraft.wiki.gg/wiki/API_TogglePetAutocast) |
| `ToggleRun` | ✓ | ✓ | ✓ | ✓ | ✓ | `ToggleRun()` | [wiki](https://warcraft.wiki.gg/wiki/API_ToggleRun) |
| `ToggleSelfHighlight` | ✓ | ✓ | ✓ | ✓ | ✓ | `enabled = ToggleSelfHighlight()` | [Blizzard docs](../api/PlayerScript.md#toggleselfhighlight) |
| `ToggleSheath` | ✓ | ✓ | ✓ | ✓ | ✓ | `ToggleSheath()` | [Blizzard docs](../api/PlayerScript.md#togglesheath) |
| `ToggleSit` | ✓ | · | · | · | · | `ToggleSit()` | [Blizzard docs](../api/PlayerScript.md#togglesit) |
| `ToggleSpellAutocast` | · | · | ✓ | ✓ | ✓ | `ToggleSpellAutocast(spellID/name) = C_Spell.ToggleSpellAutoCast(spellIdentifier)` | inferred from Blizzard UI (Forever `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:77`) · [wiki](https://warcraft.wiki.gg/wiki/API_ToggleSpellAutocast) |
| `ToggleWindowed` | ✓ | ✓ | ✓ | ✓ | ✓ | `ToggleWindowed()` | [wiki](https://warcraft.wiki.gg/wiki/API_ToggleWindowed) |
| `TradeSkillOnlyShowMakeable` | · | · | ✓ | ✓ | ✓ | `TradeSkillOnlyShowMakeable(not GetOnlyShowMakeable());` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:141`) · [wiki](https://warcraft.wiki.gg/wiki/API_TradeSkillOnlyShowMakeable) |
| `TradeSkillOnlyShowSkillUps` | · | · | ✓ | ✓ | ✓ | `TradeSkillOnlyShowSkillUps(not GetOnlyShowSkillUps());` | inferred from Blizzard UI (Era `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:136`) · [wiki](https://warcraft.wiki.gg/wiki/API_TradeSkillOnlyShowSkillUps) |
| `TriggerTutorial` | ✓ | ✓ | ✓ | ✓ | ✓ | `TriggerTutorial(tutorial)` | [wiki](https://warcraft.wiki.gg/wiki/API_TriggerTutorial) |
| `TurnInArenaPetition` | · | · | ✓ | ✓ | ✓ | `TurnInArenaPetition(teamSize, bgColor.r, bgColor.g, bgColor.b, iconStyle, iconColor.r, iconColor.g, iconColor.b, borderStyle, borderColor.r, borderColor.g, borderColor.b);` | inferred from Blizzard UI (Era `Blizzard_UIPanels_Game/Classic/ArenaRegistrarFrame.lua:214`) · [wiki](https://warcraft.wiki.gg/wiki/API_TurnInArenaPetition) |
| `TurnInGuildCharter` | ✓ | ✓ | ✓ | ✓ | ✓ | `TurnInGuildCharter()` | [wiki](https://warcraft.wiki.gg/wiki/API_TurnInGuildCharter) |
| `TurnLeftStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `TurnLeftStart(startTime)` | [wiki](https://warcraft.wiki.gg/wiki/API_TurnLeftStart) |
| `TurnLeftStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `TurnLeftStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_TurnLeftStop) |
| `TurnOrActionStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `TurnOrActionStart()` | [wiki](https://warcraft.wiki.gg/wiki/API_TurnOrActionStart) |
| `TurnOrActionStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `TurnOrActionStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_TurnOrActionStop) |
| `TurnRightStart` | ✓ | ✓ | ✓ | ✓ | ✓ | `TurnRightStart(startTime)` | [wiki](https://warcraft.wiki.gg/wiki/API_TurnRightStart) |
| `TurnRightStop` | ✓ | ✓ | ✓ | ✓ | ✓ | `TurnRightStop()` | [wiki](https://warcraft.wiki.gg/wiki/API_TurnRightStop) |
