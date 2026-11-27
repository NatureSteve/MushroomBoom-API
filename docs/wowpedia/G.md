# Wowpedia notes: G

[All letters](INDEX.md) · Source: Wowpedia, CC BY-SA 3.0

## GetAbandonQuestItems

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Needs summary.

```lua
itemIDs = C_QuestLog.GetAbandonQuestItems()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1189`):

```lua
local items = GetAbandonQuestItems();
```

**Returns**

- **itemIDs**: `number[]`

**Patch changes**

Patch 9.0.1: Added.

## GetAbandonQuestName

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns the name of a quest that will be abandoned if `AbandonQuest` is called.

```lua
questName = GetAbandonQuestName()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:697`):

```lua
if ( GetAbandonQuestName() and CanAbandonQuest(questID)) then
```

**Returns**

- **questName**: `string` - Name of the quest that will be abandoned.

**Details**

- The FrameXML-provided quest log calls `SetAbandonQuest` whenever a quest entry is selected, so this function will usually return the name of the currently selected quest.

## GetAchievementCategory

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the category number the requested achievement belongs to.

```lua
categoryID = GetAchievementCategory(achievementID)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:1807`):

```lua
local category = GetAchievementCategory(id);
```

**Arguments**

- **achievementID**: `number` - ID of the achievement to retrieve information for.

**Returns**

- **categoryID**: `number` - ID of the achievement's category.

**Patch changes**

Patch 3.0.2: Added.

## GetAchievementComparisonInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns information about the comparison unit's achievements.

```lua
completed, month, day, year = GetAchievementComparisonInfo(achievementID)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:2104`):

```lua
local friendCompleted, friendMonth, friendDay, friendYear = GetAchievementComparisonInfo(id);
```

**Arguments**

- **achievementID**: `number` - ID of the achievement to retrieve information for.

**Returns**

- **completed**: `boolean` - Returns true/false depending on whether the unit has completed the achievement or not.
- **month**: `number` - Month in which the unit has completed the achievement. Returns nil if completed is false.
- **day**: `number` - Day of the month in which the unit has completed the achievement. Returns nil if completed is false.
- **year**: `number` - Year (two digits, 21st century is assumed) in which the unit has completed the achievement. Returns nil if completed is false.

**Details**

- Only accurate after the after SetAchievementComparisonUnit is called and the INSPECT_ACHIEVEMENT_READY event has fired.
- Inaccurate after ClearAchievementComparisonUnit has been called.

**Patch changes**

Patch 3.0.2: Added.

## GetAchievementCriteriaInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for the specified achievement criteria.

```lua
= GetAchievementCriteriaInfo(achievementID, criteriaIndex [, countHidden])
= GetAchievementCriteriaInfoByID(achievementID, criteriaID)
```

Blizzard UI call (Forever, `Blizzard_ObjectiveTracker/Blizzard_AchievementObjectiveTracker.lua:130`):

```lua
local criteriaString, criteriaType, criteriaCompleted, quantity, totalQuantity, name, flags, assetID, quantityString, criteriaID, eligible, duration, elapsed = GetAchievementCriteriaInfo(achievementID, criteriaIndex);
```

**Returns**

- **1. criteriaString**: `string` - The name of the criteria.
- **2. criteriaType**: `number` - Criteria type; specifies the meaning of the assetID.
- **3. completed**: `boolean` - True if you've completed this criteria; false otherwise.
- **4. quantity**: `number` - Quantity requirement imposed by some `criteriaType`.
- **5. reqQuantity**: `number` - The required quantity for the criteria. Used mostly in achievements with progress bars. Usually 0.
- **6. charName**: `string` - The name of the character that completed this achievement.
- **7. flags**: `number` - Some flags. Currently unknown purpose.
- **8. assetID**: `number` - Criteria data whose meaning depends on the type.
- **9. quantityString**: `string` - The string used to display the current quantity. Usually the string form of the quantity return.
- **10. criteriaID**: `number` - Unique criteria ID.
- **11. eligible**: `boolean` - True if the criteria is eligible to be completed; false otherwise. Used to determine whether to show the criteria line in the objectives tracker in red or not.
- **12. duration**: `number`
- **13. elapsed**: `number`

**Values**

See [Criteria.db2](https://wow.tools/dbc/?dbc=criteria)

|  |  |  |
|---|---|---|
| + Achievement Criteria Info |  |  |
| Value | Description | Corresponding AssetID |
| <center>0</center> | Monster kill | Monster ID |
| <center>1</center> | Winning PvP objectives in a thorough manner (holding all bases, controlling all flags) |  |
| <center>5</center> | Reaching a player level | Player level |
| <center>7</center> | Weapon skill | probably a skill ID of some sort |
| <center>8</center> | Another achievement | Achievement ID |
| <center>9</center> | Completing quests globally |  |
| <center>10</center> | Completing a daily quest every day |  |
| <center>11</center> | Completing quests in specific areas |  |
| <center>12</center> | Collecting currency | Currency ID |
| <center>14</center> | Completing daily quests |  |
| <center>16</center> | Dying in specific locations | Location |
| <center>20</center> | Defeating a boss encounter | NPC ID |
| <center>27</center> | Completing a quest | Quest ID |
| <center>28</center> | Getting a spell cast on you | Spell ID |
| <center>29</center> | Casting a spell (often crafting) | Spell ID |
| <center>30</center> | PvP objectives (flags, assaulting, defending) |  |
| <center>31</center> | PvP kills in battleground PvP locations |  |
| <center>32</center> | Winning ranked arena matches in specific locations | (probably a location ID) |
| <center>34</center> | Squashling (owning a specific pet?) | Spell ID |
| <center>35</center> | PvP kills while under the influence of something |  |
| <center>36</center> | Acquiring items (soulbound) | Item ID |
| <center>37</center> | Winning arenas |  |
| <center>38</center> | Highest-reached arena team rating | Team size |
| <center>39</center> | Achieving arena team rating | Team size |
| <center>41</center> | Eating or drinking a specific item | Item ID |
| <center>42</center> | Fishing things up | Item ID |
| <center>43</center> | Exploration | (location ID?) |
| <center>44</center> | Reaching a PvP rank (old PvP system) | Rank |
| <center>45</center> | Purchasing 7 bank slots |  |
| <center>46</center> | Exalted rep | Faction ID |
| <center>47</center> | 5 reputations to exalted |  |
| <center>49</center> | Equipping items | Slot ID (quality is presumably encoded into flags) |
| <center>52</center> | Killing specific classes of player |  |
| <center>53</center> | Kill-a-given-race | (Race ID?) |
| <center>54</center> | Using emotes on targets | (likely the emote ID) |
| <center>55</center> | Healing |  |
| <center>56</center> | Being a wrecking ball in Alterac Valley |  |
| <center>57</center> | Having items (tabards and legendaries) | Item ID |
| <center>59</center> | Getting gold from vendors |  |
| <center>62</center> | Getting gold from quest rewards |  |
| <center>67</center> | Looting gold |  |
| <center>68</center> | Reading books | Object ID |
| <center>70</center> | Killing players in world PvP locations |  |
| <center>72</center> | Fishing things from schools or wreckage | Object ID |
| <center>73</center> | Killing Mal'Ganis on Heroic. Why? Who can say. |  |
| <center>74</center> | Earning a title (for guild achievements) |  |
| <center>75</center> | Obtaining mounts |  |
| <center>96</center> | Obtaining battle pets | NPC ID of the pet |
| <center>109</center> | Fishing, either in general or in specific locations |  |
| <center>110</center> | Casting spells on specific target | Spell ID |
| <center>112</center> | Learning cooking recipes |  |
| <center>113</center> | Honorable kills |  |
| <center>124</center> | Spending guild gold on repairs |  |
| <center>125</center> | Reaching a guild level |  |
| <center>126</center> | Crafting items as a guild |  |
| <center>127</center> | Fishing as a guild |  |
| <center>128</center> | Purchasing guild bank tabs |  |
| <center>129</center> | Guild achievement points |  |
| <center>130</center> | Winning rated battlegrounds |  |
| <center>132</center> | Reaching rated battleground rating |  |
| <center>133</center> | Purchasing a guild crest |  |

**Patch changes**

Patch 5.0.4: Added `GetAchievementCriteriaInfoByID()`
Patch 3.0.2: Added `GetAchievementCriteriaInfo()`

## GetAchievementCriteriaInfoByID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for the specified achievement criteria.

```lua
= GetAchievementCriteriaInfo(achievementID, criteriaIndex [, countHidden])
= GetAchievementCriteriaInfoByID(achievementID, criteriaID)
```

**Returns**

- **1. criteriaString**: `string` - The name of the criteria.
- **2. criteriaType**: `number` - Criteria type; specifies the meaning of the assetID.
- **3. completed**: `boolean` - True if you've completed this criteria; false otherwise.
- **4. quantity**: `number` - Quantity requirement imposed by some `criteriaType`.
- **5. reqQuantity**: `number` - The required quantity for the criteria. Used mostly in achievements with progress bars. Usually 0.
- **6. charName**: `string` - The name of the character that completed this achievement.
- **7. flags**: `number` - Some flags. Currently unknown purpose.
- **8. assetID**: `number` - Criteria data whose meaning depends on the type.
- **9. quantityString**: `string` - The string used to display the current quantity. Usually the string form of the quantity return.
- **10. criteriaID**: `number` - Unique criteria ID.
- **11. eligible**: `boolean` - True if the criteria is eligible to be completed; false otherwise. Used to determine whether to show the criteria line in the objectives tracker in red or not.
- **12. duration**: `number`
- **13. elapsed**: `number`

**Values**

See [Criteria.db2](https://wow.tools/dbc/?dbc=criteria)

|  |  |  |
|---|---|---|
| + Achievement Criteria Info |  |  |
| Value | Description | Corresponding AssetID |
| <center>0</center> | Monster kill | Monster ID |
| <center>1</center> | Winning PvP objectives in a thorough manner (holding all bases, controlling all flags) |  |
| <center>5</center> | Reaching a player level | Player level |
| <center>7</center> | Weapon skill | probably a skill ID of some sort |
| <center>8</center> | Another achievement | Achievement ID |
| <center>9</center> | Completing quests globally |  |
| <center>10</center> | Completing a daily quest every day |  |
| <center>11</center> | Completing quests in specific areas |  |
| <center>12</center> | Collecting currency | Currency ID |
| <center>14</center> | Completing daily quests |  |
| <center>16</center> | Dying in specific locations | Location |
| <center>20</center> | Defeating a boss encounter | NPC ID |
| <center>27</center> | Completing a quest | Quest ID |
| <center>28</center> | Getting a spell cast on you | Spell ID |
| <center>29</center> | Casting a spell (often crafting) | Spell ID |
| <center>30</center> | PvP objectives (flags, assaulting, defending) |  |
| <center>31</center> | PvP kills in battleground PvP locations |  |
| <center>32</center> | Winning ranked arena matches in specific locations | (probably a location ID) |
| <center>34</center> | Squashling (owning a specific pet?) | Spell ID |
| <center>35</center> | PvP kills while under the influence of something |  |
| <center>36</center> | Acquiring items (soulbound) | Item ID |
| <center>37</center> | Winning arenas |  |
| <center>38</center> | Highest-reached arena team rating | Team size |
| <center>39</center> | Achieving arena team rating | Team size |
| <center>41</center> | Eating or drinking a specific item | Item ID |
| <center>42</center> | Fishing things up | Item ID |
| <center>43</center> | Exploration | (location ID?) |
| <center>44</center> | Reaching a PvP rank (old PvP system) | Rank |
| <center>45</center> | Purchasing 7 bank slots |  |
| <center>46</center> | Exalted rep | Faction ID |
| <center>47</center> | 5 reputations to exalted |  |
| <center>49</center> | Equipping items | Slot ID (quality is presumably encoded into flags) |
| <center>52</center> | Killing specific classes of player |  |
| <center>53</center> | Kill-a-given-race | (Race ID?) |
| <center>54</center> | Using emotes on targets | (likely the emote ID) |
| <center>55</center> | Healing |  |
| <center>56</center> | Being a wrecking ball in Alterac Valley |  |
| <center>57</center> | Having items (tabards and legendaries) | Item ID |
| <center>59</center> | Getting gold from vendors |  |
| <center>62</center> | Getting gold from quest rewards |  |
| <center>67</center> | Looting gold |  |
| <center>68</center> | Reading books | Object ID |
| <center>70</center> | Killing players in world PvP locations |  |
| <center>72</center> | Fishing things from schools or wreckage | Object ID |
| <center>73</center> | Killing Mal'Ganis on Heroic. Why? Who can say. |  |
| <center>74</center> | Earning a title (for guild achievements) |  |
| <center>75</center> | Obtaining mounts |  |
| <center>96</center> | Obtaining battle pets | NPC ID of the pet |
| <center>109</center> | Fishing, either in general or in specific locations |  |
| <center>110</center> | Casting spells on specific target | Spell ID |
| <center>112</center> | Learning cooking recipes |  |
| <center>113</center> | Honorable kills |  |
| <center>124</center> | Spending guild gold on repairs |  |
| <center>125</center> | Reaching a guild level |  |
| <center>126</center> | Crafting items as a guild |  |
| <center>127</center> | Fishing as a guild |  |
| <center>128</center> | Purchasing guild bank tabs |  |
| <center>129</center> | Guild achievement points |  |
| <center>130</center> | Winning rated battlegrounds |  |
| <center>132</center> | Reaching rated battleground rating |  |
| <center>133</center> | Purchasing a guild crest |  |

**Patch changes**

Patch 5.0.4: Added `GetAchievementCriteriaInfoByID()`
Patch 3.0.2: Added `GetAchievementCriteriaInfo()`

## GetAchievementInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for an achievement.

```lua
= GetAchievementInfo(achievementID)
= GetAchievementInfo(categoryID, index)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:955`):

```lua
local id, name, points, completed, month, day, year, description, flags, icon, rewardText, isGuild, wasEarnedByMe, earnedBy = GetAchievementInfo(category, achievement);
```

**Arguments**

- **achievementID**: `number` - ID of the achievement to retrieve information for.
----
- **categoryID**: `number` - Achievement category ID.
- **index**: `number` - An offset into the achievement category, between 1 and `GetCategoryNumAchievements`(categoryID)

**Returns**

| Index | Param | Type | Description |
|---|---|---|---|
| 1 | id | `number` | Achievement ID. |
| 2 | name | `string` | The Name of the Achievement. |
| 3 | points | `number` | Points awarded for completing this achievement. |
| 4 | completed | `boolean` | Returns true/false depending if you've completed this achievement on any character. |
| 5 | month | `number` | Month this was completed. Returns nil if Completed is false. |
| 6 | day | `number` | Day this was completed. Returns nil if Completed is false. |
| 7 | year | `number` | Year this was completed. Returns nil if Completed is false. Returns number of years since 2000. |
| 8 | description | `string` | The Description of the Achievement. |
| 9 | flags | `number` | A bitfield that indicates achievement properties: |
| 10 | icon | `number` | The fileID of the icon used for this achievement |
| 11 | rewardText | `string` | Text describing the reward you get for completing this achievement. |
| 12 | isGuild | `boolean` | Returns true/false depending if this is a guild achievement. |
| 13 | wasEarnedByMe | `boolean` | Returns true/false depending if you've completed this achievement on this character. |
| 14 | earnedBy | `string` | Your character name if you've completed this achievement, or the name of the first character to complete this achievement. |
| 15 | isStatistic | `bool` | Returns true/false depending if this is a statistic. |

**Patch changes**

Patch 7.3.0: Tenth return value (the icon) changed from a string texture path to a fileID.
Patch 3.0.2: Added.

## GetAchievementLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns an achievement link.

```lua
achievementLink = GetAchievementLink(AchievementID)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:896`):

```lua
local achievementLink = GetAchievementLink(self.id);
```

**Arguments**

- **achievementID**: `number` - The ID of the Achievement.

**Returns**

- **achievementLink**: `string` - The achievementLink to this achievement.

**Patch changes**

Patch 3.0.2: Added.

## GetAchievementNumCriteria

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the number of criteria for an achievement.

```lua
numCriteria = GetAchievementNumCriteria(achievementID)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:1288`):

```lua
for j = 1, GetAchievementNumCriteria(achievementID) do
```

**Arguments**

- **achievementID**: Uniquely identifies each achievement

**Returns**

- **numCriteria**: `number` - The number of criteria required for the given Achievement

**Details**

Used in conjunction with GetAchievementCriteriaInfo

**Patch changes**

Patch 3.0.2: Added.

## GetActionBarPage

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the current action bar page.

```lua
index = GetActionBarPage()
```

**Returns**

- **index**: `number` - integer index of the current action bar page, ascending from 1.

**Details**

- The returned value reflects the player-selected action bar, which might not actually be available if overridden by a vehicle, mind control, temporary shapeshift or other similar mechanics.
- This function is available in the RestrictedEnvironment.
- Can be queried using the [bar:index] macro conditional.
- CURRENT_ACTIONBAR_PAGE is obsolete.

## GetActionBarToggles

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the enabled states for the extra action bars.

```lua
bottomLeftState, bottomRightState, sideRightState, sideRight2State = GetActionBarToggles()
```

Blizzard UI call (Forever, `Blizzard_SettingsDefinitions_Frame/ActionBars.lua:17`):

```lua
ActionBarSettingsTogglesCache = {GetActionBarToggles()};
```

**Returns**

- **bottomLeftState**: Flag - 1 if the left-hand bottom action bar is shown, nil otherwise.
- **bottomRightState**: Flag - 1 if the right-hand bottom action bar is shown, nil otherwise.
- **sideRightState**: Flag - 1 if the first (outer) right side action bar is shown, nil otherwise.
- **sideRight2State**: Flag - 1 if the second (inner) right side action bar is shown, nil otherwise.

## GetActionCharges

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information about the charges of a charge-accumulating player ability.

```lua
currentCharges, maxCharges, cooldownStart, cooldownDuration, chargeModRate = GetActionCharges(slot)
```

**Arguments**

- **slot**: `number` - The action slot to retrieve data from.

**Returns**

- **currentCharges**: `number` - The number of charges of the ability currently available.
- **maxCharges**: `number` - The maximum number of charges the ability may have available.
- **cooldownStart**: `number` - Time (per `GetTime`) at which the next charge cooldown began, or `2^32 / 1000` if the spell is not currently recharging.
- **cooldownDuration**: `number` - Time (in seconds) required to gain a charge.
- **chargeModRate**: `number` - The rate at which the charge cooldown widget's animation should be updated.

**Details**

- Abilities like Roll (monk ability) can be used by the player rapidly, and then slowly accumulate charges over time. The `cooldownStart` and `cooldownDuration` return values indicate the cooldown timer for the acquiring next charge (when `currentCharges` is less than `maxCharges`).
- If the queried spell does not accumulate charges over time (e.g. Arcane Missiles or Jab), this function does not return any values.

**Patch changes**

Patch 7.1.0: The `chargeModRate` return value was added.
Patch 5.0.4: Added.

## GetActionCooldown

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns cooldown info for the specified action slot.

```lua
start, duration, enable, modRate = GetActionCooldown(slot)
```

**Arguments**

- **slot**: `number` - The action slot to retrieve data from.

**Returns**

- **start**: `number` - The time at which the current cooldown period began (relative to the result of GetTime), or 0 if the cooldown is not active or not applicable.
- **duration**: `number` - The duration of the current cooldown period in seconds, or 0 if the cooldown is not active or not applicable.
- **enable**: `number` - Indicate if cooldown is enabled, is greater than 0 if a cooldown *could be* active, and 0 if a cooldown cannot be active. This lets you know when a shapeshifting form has ended and the actual countdown has started.
- **modRate**: `number` - The rate at which the cooldown widget's animation should be updated.

**Patch changes**

Patch 7.1.0: The `modRate` return value was added.
Patch 6.2.0: The `charges` and `maxCharges` return values were removed. They were moved to GetActionCharges.

## GetActionCount

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the available number of uses for an action.

```lua
text = GetActionCount(actionSlot)
```

**Arguments**

- **actionSlot**: `number` - An action slot ID.

**Returns**

- **text**: `number` - How often an item-based action (see details) may be performed; or always zero for other action types.

**Details**

- Use with `IsConsumableAction()` and `IsStackableAction()` to confirm that 'zero' is due to having zero uses of an item-based action, rather than always returning zero.
- In Classic, use with `IsItemAction()` to ignore abilities that require a reagent; or alternatively use with `GetItemCount(itemID)` if the itemID of a reagent is known.
- In Retail, use with `GetActionCharges()` for abilities with multiple charges.

**Patch changes**

====<font color="#4ec9b0">Classic</font>====
Patch 1.13.3: Now returns zero for spells that require a reagent from your inventory; but still returns the normal value for consumables.

## GetActionInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns info for an action.

```lua
actionType, id, subType = GetActionInfo(slot)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Mainline/AssistedCombatManager.lua:152`):

```lua
local type, id, subType = GetActionInfo(actionButton.action);
```

**Arguments**

- **slot**: `number` - Action slot to retrieve information about.

**Returns**

- **actionType**: `string` - Type of action button. (e.g. spell, item, macro, companion, equipmentset, flyout)
- **id**: Mixed - Appropriate identifier for the action specified by actionType -- e.g. spell IDs for spells, item IDs for items, equipment set names for equipment sets.
- **subType**: Mixed - Additional identifier for the action specified by actionType -- e.g. whether the companion ID is for a MOUNT or a CRITTER companion.

## GetActionLossOfControlCooldown

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information about a loss-of-control cooldown affecting an action.

```lua
start, duration = GetActionLossOfControlCooldown(slot)
```

**Arguments**

- **slot**: `number` - action slot to query information about.

**Returns**

- **start**: `number` - time at which the cooldown began, per `GetTime`.
- **duration**: `number` - duration of the cooldown in seconds; 0 if the action is not currently affected by a loss-of-control cooldown.

**Patch changes**

Patch 5.1.0: Added.

## GetActionText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the label text for an action.

```lua
text = GetActionText(actionSlot)
```

**Arguments**

- **actionSlot - ActionSlot**: The queried slot.

**Returns**

- **actionSlot - ActionSlot**: The queried slot.
- **text - String**
* The action's text, if present.  Macro actions use their names for their action text.
* nil, if the slot has no action text, or is empty.  Most standard WoW action icons don't have action text.

## GetActionTexture

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the icon texture for an action.

```lua
texture = GetActionTexture(actionSlot)
```

**Arguments**

- **actionSlot - ActionSlot**: The queried slot.

**Returns**

- **texture - String**
* The texture filepath for the action's icon image
* nil, if the slot is empty

## GetActiveArtifactByRace

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2023-01-28

Returns the active Archaeology artifact for a race.

```lua
artifactName, artifactDescription, artifactRarity, artifactIcon, hoverDescription, keystoneCount, bgTexture = GetActiveArtifactByRace(raceIndex, artifactIndex)
```

**Arguments**

- **branchIndex**: `number` - Index of the race to pick the artifact from.
- **artifactIndex**: `number`

**Returns**

- **artifactName**: `string` - The name of the artifact.
- **artifactDescription**: `string` - The description displayed on the artifact detail page. Only visible after completion for rare artifacts.
- **artifactRarity**: `string` - The rarity of the artifact, 0 for Common and 1 for Rare.
- **artifactIcon**: `string` - The path to the artifact's icon texture.
- **hoverDescription**: `string` - The description shown in the tooltip when hovering over the completed artifact. Not visible before the artifact is completed. Not readily available on function call, see SpellMixin:ContinueOnSpellLoad.
- **keystoneCount**: `number` - The number of Keystone slots this artifact has. Only visible when this is the in progress artifact.
- **bgTexture**: `string` - The path to the artifact's background texture. Only displayed when the artifact is rare.

**Patch changes**

Patch 8.0.1: Fifth return value is only available after information loads on demand.
Patch 4.0.1: Added.

## GetActiveSpecGroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the index of the current active specialization/talent/glyph group.

```lua
activeSpec = GetActiveSpecGroup([isInspect])
```

**Arguments**

- **isInspect**: `boolean?` (Defaults to false) - If true returns the information for the inspected unit instead of the player.

**Returns**

- **activeSpec**: `number` -  The index of the player's active specialization/talent/glyph group (1 for primary / 2 for secondary).

**Patch changes**

Patch 5.0.4: Replaced `GetActiveTalentGroup`.

## GetActiveTalentGroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-09-11

Returns the index of the current active talent group.

```lua
index = GetActiveTalentGroup(isInspect, isPet);
```

**Arguments**

- **isInspect**: Boolean - If true returns the information for the inspected unit instead of the player.
- **isPet**: Boolean - If true returns the information for the inspected pet.

**Returns**

- **index**: Number -  The index of the current active talent group (1 for primary / 2 for secondary).

**Patch changes**

- Patch 5.0.4: Replaced by `GetActiveSpecGroup`.

## GetArchaeologyInfo

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns the localized name for the Archaeology profession.

```lua
localizedName = GetArchaeologyInfo()
```

Blizzard UI call (Forever, `Blizzard_ArchaeologyUI/Blizzard_ArchaeologyUI.lua:102`):

```lua
local name = GetArchaeologyInfo();
```

**Returns**

- **localizedName**: `string` - Localized name of the Archaeology secondary skill

## GetArchaeologyRaceInfo

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2022-08-01

__FORCETOC__
Returns the information for a specific race used in Archaeology.

```lua
raceName, raceTexture, raceItemID, numFragmentsCollected, numFragmentsRequired, maxFragments = GetArchaeologyRaceInfo(raceIndex)
```

Blizzard UI call (Forever, `Blizzard_ArchaeologyUI/Blizzard_ArchaeologyUI.lua:141`):

```lua
local name, _, _,  currencyAmount, projectAmount =  GetArchaeologyRaceInfo(raceIndex);
```

**Arguments**

- **raceIndex**: `number` - Index of the race to query, between 1 and `GetNumArchaeologyRaces()`.

**Returns**

- **raceName**: `string` - Name of the race.
- **raceTexture**: `number` (fileID) - The texture used by this race in the Archaeology UI.
- **raceItemID**: `number` - Item ID of the Keystone used for the race's archaeology projects. Will be *nil* for Fossil as no such item exists.
- **numFragmentsCollected**: `number` - Number of collected fragments for this race.
- **numFragmentsRequired**: `number` - Number of fragments required to solve the current artifact
- **maxFragments**: `number` - Maximum number of fragments that can be carried

**Details**

- Returns "UNKNOWN", nil, 0, 0, 0, 0 if the `raceIndex` is out of bounds.
- The following textures are used:

|  |  |
|---|---|
| + Race Texture File IDs |  |
| Texture | Race |
| 461831 | Dwarf |
| 461829 | Draenei |
| 461833 | Fossil |
| 461837 | Night Elf |
| 461835 | Nerubian |
| 462321 | Orc |
| 461839 | Tol'vir |
| 461841 | Troll |
| 461843 | Vrykul |
| 839111 | Mantid |
| 633002 | Pandaren |
| 633000 | Mogu |
| 1030616 | Arakkoa |
| 1030617 | Draenor Clans |
| 1030618 | Ogre |
| 1445575 | Highborne |
| 1445577 | Highmountain Tauren |
| 1445573 | Demonic |
| 2060051 | Zandalari |
| 2060049 | Drust |

**Patch changes**

Patch 8.0.1: Added Zandalari and Drust
Patch 7.3.0: Second return value changed from a string texture path to a fileID.
Patch 4.0.6: Return values changed.|comment=Removed second return value (currency ID). Added numFragmentsCollected and numFragmentsRequired as 4th and 5th return values respectively.
Patch 4.0.1: Added.

## GetArchaeologyRaceInfoByID

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2022-08-01

Returns info for an Archaeology race.

```lua
raceName, raceTextureID, raceItemID, numFragmentsCollected, numFragmentsRequired, maxFragments  = GetArchaeologyRaceInfoByID(branchID)
```

Blizzard UI call (Forever, `Blizzard_FrameXML/ArchaeologyProgressBar.lua:133`):

```lua
DigsiteCompleteAlertSystem:AddAlert(GetArchaeologyRaceInfoByID(ArcheologyDigsiteProgressBar.researchFieldID));
```

**Returns**

- **raceName**: `string` - Name of the race.
- **raceTextureID**: `number` (fileID) - The texture used by this race in the Archaeology UI.
- **raceItemID**: `number` - The itemID of the Keystone the race uses. Will be nil for Fossil because no such item exists.
- **numFragmentsCollected**: `number` - Number of collected fragments for this race.
- **numFragmentsRequired**: `number` - Number of fragments required to solve the current artifact
- **maxFragments**: `number` - Maximum number of fragments that can be carried

- The following textures are used:

|  |  |
|---|---|
| + Race Texture File IDs |  |
| Texture | Race |
| 461831 | Dwarf |
| 461829 | Draenei |
| 461833 | Fossil |
| 461837 | Night Elf |
| 461835 | Nerubian |
| 462321 | Orc |
| 461839 | Tol'vir |
| 461841 | Troll |
| 461843 | Vrykul |
| 839111 | Mantid |
| 633002 | Pandaren |
| 633000 | Mogu |
| 1030616 | Arakkoa |
| 1030617 | Draenor Clans |
| 1030618 | Ogre |
| 1445575 | Highborne |
| 1445577 | Highmountain Tauren |
| 1445573 | Demonic |
| 2060051 | Zandalari |
| 2060049 | Drust |

**Patch changes**

Patch 8.0.1: Added Zandalari and Drust to branchID list
Patch 7.3.0: Second return value changed from a string texture path to a fileID.
Patch 5.4.0: Added.

## GetArenaOpponentSpec

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Needs summary.

```lua
specID, gender = GetArenaOpponentSpec(id)
```

Blizzard UI call (Forever, `Blizzard_Deprecated_ArenaUI/Deprecated_ArenaUI.lua:481`):

```lua
local specID, gender = GetArenaOpponentSpec(i);
```

**Arguments**

- **id**: `number` - 1 to `GetNumArenaOpponentSpecs()`

**Returns**

- **specID**: `number` : SpecializationID
- **gender**: `number`

## GetArenaTeam

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-03

Requests information regarding the arena team that the player is in, see Returns for a full list of what this returns.

```lua
teamName, teamSize, teamRating, weekPlayed, weekWins, seasonPlayed, seasonWins, playerPlayed, seasonPlayerPlayed, teamRank, playerRating = GetArenaTeam(id)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:408`):

```lua
local teamName, teamSize, teamRating, teamPlayed, teamWins,  seasonTeamPlayed, seasonTeamWins, playerPlayed, seasonPlayerPlayed, teamRank, personalRating  = GetArenaTeam(id);
```

**Arguments**

- **index**: Index of the team you want information on, can be a value between 1 and 3.

----

**Returns**

- **teamName**: `string` - Teams name, nil if they aren't on a team or the data wasn't received yet.
- **teamSize**: `number` - Team size (2, 3 or 5)
- **teamRating**: `number` - Teams rating, for a team that hasn't played any games this season it'll be 1500
- **weekPlayed**: `number` - Total games the team has played for the current week
- **weekWins**: `number` - Total games the team has won for the current week
- **seasonPlayed**: `number` - Total games that the team has played this season
- **seasonWins**: `number` - Total games that the team has played this season
- **playerPlayed**: `number` - Total games that the player has played this week
- **seasonPlayerPlayed**: `number` - Total games that the player has played this season
- **teamRank**: `number` - Teams current ranking, this is updated once a week typically when points are calculated
- **personalRating**: `number` - Players personal rating with this team
- **background (red)**: Float - Amount of red in the teams banner background
- **background (green)**: Float - Amount of green in the teams banner background
- **background (blue)**: Float - Amount of blue in the teams banner background
- **emblem**: `number` - Emblem graphic name
- **emblem - (red)**: Float - Amount of red in the teams emblem color
- **emblem - (green)**: Float - Amount of green in the teams emblem color
- **emblem (blue)**: Float - Amount of blue in the teams emblem color
- **border**: `number` - Border graphic name
- **border (red)**: Float - Amount of red in the teams border color
- **border (green)**: Float - Amount of green in the teams border color
- **border (blue)**: Float - Amount of blue in the teams border color

----

**Details**

The team information is not kept up to date ARENA_TEAM_UPDATE is fired when the client gets the team information. The game will call ArenaTeamRoster when the player first logs in and when the game ends.

Emblem graphics are located in Interface\\PVPFrame\\Icons\\PVP-Banner-Emblem-##
Interface\\PVPFrame\\PVP-Banner-<TEAM SIZE>-Border-<BORDER NUMBER>

**Patch changes**

Patch 5.4.0: Removed.

## GetArenaTeamIndexBySize

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the index of an arena team for the specified team size.

```lua
index = GetArenaTeamIndexBySize(size)
```

**Arguments**

- **size**: `number` - team size (number of people), i.e. 2, 3, or 5.

**Returns**

- **index**: `number` - arena team index for the specified team size, or nil if the player is not in a team of the specified size.

**Details**

- Arena team indices typically correspond to their creation/join order, and may be discontinuous.
- You can get information about a given team from its index using `GetArenaTeam`.

**Patch changes**

Patch 5.4.0: Fixed arena teams removed.
Patch 5.2.0: Added.

## GetArenaTeamRosterInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Requests information regarding the arena team that the player is in, see Returns for a full list of what this returns.

```lua
name, rank, level, class, online, played, win, seasonPlayed, seasonWin, personalRating = GetArenaTeamRosterInfo(teamindex, playerid)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/PVPFrameBase.lua:458`):

```lua
name, rank, level, class, online, played, win, seasonPlayed, seasonWin, rating = GetArenaTeamRosterInfo(id, i);
```

**Arguments**

- **teamindex**: `number` - Index of the team you want information on, can be a value between 1 and 3.
- **playerindex**: `number` - Index of the team member. Starts at 1.

**Returns**

- **name**: `string` - Name of the player.
- **rank**: `number` - 0 denotes team captain, while 1 denotes a regular member.
- **level**: `number` - Player level.
- **class**: `string` - The localized class of the player.
- **online**: `number` - 1 denotes the player being online. nil denotes the player as offline.
- **played**: `number` - Number of games this player has played this week.
- **win**: `number` - Number of games this player has won this week.
- **seasonPlayed**: `number` - Number of games played the entire season.
- **seasonWin**: `number` - Number of games this player has won this week.
- **personalRating**: `number` - Players personal rating with this team

**Patch changes**

Patch 5.4.0: Removed.

## GetArtifactInfoByRace

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2023-01-28

Returns the information for a specific race's artifact.

```lua
artifactName, artifactDescription, artifactRarity, artifactIcon, hoverDescription, keystoneCount, bgTexture, firstCompletionTime, completionCount = GetArtifactInfoByRace(raceIndex, artifactIndex)
```

Blizzard UI call (Forever, `Blizzard_ArchaeologyUI/Blizzard_ArchaeologyUI.lua:450`):

```lua
name, description, rarity, icon, spellDescription,  _, _, spellID, firstCompletionTime, completionCount = GetArtifactInfoByRace(self.currData.raceIndex, self.currData.projectIndex);
```

**Arguments**

- **raceIndex**: `number` - Index of the race to pick the artifact from.
- **artifactIndex**: `number` - Index of the artifact.

**Returns**

- **artifactName**: `string` - The name of the artifact.
- **artifactDescription**: `string` - The description displayed on the artifact detail page. Only visible after completion for rare artifacts.
- **artifactRarity**: `number` - The rarity of the artifact, 0 for Common and 1 for Rare.
- **artifactIcon**: `string` - The path to the artifact's icon texture.
- **hoverDescription**: `string` - The description shown in the tooltip when hovering over the completed artifact. Not visible before the artifact is completed. Not readily available on function call, see SpellMixin:ContinueOnSpellLoad.
- **keystoneCount**: `number` - The number of Keystone slots this artifact has. Only visible when this is the in progress artifact.
- **bgTexture**: `string` - The path to the artifact's background texture. Only displayed when the artifact is rare.
- **firstCompletionTime**: `number` - The first time the artifact was ever completed, in the same format as time().
- **completionCount**: `number` - The number of times this artifact has been completed.

**Details**

Rare artifacts are always at the front of the list of completed artifacts. For example, if you have two rare artifacts, their indices will always be 2 and 3.
 The formatting used in the US client for the display of the firstCompletionTime tooltip is "%m/%d/%y %I:%M %p". You can view this formatting using the date() function and the firstCompletionTime.

**Patch changes**

Patch 4.0.6: Behavior changed|comment=As of patch 4.0.6, the artifact in progress for the race is no longer necessarily index 1, if the artifact is not solved for the first time. For this functionality see GetActiveArtifactByRace.
Patch 4.0.1: Added.

## GetArtifactProgress

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2022-07-29

__NOTOC__
Returns progress info for the selected Archaeology artifact.

```lua
numFragmentsCollected, numFragmentsAdded, numFragmentsRequired = GetArtifactProgress();
```

Blizzard UI call (Forever, `Blizzard_ArchaeologyUI/Blizzard_ArchaeologyUI.lua:326`):

```lua
local base, adjust, totalCost = GetArtifactProgress();
```

**Returns**

- **numFragmentsCollected**: `number` - Number of collected fragments for selected artifact.
- **numFragmentsAdded**: `number` - Number of fragments currently added through keystones for selected artifact.
- **numFragmentsRequired**: `number` - Number of fragments required to solve the selected artifact.

**Patch changes**

Patch 4.0.1: Added.

## GetAuctionItemBattlePetInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Retrieves info about one Battle Pet in the current retrieved list of Battle Pets from the Auction House.

```lua
creatureID, displayID = GetAuctionItemBattlePetInfo(type, index)
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:503`):

```lua
DressUpBattlePet(GetAuctionItemBattlePetInfo("list", button:GetID() + FauxScrollFrame_GetOffset(BrowseScrollFrame)));
```

**Arguments**

- **type**: `string` - One of the following:
*"list" - An item up for auction, the "Browse" tab in the dialog.
*"bidder" - An item the player has bid on, the "Bids" tab in the dialog.
*"owner" - An item the player has up for auction, the "Auctions" tab in the dialog.
- **index**: `number` - The index of the item in the list to retrieve info from (normally 1-50, inclusive).

**Returns**

- **creatureID**: `number` - An indexing value Blizzard uses to number NPCs.
- **displayID**: `number` - An indexing value Blizzard uses to number model/skin combinations.

**Details**

The displayID return appears to always be 0, possibly because the function is only used by Blizzard in conjunction with `DressUpBattlePet`.

**Patch changes**

Patch 8.3.0: Replaced with `C_AuctionHouse.GetReplicateItemBattlePetInfo`
Patch 5.0.4: Added.

## GetAuctionItemLink

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Retrieves the itemLink of one item in the current retrieved list of items from the Auction House.

```lua
itemLink = GetAuctionItemLink(type, index)
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:502`):

```lua
if ( not DressUpItemLink(GetAuctionItemLink("list", button:GetID() + FauxScrollFrame_GetOffset(BrowseScrollFrame))) ) then
```

**Arguments**

- **type**: `string` - One of the following:
    - **"list"**: An item up for auction, the "Browse" tab in the dialog.
    - **"bidder"**: An item the player has bid on, the "Bids" tab in the dialog.
    - **"owner"**: An item the player has up for auction, the "Auctions" tab in the dialog.
- **index**: `number` - The index of the item in the list to retrieve info from (normally 1-50, inclusive)

**Returns**

- **itemLink**: itemLink - The itemLink for the specified item or
 nil, if type and/or index is invalid.

## GetAuctionItemSubClasses

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Gets a list of the sub-classes for an Auction House item class.

```lua
subClass1, subClass2, subClass3, ... = GetAuctionItemSubClasses(classID)
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionData.lua:283`):

```lua
GenerateSubClassesHelper(self, classID, GetAuctionItemSubClasses(classID));
```

**Arguments**

- **classID**: `number` - ID of the item class.

**Returns**

- **subClass1, subClass2, subClass3, ...**: `number` - The valid subclasses for an item class.

## GetAuctionItemTimeLeft

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Retrieves the time left for a item in the Auction House.
----
- ***Arguments***
(String type, Number index)
- **type**: `string` - One of the following:
    - **"list"**: An item up for auction, the "Browse" tab in the dialog.
    - **"bidder"**: An item the player has bid on, the "Bids" tab in the dialog.
    - **"owner"**: An item the player has up for auction, the "Auctions" tab in the dialog.
- **index**: `number` - The index of the item in the list to retrieve info from (normally 1-50, inclusive)
----
- ***Returns***
- **timeleft**: `number` - number between 1 and 4
    - **1**: short (less than 30 minutes)
    - **2**: medium (30 minutes - 2 hours)
    - **3**: long (2 - 12 hours)
    - **4**: very long (more than 12 hours)
----
- ***Example***
- ***Result***
Returns the time that the item will stay in the auction house. Affects nothing other than the return values.
----
- ***Description***
 Retrieves the time left for an item in the current list of auction items.

```lua
timeleft = GetAuctionItemTimeLeft(type, index)
timeleft = GetAuctionItemTimeLeft("owner", offset + i);
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:1674`):

```lua
duration = GetAuctionItemTimeLeft("owner", (offset - tokenCount) + i);
```

## GetAuctionSellItemInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

```lua
name, texture, count, quality, canUse, price, pricePerUnit, stackCount, totalCount, itemID = GetAuctionSellItemInfo()
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:1888`):

```lua
local name, texture, count, quality, canUse, price, pricePerUnit, stackCount, totalCount, itemID = GetAuctionSellItemInfo();
```

## GetAutoCompleteRealms

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns a table of realm names for auto-completion.

```lua
realmNames = GetAutoCompleteRealms([realmNames])
```

**Arguments**

- **realmNames**: `table?` - If a table is provided, it will be populated with realm names; otherwise, a new table will be created.

**Returns**

- **realmNames**: `table` - An array of realm names the player can interact with through Connected Realms. Realm names will be in normalized format without spaces or hyphens (see `GetNormalizedRealmName`).

**Details**

- Certain characters are removed from realm names, most notably  and  while others remain, such as  and variants of Latin letters (e.g. umlauts and accented letters)
- The supplied table is not wiped; only the array keys needed to return the result are modified.
- May not be available at load time until PLAYER_LOGIN (i.e. found to not work during VARIABLES_LOADED)

**Patch changes**

Patch 5.4.0: Added.

## GetAutoCompleteResults

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-12-10

Returns possible player names matching a given prefix string and specified requirements.

```lua
results = GetAutoCompleteResults(text, numResults, cursorPosition, allowFullMatch, includeBitField, excludeBitField)
```

**Arguments**

- **text**: `string` - First characters of the possible names to be autocompleted
- **numResults**: `number` - Number of results desired.
- **cursorPosition**: `number` - Position of the cursor within the editbox (i.e. how much of the text string should be matching).
- **allowFullMatch**: `boolean`
- **includeBitField**: `number` - Bit mask of filters that the results **must** match at least one of.
- **excludeBitField**: `number` - Bit mask of filters that the results **must not** match any of.

**Returns**

- **results**: `table[]` - Auto-completed names of players that satisfy the requirements.

| Field | Type | Description |
|---|---|---|
| bnetID | `number` |  |
| name | `string` | The realm part can possibly be omitted for players on the same realm. This format might be inconsistent (on Classic), e.g. `Foo-Nethergarde Keep` and `Foo-MirageRaceway` |
| priority | `number` |  |

<!-- ood

**Patch changes**

Patch 3.2.0: Added.

## GetAutoQuestPopUp

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns info for a popup quest notification.

```lua
questID, type = GetAutoQuestPopUp(index)
```

Blizzard UI call (Forever, `Blizzard_ObjectiveTracker/Blizzard_AutoQuestPopUpTracker.lua:19`):

```lua
local questID, popUpType = GetAutoQuestPopUp(i);
```

**Arguments**

- **index**: `number` - which popup to get information about, between 1 and `GetNumAutoQuestPopUps()`

**Returns**

- **questID**: `number` - the quest id
- **type**: `string` - Notification type.  One of "OFFER" (new quest added) or "COMPLETE" (quest finished).

**Patch changes**

Patch 4.0.1: Added.

## GetAvailableQuestInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for an available quest.

```lua
isTrivial, frequency, isRepeatable, isLegendary, questID = GetAvailableQuestInfo(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestFrame.lua:393`):

```lua
local isTrivial, frequency, isRepeatable, isLegendary, questID, isImportant, isMeta, questInfoID = GetAvailableQuestInfo(i - numActiveQuests);
```

**Arguments**

- **index**: `number` - Index of the available quest to query, starting from 1.

**Returns**

- **isTrivial**: `boolean` - true if the quest is trivial (too low-level compared to the character), false otherwise.
- **frequency**: `number` - 1 if the quest is a normal quest, `LE_QUEST_FREQUENCY_DAILY` (2) for daily quests, `LE_QUEST_FREQUENCY_WEEKLY` (3) for weekly quests.
- **isRepeatable**: `boolean` - true if the quest is repeatable, false otherwise.
- **isLegendary**: `boolean` - true if the quest is a legendary quest, false otherwise.
- **questID**: `number` - quest ID of the quest.

**Patch changes**

Patch 9.0.1: Added `questID` return value.
Patch 6.0.2: Changed 1/nil return values to boolean. Changed `isDaily` return value to `frequency`.
Patch 5.0.4: Added `isLegendary` return value.
Patch 3.3.3: Added.

## GetAverageItemLevel

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns the character's average item level.

```lua
avgItemLevel, avgItemLevelEquipped, avgItemLevelPvp = GetAverageItemLevel()
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Mainline/LFGList.lua:4047`):

```lua
local _, _, avgItemLevelPvP = GetAverageItemLevel();
```

**Returns**

- **avgItemLevel**: `number` - The average item level of the player. This value is not rounded off to any significant digits.
- **avgItemLevelEquipped**: `number` - The average equipped item level of the player. This value is not rounded off to any significant digits.
- **avgItemLevelPvp**: `number` - The average equipped item level your character is considered to have under PvP situations. Item slots are weighted and gems are taken in account to compute this value. It is likely used to derive PvP Scaling coefficient.

**Details**

This function is only used to get the average iLevel of the player. It cannot be used to get the average iLevel of anybody else.

<pre>
Currently Blizzard's formula for equipped average item level is as follows:

 sum of item levels for equipped gear (I)
-----------------------------------------  = Equipped Average Item Level
       number of slots (S)

(I) = in taking the sum, the tabard and shirt always count as zero
      some heirloom items count as zero, other heirlooms count as one

(S) = number of slots depends on the contents of the main and off hand as follows:
      17 with both hands holding items 
      17 with a single one-hand item (or a single two-handed item with Titan's Grip)
      16 with a two-handed item equipped (and no Titan's Grip)
      16 with both hands empty
</pre>

## GetBackpackCurrencyInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-09

Returns info for a tracked currency in the backpack.

```lua
name, count, icon, currencyID = GetBackpackCurrencyInfo(index)
```

Blizzard UI call (Era, `Blizzard_TokenUI/Blizzard_TokenUI.lua:167`):

```lua
name, count, icon, itemID = GetBackpackCurrencyInfo(i);
```

**Arguments**

- **index**: `number` - Index, ascending from 1 to `GetNumWatchedTokens()`.

**Returns**

- **name**: `string` - Localized currency name.
- **count**: `number` - Amount currently possessed by the player.
- **icon**: `number` : FileID
- **currencyID**: `number` : CurrencyID

**Patch changes**

Patch 4.0.1:  the extraCurrencyType (Number - 0 for item-based currencies, 1 for arena points, 2 for honor points) is no longer provided.
Patch 3.2.0: Up to 3 currencies may be tracked as part of the backpack display. The function does not raise errors on out of range indices.

## GetBankSlotCost

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns the cost of the next bank bag slot.

```lua
cost = GetBankSlotCost(numSlots)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/BankFrame.lua:228`):

```lua
local cost = GetBankSlotCost(numSlots);
```

**Arguments**

- **numSlots**: `number` - Number of slots already purchased.

**Returns**

- **cost**: `number` - Price of the next bank slot in copper.

## GetBattlefieldArenaFaction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns the faction played during a cross faction battleground.

```lua
myFaction = GetBattlefieldArenaFaction()
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Timer.lua:72`):

```lua
factionGroup = PLAYER_FACTION_GROUP[GetBattlefieldArenaFaction()];
```

**Returns**

- **myFaction**: faction played, 0 for horde, 1 for alliance

## GetBattlefieldEstimatedWaitTime

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the estimated queue time to enter the battlefield.

```lua
waitTime = GetBattlefieldEstimatedWaitTime()
```

Blizzard UI call (Forever, `Blizzard_QueueStatusFrame/Mainline/QueueStatusFrame.lua:808`):

```lua
local estimatedTime = GetBattlefieldEstimatedWaitTime(idx) / 1000;
```

**Returns**

- **waitTime**: `number` - Milliseconds until a battlefield will be available.

**Patch changes**

Patch 1.4.0: Added.

## GetBattlefieldFlagPosition

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Used to position the flag icon on the world map and the battlefield minimap.

```lua
flagX, flagY, flagToken = GetBattlefieldFlagPosition(index)
```

Blizzard UI call (Era, `Blizzard_SharedMapDataProviders/BattlefieldFlagDataProvider.lua:43`):

```lua
local flagX, flagY, flagTexture = GetBattlefieldFlagPosition(self.flagIndex);
```

**Arguments**

- **index**: `number` - Index to get the flag position from

**Returns**

- **flagX**: `number` - Position of the flag on the map.
- **flagY**: `number` - Position of the flag on the map.
- **flagToken**: `string` - Name of flag texture in Interface\WorldStateFrame\

 In Warsong Gulch the names of the flag textures are the strings "AllianceFlag" and "HordeFlag".

## GetBattlefieldInstanceExpiration

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Get shutdown timer for the battlefield instance.

```lua
expiration = GetBattlefieldInstanceExpiration()
```

Blizzard UI call (Forever, `Blizzard_LFGUtil/Mainline/PVPHelper.lua:60`):

```lua
BATTLEFIELD_SHUTDOWN_TIMER = GetBattlefieldInstanceExpiration()/1000;
```

**Returns**

- **expiration**: `number` - the number of milliseconds before the Battlefield will close after a battle is finished.  This is 0 before the battle is finished.

## GetBattlefieldInstanceInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the battlefield instance ID for an index in the battlemaster listing.

```lua
instanceID = GetBattlefieldInstanceInfo(index)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/BattlefieldFrame.lua:447`):

```lua
local mapName, mapDescription, maxGroup = GetBattlefieldInstanceInfo(BGindex);
```

**Arguments**

- **index**: `number` - The battlefield instance index, from 1 to `GetNumBattlefields()` when speaking to the battlemaster.

**Returns**

- **instanceID**: `number` - The battlefield instance ID. For example the ID in `"Warsong Gulch 2"`

**Patch changes**

Patch 4.0.1: Removed.
Patch 1.4.0: Added.

## GetBattlefieldInstanceRunTime

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the time passed since the battlefield started.

```lua
time = GetBattlefieldInstanceRunTime()
```

Blizzard UI call (Era, `Blizzard_FrameXML/TBC/WorldStateFrame.lua:480`):

```lua
if GetBattlefieldInstanceRunTime() > 60000 then
```

**Returns**

- **time**: `number` - miliseconds passed since the battle started

## GetBattlefieldPortExpiration

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the remaining seconds before the battlefield port expires.

```lua
expiration = GetBattlefieldPortExpiration(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/PVPFrame.lua:1032`):

```lua
local expiration = GetBattlefieldPortExpiration(i);
```

**Arguments**

- **index**: `number` - Index of queue to get the expiration from

**Returns**

- **expiration**: `number` - Remaining time of battlefield port in seconds

## GetBattlefieldScore

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-12-26

Returns info for a player's score in battlefields.

```lua
name, killingBlows, honorableKills, deaths, honorGained, faction, race, class, classToken, damageDone, healingDone, bgRating, ratingChange, preMatchMMR, mmrChange, talentSpec = GetBattlefieldScore(index)
```

Blizzard UI call (Era, `Blizzard_FrameXML/TBC/WorldStateFrame.lua:279`):

```lua
name, killingBlows, honorableKills, deaths, honorGained, faction, rank, race, class, classToken, damageDone, healingDone, ratingChange, preMatchMMR = GetBattlefieldScore(index);
```

**Arguments**

- **index**: `number` - The characters index in battlegrounds, going from 1 to GetNumBattlefieldScores().

**Returns**

- **name**: `string` - The player's name, with their server name attached if from a different server to the player.
- **killingBlows**: `number` - Number of killing blows.
- **honorableKills**: `number` - Number of honorable kills.
- **deaths**: `number` - The number of deaths.
- **honorGained**: `number` - The amount of honour gained so far (Bonus Honour).
- **faction**: `number` - (Battlegrounds: Horde = 0, Alliance = 1 / Arenas: Green Team = 0, Yellow Team = 1).
- **race**: `string` - The players race (Orc, Undead, Human, etc).
- **class**: `string` - The players class (Mage, Hunter, Warrior, etc).
- **classToken**: `string` - The player's class name in english given in all capitals (MAGE , HUNTER, WARRIOR, etc)
- **damageDone**: `number` - The amount of damage done.
- **healingDone**: `number` - The amount of healing done.
- **talentSpec**: `string` - Localized name of player build

## GetBattlefieldStatData

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-24

Returns battlefield-specific info for a player (e.g. Warsong Gulch flag captures).

```lua
battlefieldStatData = GetBattlefieldStatData(playerIndex, slotIndex)
```

Blizzard UI call (Era, `Blizzard_FrameXML/TBC/WorldStateFrame.lua:368`):

```lua
columnData = GetBattlefieldStatData(index, j);
```

**Arguments**

- **playerIndex**: `number` - Player you want to grab the data for
- **slotIndex**: `number` - Column you want to grab the data from

----

**Details**

Used to retrieve data from battleground specific scoreboard columns like flag captures in Warsong Gulch. If you want to make sure you have the most recent data you will have to call RequestBattlefieldScoreData and then wait for UPDATE_BATTLEFIELD_SCORE.

----

## GetBattlefieldStatInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Get list of battleground specific columns on the scoreboard.

```lua
name, icon, tooltip = GetBattlefieldStatInfo(index)
```

Blizzard UI call (Era, `Blizzard_FrameXML/TBC/WorldStateFrame.lua:218`):

```lua
text, icon, tooltip = GetBattlefieldStatInfo(i);
```

**Arguments**

- **index**: `number` - Column to get data for

**Returns**

- **name**: `string` - Name of the column (eg: Flags Captured)
- **icon**: `string` - Icon displayed when on the scoreboard rows (eg: Horde flag icon next to the flag captures of an Alliance player)
- **tooltip**: `string` - Tooltip displayed when hovering over a column's name

**Details**

Used to retrieve the custom scoreboard columns inside a battleground.

====Warsong Gulch====
- Flags Captured
- Flags Returned

====Arathi Basin====
- Bases Assaulted
- Bases Defended

====Alterac Valley====
- Graveyards Assaulted
- Graveyards Defended
- Towers Assaulted
- Towers Defended
- Mines Captured
- Leaders Killed
- Secondary Objectives

**Patch changes**

Patch 8.2.0: Deprecated.[https://www.townlong-yak.com/framexml/8.2.0/Blizzard_Deprecated/Deprecated_8_2_0.lua#21]

## GetBattlefieldStatus

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the status of the battlefield the player is either queued for or inside.

```lua
status, mapName, teamSize, registeredMatch, suspendedQueue, queueType, gameType, role, asGroup, shortDescription, longDescription = GetBattlefieldStatus(index)
```

Blizzard UI call (Era, `Blizzard_QueueStatusFrame/Classic/QueueStatusFrame.lua:381`):

```lua
local status, mapName, instanceID, levelRangeMin, levelRangeMax, teamSize, isRankedArena, registeredMatch, suspend, _, _, _, _, _, longDescription = GetBattlefieldStatus(idx);
```

**Arguments**

- **index**: `number` - Index of the battlefield you wish to view, in the range of 1 to GetMaxBattlefieldID()

**Returns**

- **status**: `string` - Battlefield status, one of:
* queued - Waiting for a battlefield to become ready, you're in the queue
* confirm - Ready to join a battlefield
* active - Inside an active battlefield
* none - Not queued for anything in this index
* error - This should never happen
- **mapName**: `string` - Localized name of the battlefield (eg. Warsong Gulch or Blade's Edge Arena)
- **teamSize**: `number` - Team size of the battlefields queue (2, 3 or 5 in an arena queue, or 0 in other queue types)
- **registeredMatch**: `number` - 1 in a registered arena queue, or 0 in a skirimish or non-arena queue; use teamSize to check for arenas.
- **suspendedQueue**: `unknown` - (used to determine whether the eye icon on the LFG minimap button should animate, presumed boolean or 1/nil)
- **queueType**: `string` - The type of battleground, one of:
* ARENA
* BATTLEGROUND
* WARGAME
- **gameType**: `string` - ??? (displayed as-is to the user on the queue ready dialog, so presumed localized; can be an empty string)
- **role**: `string` - The role assigned to the player (TANK, DAMAGER, HEALER) in a non-rated battleground, or nil for other queue types.
- **asGroup**: `unknown`
- **shortDescription**: `string`
- **longDescription**: `string`

**Patch changes**

Patch 5.2.0: Return values changed. Removed `instanceID`, `lowestLevel` and `highestLevel`. Added `suspendedQueue`, `queueType`, `gameType` and `role`.

## GetBattlefieldTeamInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns info for an Arena team at the end of the match.

```lua
teamName, oldTeamRating, newTeamRating, teamRating = GetBattlefieldTeamInfo( index )
```

Blizzard UI call (Era, `Blizzard_FrameXML/TBC/WorldStateFrame.lua:437`):

```lua
_, _, _, theirAverageMMR = GetBattlefieldTeamInfo((myFaction+1)%2);
```

**Arguments**

( index )

- **index**: `number` - Which team to get information on, 0 is Green team and 1 is Gold Team

----

**Returns**

teamName, oldTeamRating, newTeamRating

- **teamName**: `string` - Teams name inside a rated arena match.
- **oldTeamRating**: `number` - Old rating that the team entered with (0 is no team is found)
- **newTeamRating**: `number` - New rating that the team is leaving with
- **teamRating**: `number` - Formerly known as *match making rating*

----

**Details**

This cannot be used until the arena has ended and UPDATE_BATTLEFIELD_SCORE is fired, if for some reason a game ends as soon as it starts with no enemy team joining, oldTeamRating will be 0.

## GetBattlefieldTimeWaited

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the time the player has waited in the queue.

```lua
timeInQueue = GetBattlefieldTimeWaited( battlegroundQueuePosition )
```

Blizzard UI call (Forever, `Blizzard_QueueStatusFrame/Mainline/QueueStatusFrame.lua:807`):

```lua
local queuedTime = GetTime() - GetBattlefieldTimeWaited(idx) / 1000;
```

**Arguments**

- **battlegroundQueuePosition**: `number` - The queue position.

**Returns**

- **timeInQueue**: `number` - Milliseconds this player has been waiting in the queue

## GetBattlefieldWinner

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the winner of the battlefield.

```lua
winner = GetBattlefieldWinner()
```

Blizzard UI call (Forever, `Blizzard_Commentator/Classic/Blizzard_Commentator.lua:520`):

```lua
local winningTeam = GetBattlefieldWinner();
```

**Returns**

winner

- **winner**: `number` - Faction/team that has won the battlefield. Results are: nil if nobody has won, 0 for Horde, 1 for Alliance and 255 for a draw in a battleground, 0 for Green Team and 1 for Yellow in an arena.

**Details**

Gets the winner of the battleground that the player is currently in.

## GetBattlegroundInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Returns information about a battleground type.

```lua
name, canEnter, isHoliday, isRandom, battleGroundID, info = GetBattlegroundInfo(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/PVPFrame.lua:661`):

```lua
local localizedName, canEnter, isHoliday, isRandom, battleGroundID, mapDescription, BGMapID, maxPlayers, gameType, iconTexture, shortDescription, longDescription, hasControllingHoliday = GetBattlegroundInfo(index);
```

**Arguments**

- **index**: `number` - battleground type index, 1 to `GetNumBattlegroundTypes()`.

**Returns**

- **name**: `string` - Localized battleground name.
- **canEnter**: `boolean` - 1 if the player can queue for this battleground, nil otherwise.
- **isHoliday**: `boolean` - 1 if this battleground is currently granting bonus honor due to a battleground holiday, nil otherwise.
- **isRandom**: `boolean` - 1 if this battleground is the random
- **battleGroundID**: `number` - the ID associated with the Battleground ( 1 for Alterac Valley, 2 for Warsong Gulch, 3 for Arathi Basin, 7 for Eye of the Storm, 9 for Strand of the Ancients, 30 for Isle of Conquest, 32 for the random, 108 for Twin Peaks and 120 for The Battle for Gilneas)
- **info**: `string` - Localized information about the battleground (for the random battleground it returns the string of Alterac).

## GetBattlegroundPoints

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

[NYI] Returns battlegrounds points earned by a team.

```lua
currentPoints, maxPoints = GetBattlegroundPoints(team)
```

**Arguments**

- **team**: `number` - team to query the points of; 0 for Horde, 1 for Alliance.

**Returns**

- **currentPoints**: `number` - current battleground points earned by the team.
- **maxPoints**: `number` - maximum amount of battleground points the team can earn.

**Details**

- As of 5.3, both return values are always 0; FrameXML comments in `WorldStateFrame.lua` state:
- : *Long-term we'd like the battleground objectives to work more like this, but it's not working for 5.3*

**Patch changes**

Patch 5.3.0: Added; non-functional.

## GetBestFlexRaidChoice

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the dungeon ID of the most appropriate Flex Raid instance for the player.

```lua
flexDungeonID = GetBestFlexRaidChoice()
```

**Returns**

- **flexDungeonID**: `number` - dungeon ID of the most appropriate Flex Raid instance for the player, or nil if no Flex Raids are currently appropriate.

**Details**

- If there are no flex raids available for your character (i.e. you're below level 90), this function returns nil.
- Otherwise, it returns the dungeon ID of the most advanced Flex Raid the player is eligible for.
- You can retrieve information about the suggested flex raid using `GetLFGDungeonInfo`.

**Patch changes**

Patch 5.4.0: Added.

## GetBestRFChoice

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns the suggested raid for the Raid Finder.
- **dungeonId**: `number` - Dungeon ID

```lua
dungeonId = GetBestRFChoice()
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Shared/RaidFinder.lua:15`):

```lua
RaidFinderQueueFrame_SetRaid(GetBestRFChoice());
```

## GetBinding

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-09-19

Returns the name and keys for a binding by index.

```lua
command, category, key1, key2, ... = GetBinding(index [, alwaysIncludeGamepad])
```

Blizzard UI call (Forever, `Blizzard_SettingsDefinitions_Frame/Keybindings.lua:25`):

```lua
local action, cat, binding1, binding2 = GetBinding(bindingIndex);
```

**Arguments**

- **index**: `number` - index of the binding to query, from 1 to GetNumBindings().
- **alwaysIncludeGamepad**: `boolean?` - If gamepad support is disabled, then gamepad bindings are only returned if this is `true`.

**Returns**

- **command**: `string` - Command this binding will perform (e.g. MOVEFORWARD). For well-behaved bindings, a human-readable description is stored in the `_G["BINDING_NAME_" .. command]` global variable.
- **category**: `string` - Category this binding was declared in (e.g. BINDING_HEADER_MOVEMENT). For well-behaved bindings, a human-readable title is stored in the `_G[category]` global variable.
- **key1, key2, ...**: `string?` - Key combination this binding is bound to (e.g. W, CTRL-F). `key1` and `key2` can be nil if there is nothing bound to the command.

**Details**

- Even though the default Key Binding window only shows up to two bindings for each command, it is actually possible to bind more using SetBinding, and this function will return all of the keys bound to the given command, not just the first two.

## GetBindingAction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the binding name for a key (combination).

```lua
action = GetBindingAction(binding[, checkOverride])
```

Blizzard UI call (Forever, `Blizzard_Kiosk/BlizzCon2026/ColdSwap.lua:153`):

```lua
local keyAction = GetBindingAction(keyString, true);
```

**Arguments**

- **binding**: `string` - The name of the key (eg. "BUTTON1", "1", "CTRL-G")
- **checkOverride**: `boolean?` - if true, override bindings will be checked, otherwise, only default (bindings.xml/SetBinding) bindings are consulted.

**Returns**

- **action**: `string` - action command performed by the binding. If no action is bound to the key, an empty string is returned.

## GetBindingKey

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns the keys bound to the given command.

```lua
key1, key2, ... = GetBindingKey(command)
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Mainline/TutorialFrame.lua:282`):

```lua
local key1, key2 = GetBindingKey(keyData.command);
```

**Arguments**

- **command**: The name of the command to get key bindings for (e.g. MOVEFORWARD, TOGGLEFRIENDSTAB)

**Returns**

(Variable returns)
- **key1**: `string` - The string representation(s) of all the key(s) bound to this command (e.g. W, CTRL-F)
- **key2**: `string`

**Details**

Even though the default Key Binding window only shows up to two bindings for each command, it is actually possible to bind more using SetBinding, and this function will return all of the keys bound to the given command, not just the first two.

## GetBindingText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the string for the given key and prefix. Essentially a specialized getglobal() for bindings.

```lua
text = GetBindingText([key, prefix, abbreviate])
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/PetActionBar.lua:269`):

```lua
local bindingText = GetBindingText(GetBindingKey("BONUSACTIONBUTTON"..self:GetID()));
```

**Arguments**

- **key**: `string?` - The name of the key (e.g. "UP", "SHIFT-PAGEDOWN")
- **prefix**: `string?` - The prefix of the variable name you're looking for.  Usually "KEY_" or "BINDING_NAME_".
- **abbreviate**: `boolean?` - Whether to return an abbreviated version of the modifier keys

**Returns**

- **text**: `string` - The value of the global variable derived from the prefix and key name you specified. For example, "UP" and "KEY_" would return the value of the global variable KEY_UP which is "Up Arrow" in the english locale.  If the global variable doesn't exist for the combination specified, it appears to just return the key name you specified. Modifier key prefixes are stripped from the input and added back in to the output.  The third parameter, if true, causes the function to simply substitute the abbreviations 'c', 'a', 's', and 'st' for the strings CTRL, ALT, SHIFT, and STRG (German client only) in the result.

**Patch changes**

Patch 6.0.2: Added. Replaces the FrameXML version of the same name[https://github.com/Gethe/wow-ui-source/blob/5.2.0/FrameXML/UIParent.lua#L3225]

## GetBonusBarOffset

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the current bonus action bar index (e.g. for the Rogue stealth bar).

```lua
offset = GetBonusBarOffset()
```

**Arguments**

<big>**Returns**</big>
- **offset - Number**: The current bonus action bar index.

**Details**

Certain classes have "bonus action bars" for their class-specific actions, e.g. the various Stance Bars for the Warrior class.  GetBonusBarOffset() returns the index of the current action bar that is being displayed.  Note that simply scrolling through the action bar pages won't change the output; only switching to the different bonus bars.  Each class has their own way of indexing their bonus bars.

  - Warrior**
- Battle Stance: 1
- Defensive Stance: 2
- Berserker Stance: 3

  - Druid**
- Caster: 0
- Cat: 1
- Tree of Life: 2
- Bear: 3
- Moonkin: 4

  - Rogue**
- Normal: 0
- Stealthed: 1

  - Priest**
- Normal: 0
- Shadowform: 1

  - All Characters**
- When Possessing a Target: 5

## GetButtonMetatable

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-02

Returns the metatable used by Button objects.

```lua
metatable = GetButtonMetatable()
```

Blizzard UI call (Forever, `Blizzard_RestrictedAddOnEnvironment/RestrictedFrames.lua:55`):

```lua
local LOCAL_CHECK_Button = CopyTable(GetButtonMetatable().__index);
```

**Returns**

- **metatable**: `table` - The metatable used by Button objects.

**Details**

- The metatable returned by this function is shared between all non-forbidden Button object instances.

**Patch changes**

- Patch 10.1.0: Added.

## GetBuybackItemInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns info for an item that can be bought back from a merchant.

```lua
name, icon, price, quantity = GetBuybackItemInfo(slotIndex)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:417`):

```lua
local buybackName, buybackTexture, buybackPrice, buybackQuantity, buybackNumAvailable, buybackIsUsable, buybackIsBound = GetBuybackItemInfo(numBuybackItems);
```

**Arguments**

- **slotIndex**: `number` - The index of a slot in the merchant's buyback inventory, between 1 and `GetNumBuybackItems()`

**Returns**

- **name**: `string` - The name of the item.
- **icon**: `number` (fileID) - Icon texture of the item.
- **price**: `number` - The price, in copper, it will cost to buy the item(s) back.
- **quantity**: `number` - The quantity of items in the stack.
- **numAvailable**: `number` - The number available.
- **isUsable**: `boolean` - True if the item is usable, false otherwise.

## GetCameraZoom

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the current zoom level of the camera.

```lua
zoom = GetCameraZoom()
```

**Returns**

- **zoom**: `number` - the currently set zoom level

**Details**

Doesn't take camera collisions with the environment into account and will return what the camera *would* be at. If the camera is in motion, the zoom level that is set that frame is used, not the zoom level that the camera is traveling to.

## GetCategoryInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns info for an achievement category.
----

```lua
title, parentCategoryID, flags = GetCategoryInfo(categoryID)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:356`):

```lua
categoryName, parentID, flags = GetCategoryInfo(id);
```

**Arguments**

(Number categoryID)

- **categoryID**: `number`

**Returns**

- **title**: `string` - Title of the category.
- **parentCategoryID**: `number` - id of the parent category or -1 if the category has no parent.
- **flags**: `number` (bitfield)

**Patch changes**

Patch 3.0.2: Added.

## GetCategoryList

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the list of achievement categories.

```lua
idTable = GetCategoryList()
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Mainline/Blizzard_AchievementUI.lua:146`):

```lua
categories = AchievementFrameCategories_MakeCategoryList(GetCategoryList(), "summary"),
```

**Returns**

- **idTable**: `table` - array containing achievement category IDs, in no particular order.

**Patch changes**

Patch 3.0.2: Added.

## GetCategoryNumAchievements

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of achievements for a category.

```lua
total, completed, incompleted = GetCategoryNumAchievements(categoryId[, includeAll])
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Mainline/Blizzard_AchievementUI.lua:1990`):

```lua
local numAchievements, numCompleted, numIncomplete = GetCategoryNumAchievements(categoryID);
```

**Arguments**

- **categoryId**: `number` - Achievement category ID, as returned by `GetCategoryList`.
- **includeAll**: `boolean` - If true-equivalent, include all achievements, otherwise, only includes those currently visible

**Returns**

- **total**: `number` - total number of achievements in the specified category.
- **completed**: `number` - number of completed achievements in the specified category.
- **incompleted**: `number` - number of incompleted achievements in the specified category.

**Patch changes**

Patch 3.0.2: Added.

## GetChannelDisplayInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns info for chat channels and headers in the Chat Pane.

```lua
name, header, collapsed, channelNumber, count, active, category, voiceEnabled, voiceActive = GetChannelDisplayInfo(i)
```

Blizzard UI call (Forever, `Blizzard_Channels/Classic/ChannelFrame.lua:552`):

```lua
local name, header, collapsed, channelNumber, count, active, category, channelType = GetChannelDisplayInfo(id);
```

**Arguments**

- **id**: item id, an integer between 1 and GetNumDisplayChannels() (ChannelFrame can display a combined maximum of 20 channels and headers; see MAX_CHANNEL_BUTTONS and use API GetNumDisplayChannels)
----

**Returns**

- **name**: (*for channels*) channel name (*for headers*) name of the header
- **header**: true if this item is a header (e.g. for category "CHANNEL_CATEGORY_WORLD")
- **collapsed**: (*for headers*) true if subchannels are hidden (header is collapsed)
- **channelNumber**: (*for channels*) channel number
- **count**: (*for channels*) number of players in this channel (*for headers*) number of subchannels beneath this header
- **active**: (*for channels*) true if channel is active (if you leave a city where you were in Trade Channel the channel will remain as inactive)
- **category**: (*for channels*) "CHANNEL_CATEGORY_WORLD", "CHANNEL_CATEGORY_GROUP" or "CHANNEL_CATEGORY_CUSTOM"
- **voiceEnabled**: true if voice is enabled for this channel
- **voiceActive**: true if voice is currently active (someone is speaking)

----
- ***Note***

I didn't test this function in detail. But it looks very powerful and could help keeping an eye on joined channels. 
Just look into ChannelFrame.lua for more information.
__NOTOC__

## GetChannelList

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the list of joined chat channels.

```lua
id, name, disabled, ... = GetChannelList()
```

Blizzard UI call (Forever, `Blizzard_Professions/Blizzard_ProfessionsCrafting.lua:368`):

```lua
local channels = { GetChannelList() };
```

**Returns**

(Variable returns: `id1, name1, disabled1, id2, name2, disabled2, ...`)
- **id**: `number` - channel number
- **name**: `string` - channel name
- **disabled**: `boolean`  - If the channel is disabled, e.g. the Trade channel when you're not in a city.

## GetChannelName

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for a chat channel.

```lua
id, name, instanceID, isCommunitiesChannel = GetChannelName(id or name)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Mainline/Blizzard_AchievementUI.lua:186`):

```lua
local _localID, _channelName, _instanceID, isCommunitiesChannel = GetChannelName(editBox:GetChannelTarget())
```

**Arguments**

- **id**: `number` - Channel ID to query, e.g. 1 for the chat channel currently addressable using /1.
- **name**: `string` - Name of the channel to query, e.g. "Trade - City".

**Returns**

- **id**: `number` - The ID of the channel, or 0 if the channel is not found.
- **name**: `string` - The name of the channel, e.g. "Trade - Stormwind", or nil if the player is not in the queried channel.
- **instanceID**: `number` - Index used to deduplicate channels. Usually zero, unless two channels with the same name exist.
- **isCommunitiesChannel**: `boolean` - True if this is a Blizzard Communities channel, false if not.

**Details**

- Note that querying GetChannelName("Trade - City") may return values which appear to be valid even while the player is not a city. Consider using `GetChannelName((GetChannelName("Trade - City"))) > 0` to check whether you really have access to the Trade channel.

**Patch changes**

Patch 8.0.1: Added `isCommunitiesChannel` return.

## GetChatTypeIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the index for a chat type.

```lua
typeIndex = GetChatTypeIndex(typeCode)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/ChatTypeInfoColors.lua:12`):

```lua
value.id = GetChatTypeIndex(index);
```

**Arguments**

("typeCode")

- **typeCode**: `string` - The type code for the chat type (One of the key values of the **ChatTypeInfo** table).

**Returns**

typeIndex

- **typeIndex**: `number` - The numeric type index for that chat type, used as the ID number for coloring.
----
__NOTOC__

## GetChatWindowChannels

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns subscribed channels for a chat window.

```lua
name1, zone1, name2, zone2, ... = GetChatWindowChannels(frameId)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Mainline/ChatFrameOverrides.lua:130`):

```lua
self:RegisterForChannels(GetChatWindowChannels(self:GetID()));
```

**Arguments**

(frameId)

- **frameId**: `number` - The frame number of the chat frame to be queried (starts at 1).

**Returns**

name1, zone1, name2, zone2, ...

- **name1**: `string` - The name to display for the first channel.
- **zone1**: `number` - The 'zone channel' number for the first channel. Has a value of 0 for non-zone channels, and a non-zero value for zone channels (such as Trade, General)
- **name2**: `string` - The name to display for the second channel.
- **zone2**: `number` - The 'zone channel' number for the second channel. Has a value of 0 for non-zone channels, and a non-zero value for zone channels (such as Trade, General)

## GetChatWindowInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns info for a chat window.

```lua
name, fontSize, r, g, b, alpha, shown, locked, docked, uninteractable = GetChatWindowInfo(frameIndex)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Mainline/FloatingChatFrame.lua:461`):

```lua
local name, size, r, g, b, a, isShown, isLocked, isDocked, isUninteractable = GetChatWindowInfo(id);
```

**Arguments**

(frameIndex)

- **frameIndex**: `number` - The index of the chat window to get information for (starts at 1).

**Returns**

name, fontSize, r, g, b, alpha, shown, locked, docked, uninteractable

- **name**: `string` - The name of the chat window, or an empty string for its default name.
- **fontSize**: `number` - The font size for the window.
- **r**: `number` - The red component of the window's background color (0.0 - 1.0);
- **g**: `number` - The green component of the window's background color (0.0 - 1.0);
- **b**: `number` - The blue component of the window's background color (0.0 - 1.0);
- **alpha**: `number` - The alpha level (opacity) of the window background (0.0 - 1.0);
- **shown**: `number` - 1 if the window is shown, 0 if it is hidden.
- **locked**: `number` - 1 if the window is locked in place, 0 if it is movable.
- **docked**: `number` - 1 to NUM_CHAT_WINDOWS; Index Order of docked tab EG: General = 1, Combat Log = 2. nil if floating.

**Details**

- Retrieves Chat Window configuration information. This is what FrameXML uses to know how to display the actual windows. This configuration information is set via the SetChatWindow...() family of functions which causes the "UPDATE_CHAT_WINDOWS" event to fire. FrameXML calls GetChatWindowInfo() when it receives this event.
- 'frameIndex' can be any chat window index between 1 and NUM_CHAT_WINDOWS. '1' is the main chat window.

## GetChatWindowMessages

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns subscribed message types for a chat window.

```lua
type1, ... = GetChatWindowMessages(index)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Mainline/ChatFrameOverrides.lua:129`):

```lua
self:RegisterForMessages(GetChatWindowMessages(self:GetID()));
```

**Arguments**

- **index**: `number` - Chat window index, ascending from 1.

**Returns**

- **type1, ...**: `string` - Chat type received by the window.

## GetClassInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Returns information about a class.

```lua
className, classFile, classID = GetClassInfo(classID)
```

Blizzard UI call (Forever, `Blizzard_Collections/Classic/Blizzard_HeirloomCollection.lua:178`):

```lua
local classDisplayName, classTag, classID = GetClassInfo(index);
```

**Arguments**

- **classID**: `number` : ClassId - Ranging from 1 to `GetNumClasses()`

**Returns**

- **className**: `string` - Localized name, e.g. `"Warrior"` or `"Guerrier"`.
- **classFile**: `string` - Locale-independent name, e.g. `"WARRIOR"`.
- **classID**: `number` : ClassId

**Details**

- Returns `nil` for classes that don't exist in Classic.

**Patch changes**

Patch 5.0.4: Added.

## GetClickFrame

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the frame registered with the given object name.

```lua
frame = GetClickFrame(name)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:738`):

```lua
local button = GetClickFrame(name);
```

**Arguments**

- **name**: `string` - The name of the frame to obtain.

**Returns**

- **frame**: `table?` - The table handle to the named frame if it exists, else nil.

**Details**

- This function acts as a secure cache for frame name to object lookups. The first call to this function will cache the frame object registered assigned to `name` in the global namespace, and all subsequent calls thereafter will return the same frame even if the global is later replaced.
- This function will not cache frame objects if the queried name does not match their actual object name as returned by UIObject:GetName().
- If called securely, this function returns the frame to the caller untainted.

**Patch changes**

Patch 2.4.3: Added.

## GetCoinIcon

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Returns the path to the texture used for a given amount of money.
----
- ***Arguments***
(amount)
- **amount**: `number` - amount of money in copper
----
- ***Returns***
texturePath
- **texturePath**: `string` - Path to icon used for the amount of money.
----
- ***Details***
Currently returns "Interface/Icons/INV_Misc_Coin_XX", where XX ranges from 01 to 06. Respectively, these correspond to 
- **01, 02 - Gold coins (loose and stack)**
- **03, 04 - Silver coins (loose and stack)**
- **05, 06 - Copper coins (loose and stack)**
These are not the same icons used in a standard money frame (e.g., under your main backpack), instead these are the
ones used in loot frames.

```lua
texturePath = GetCoinIcon(amount)
```

## GetCoinText

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-14

Breaks up an amount of money into gold/silver/copper.

```lua
formattedAmount = GetCoinText(amount [, separator])
```

**Arguments**

- **amount**: `number` - the amount of money in copper (for example, the return value from GetMoney)
- **separator**: `string?` - a string to insert between the formatted amounts of currency, if there is more than one type

**Returns**

- **formattedAmount**: `string` - a (presumably localized) string suitable for printing or displaying

## GetCoinTextureString

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-20

Breaks up an amount of money into gold/silver/copper with icons.

```lua
formattedAmount = GetCoinTextureString(amount [, fontHeight])
```

**Arguments**

- **amount**: `number` - the amount of money in copper (for example, the return value from GetMoney)
- **fontHeight**: `number?` - the height of the coin icon; if not specified, defaults to 14.

**Returns**

- **formattedAmount**: `string` - a string suitable for printing or displaying.

## GetCompanionCooldown

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-11

Returns cooldown information about the companions you have.

```lua
startTime, duration, isEnabled = GetCompanionCooldown("type", id)
```

Blizzard UI call (Era, `Blizzard_CharacterFrame/Wrath/PetPaperDollFrame.lua:336`):

```lua
local start, duration, enable = GetCompanionCooldown(PetPaperDollFrameCompanionFrame.mode, offset + button:GetID());
```

**Arguments**

- **type**: String (companionType) - Type of the companion being queried ("CRITTER" or "MOUNT")
- **id**: Number - The slot id to query (starts at 1).

**Returns**

- **start**: Number - the time the cooldown period began, based on `GetTime()`.
- **duration**: Number - the duration of the cooldown period.
- **isEnabled**: Number - 1 if the companion has a cooldown.

**Patch changes**

- Patch 5.2.0: `C_PetJournal.GetPetCooldownByGUID` added to return battle pet companion cooldown information.
- Patch 5.0.4: Removed.
- Patch 3.0.2: Added.

## GetCompanionInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-06

Returns info for a companion.

```lua
creatureID, creatureName, creatureSpellID, icon, issummoned, mountType = GetCompanionInfo(type, id)
```

Blizzard UI call (Era, `Blizzard_CharacterFrame/Wrath/PetPaperDollFrame.lua:160`):

```lua
local creatureID, creatureName, spellID, icon, active = GetCompanionInfo(PetPaperDollFrameCompanionFrame.mode, selected);
```

**Arguments**

- **type**: `string` - Companion type to query: "CRITTER" or "MOUNT".
- **id**: `number` - Index of the slot to query. Starting at 1 and going up to GetNumCompanions("type").

**Returns**

- **creatureID**: `number` - The NPC ID of the companion.
- **creatureName**: `string` - The name of the companion.
- **creatureSpellID**: `number` - The spell ID to cast the companion.  This is not passed to `CallCompanion`, but can be used with, e.g., `GetSpellInfo`.
- **icon**: `string` - The texture of the icon for the companion.
- **issummoned**: `boolean` - 1 if the companion is summoned, nil if it's not.
- **mountType**: `number` - Bitfield for air/ground/water mounts
 0x1: Ground 
 0x2: Can fly
 0x4: ? (set for most mounts)
 0x8: Underwater
 0x10: Can jump (turtles cannot)

**Details**

- The indices are *unstable*: you may not rely on the `("type", id)` mapping to the same companion after an arbitrary amount of time, even if the player does not learn/unlearn any companions during the period.
- Generally, the indices are ordered alphabetically, though this order may be violated during the initial loading process and upon zoning.

**Patch changes**

Patch 7.0.3: Deprecated (possibly earlier) in favor of `C_MountJournal.GetMountInfoByID`.
Patch 5.0.3: Companions are now account-wide. This function only returns information about non-combat companions (battle pets) your character had acquired before the account-wide merge, as well as *all* mounts. For information about battle pets, use the C_PetJournal API.
Patch 3.0.2: Added.

## GetComparisonStatistic

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the specified statistic from the comparison player unit.

```lua
value = GetComparisonStatistic(achievementID)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Mainline/Blizzard_AchievementUI.lua:3148`):

```lua
friendQuantity = GetComparisonStatistic(id);
```

**Arguments**

- **achievementID**: `number` - The ID of the Achievement.

**Returns**

- **value**: `string` - The value of the requested Statistic from the comparison unit.

**Patch changes**

Patch 3.0.2: Added.

## GetCraftDescription

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

This command returns a string description of what the current craft does.

```lua
craftDescription = GetCraftDescription(index)
```

Blizzard UI call (Era, `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:359`):

```lua
if ( GetCraftDescription(id) ) then
```

**Arguments**

- **index**: `number` - Number from 1 to X number of total crafts, where 1 is the top-most craft listed.

**Returns**

- **craftDescription**: `string` - Returns, for example, "Permanently enchant a two handed melee weapon to grant +25 Agility."

**Patch changes**

Patch 3.0.2: Removed.

## GetCraftDisplaySkillLine

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

This command retrieves displayable information for the current craft.

```lua
name, rank, maxRank = GetCraftDisplaySkillLine()
```

Blizzard UI call (Era, `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:136`):

```lua
local name, rank, maxRank = GetCraftDisplaySkillLine();
```

**Returns**

- **name**: `string` - The name of the active craft, or `nil` if the current craft has no displayable name.  Also `nil` if there are no active crafting windows.

- **rank**: `number` - The player's current rank for the named craft, if applicable.

- **maxRank**: `number` - The maximum rank for the named craft, if applicable.

**Details**

The two crafts, Beast Training and Enchanting, have a slightly different UI: the latter has a blue progress bar at the top of the window indicating the player's rank while the former does not.  Accordingly, this function returns `nil` when the Beast Training window is open, while all return values should be valid when the Enchanting window is open.

**Patch changes**

Patch 3.0.2: Removed.

## GetCraftInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

```lua
craftName, craftSubSpellName, craftType, numAvailable, isExpanded, trainingPointCost, requiredLevel = GetCraftInfo(index)
```

Blizzard UI call (Era, `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:196`):

```lua
craftName, craftSubSpellName, craftType, numAvailable, isExpanded, trainingPointCost, requiredLevel = GetCraftInfo(craftIndex);
```

**Arguments**

- **index**: `number` - 1 to GetNumCrafts()

**Returns**

- **craftName**: Name of the item you can craft

- **craftSubSpellName**

- **craftType**: `string` - "header" or how hard it is to create the item; trivial, easy, medium or optimal.

- **numAvailable**: This is the number of items you can create with the reagents you have in your inventory (the number is also shown in the UI).

- **isExpanded**: Only applies to headers. Indicates whether they are expanded or contracted.  Nil if not applicable.

- **trainingPointCost**: This is the number of training points needed to train this skill if at a trainer. Nil if the craft window is not a trainer.

- **requiredLevel**: The required level to train this skill if at a trainer. Nil if the craft window is not a trainer.

**Patch changes**

Patch 3.0.2: Removed.

## GetCraftItemLink

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns an itemLink for the specified trade skill item in the current active trade skill.

```lua
itemLink = GetCraftItemLink(index)
```

Blizzard UI call (Era, `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:511`):

```lua
HandleModifiedItemClick(GetCraftItemLink(GetCraftSelectionIndex()));
```

**Arguments**

- **index**: `number` - The index of the item in the current active trade skill.

**Returns**

- **"itemLink"**: itemLink - the corresponding item link for that item or
nil, if the index is invalid or there is no active trade skill.

**Details**

This function works with the trade skill which is currently active. Initially there is no active trade skill. A trade skill becomes active when a trade skill window is opened, for instance.
 Note that not all trade skills will change the active trade skill for this function. Only these which can generate chat links for a single trade skill, will change the active setting (not to be mixed up with item links for crafted items). At the moment this is only the enchanting trade skill window.

**Patch changes**

Patch 3.0.2: Removed.

## GetCraftName

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Gets the name displayed on the craft window.

```lua
craftName = GetCraftName()
```

Blizzard UI call (Era, `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:120`):

```lua
CraftFrameTitleText:SetText(GetCraftName());
```

**Returns**

- **craftName**: `string` - It appears to return the localized name of for Enchanting, Poisons for Rogues, and Cooking?

**Patch changes**

Patch 3.0.2: Removed, Crafting API was absorbed into Tradeskill API

## GetCraftNumReagents

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

This command tells the caller how many reagents are required for said craft.

```lua
numRequiredReagents = GetCraftNumReagents(index)
```

Blizzard UI call (Era, `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:377`):

```lua
local numReagents = GetCraftNumReagents(id);
```

**Arguments**

- **index**: Numeric. Number from 1 to X, where X is the total number of possible crafts.

**Returns**

- **numRequiredReagents**: Integer. This is the number of required reagents for said craft. ie, 4 (for any craft that requires 4 reagents to perform...)

**Patch changes**

Patch 3.0.2: Removed.

## GetCraftReagentInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

This command tells the caller which the name of the reagent, path to the used texture, number of required reagents, and number of said reagents that the caller currently has in their bags.

```lua
name, texturePath, numRequired, numHave = GetCraftReagentInfo(index, n)
```

Blizzard UI call (Era, `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:380`):

```lua
local reagentName, reagentTexture, reagentCount, playerReagentCount = GetCraftReagentInfo(id, i);
```

**Arguments**

- **index**: `number` - starting at 1 going down to X number of possible crafts, where 1 is the top-most listed craft.
- **n**: `number` - starting at 1 to X, where X is the total number of reagents said craft requires.

**Returns**

- **name**: Name of the reagent required. ie, "Large Brilliant Shard"
- **texturePath**: Path to the required item texture. ie, "Interface\Icons\INV_Enchant_ShardBrilliantLarge"
- **numRequired**: Numeric. Number of total required reagents.
- **numHave**: Numeric. Number of total required reagents that the user has on them currently.

**Patch changes**

Patch 3.0.2: Removed.

## GetCraftReagentItemLink

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

This command returns a required reagent (as an itemLink) for a specific craftable item from the currently visible tradeskill window.

```lua
reagentLink = GetCraftReagentItemLink(index, n)
```

**Arguments**

- **index**: `number` - index of the requested craft recipe, where 1 is the top-most listed recipe.
- **n**: `number` - index of the Nth reagent for the recipe, where 1 is the first reagent.

**Returns**

- **reagentLink**: `string` - itemLink for the requested reagent.

**Details**

- If you specify an invalid index, nil is returned.
- If there is no visible tradeskill window, nil is returned.

**Patch changes**

Patch 3.0.2: Removed.

## GetCraftRecipeLink

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the EnchantLink for a craft.

```lua
link = GetCraftRecipeLink(index)
```

**Arguments**

- **index**: `number` - The index of the item in the current active trade skill.

**Returns**

- **link**: `string` - An EnchantLink (color coded with href) which can be included in chat messages to show the reagents and the items the craft creates.

**Details**

This function works with the trade skill which is currently active and only the trade skills that use the CraftFrame, not the TradeSkillFrame. Initially there is no active trade skill. A trade skill becomes active when a trade skill window is opened, for instance.
 Note that not all trade skills will change the active trade skill for this function. At the moment only enchanting and hunter's train-pet window use CraftFrame. Use GetTradeSkillRecipeLink for the other professions.

**Patch changes**

Patch 3.0.2: Removed.

## GetCraftSkillLine

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

This command tells the caller which, if any, crafting window is currently open.

```lua
currentCraftingWindow = GetCraftSkillLine(n)
```

**Arguments**

- **n**: `number` - Not sure how this is used, but any number greater than zero seems to behave identically.  Passing zero always results in a `nil` return value.

**Returns**

- **currentCraftingWindow**: `string` - The name of the currently opened crafting window, or `nil` if no crafting window is open.  This will be one of "Enchanting" or "Beast Training".

**Details**

This function is not quite the same as GetCraftDisplaySkillLine().  The latter returns `nil` in case the Beast Training window is open, while the current function returns "Beast Training".

**Patch changes**

Patch 3.0.2: Removed.

## GetCraftSpellFocus

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

```lua
catalystName, number1 = GetCraftSpellFocus(index)
```

Blizzard UI call (Era, `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:415`):

```lua
local requiredTotems = BuildColoredListString(GetCraftSpellFocus(id));
```

**Arguments**

- **index**: `number` - 1 to GetNumCrafts()

**Returns**

When called while the enchanting screen is open, this function returns which rod is required, if any. I don't know whether this function also applies to other types of crafts or spells.

Returns two values when a rod is required: a string that contains the name of the rod, and the number "1". I don't know what the "1" means.

Returns nil if no rods are required.

**Patch changes**

Patch 3.0.2: Removed.

## GetCurrencyLink

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-10

Get the currencyLink for the specified currencyID.

```lua
currencyLink = GetCurrencyLink(currencyID,currencyAmount)
```

Blizzard UI call (Era, `Blizzard_UIPanelTemplates/Classic/UIPanelTemplates.lua:204`):

```lua
fixedLink = GetCurrencyLink(linkID);
```

**Arguments**

- **currencyID**: Integer - currency index - see table at `GetCurrencyInfo` for a list
- **currencyAmount**: Integer - currency amount

**Returns**

- **currencyLink**: String - The currency link (similar to itemLink) for the specified index (e.g. "|cffa335ee|Hcurrency:396:0|h[Valor Points]|h|r" for Valor Points) or nil if the index is for a header.

## GetCurrencyListInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-10

Returns information about an entry in the currency list.

```lua
name, isHeader, isExpanded, isUnused, isWatched, count, icon, maximum, hasWeeklyLimit, currentWeeklyAmount, unknown, itemID = GetCurrencyListInfo(index)
```

Blizzard UI call (Era, `Blizzard_TokenUI/Blizzard_TokenUI.lua:71`):

```lua
name, isHeader, isExpanded, isUnused, isWatched, count, icon, maxQuantity, maxEarnable, quantityEarned, isTradeable, itemID = GetCurrencyListInfo(index);
```

**Arguments**

- **id**: Number - index, ascending from 1 to `GetCurrencyListSize()`.

**Returns**

- **name**: String - localized currency (or currency header) name.
- **isHeader**: Boolean - true if this entry is a header, false otherwise.
- **isExpanded**: Boolean - true if this entry is an expanded header, false otherwise.
- **isUnused**: Boolean - true if this entry is a currency marked as unused, false otherwise.
- **isWatched**: Boolean - true if this entry is a currency currently displayed on the backpack, false otherwise.
- **count**: Number - amount of this currency in the player's possession (0 for headers).
- **icon**: String - path to the icon texture for item-based currencies, invalid for arena/honor points.
- **maximum**: Number - 0 if this currency has no limit, otherwise integer value with 2 extra zeros (e.g. 400000 = 4000.00 as in Justice Points and Honor Points)
- **hasWeeklyLimit**: Number - 1 if this currency has a weekly limit (Valor Points), nil otherwise
- **currentWeeklyAmount**: Number - amount of this currency obtained for the current week, nil otherwise
- **unknown**: unknown - possible deprecated slot for itemID? All known cases return nil
- **itemID**: Number - item ID corresponding to this item-based currency, invalid for arena/honor points.

**Details**

- Information about currencies under collapsed headers is available; it is up to the UI code to respect the isExpanded flag.
- Indices are generally based on localized alphabetic order.
- The headers "contain" all currencies with index greater than theirs until the next header. This is not a nested structure.
- Marking a currency as unused alters its index, as the currency is moved down the list to fit under an "Unused" header.

## GetCurrencyListSize

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-10

Returns the number of entries in the currency list.

```lua
listSize = GetCurrencyListSize();
```

Blizzard UI call (Era, `Blizzard_ActionBar/Classic/MainMenuBar.lua:35`):

```lua
for index=1, GetCurrencyListSize() do
```

**Returns**

- **listSize**: Number - number of entries in the player's currency list.

## GetCurrentArenaSeason

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns the current arena season.

```lua
season = GetCurrentArenaSeason()
```

Blizzard UI call (Forever, `Blizzard_InspectUI/Camelot/InspectPVPFrame.lua:116`):

```lua
self.currentSeason = GetCurrentArenaSeason();
```

**Returns**

- **season**: `number` - Current arena season.
----

**Details**

Returns the current arena season, as of Patch 2.3.0 this returns 3.

Returns 0 when there is no active season.

## GetCurrentBindingSet

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns if either account or character-specific bindings are active.

```lua
which = GetCurrentBindingSet()
```

Blizzard UI call (Forever, `Blizzard_QuickKeybind/QuickKeybind.lua:143`):

```lua
local isCharacterSet = GetCurrentBindingSet() == Enum.BindingSet.Character;
```

**Returns**

- **which**: `number` - One of the following values:
- **ACCOUNT_BINDINGS = 1**: indicates that account-wide bindings are currently active.
- **CHARACTER_BINDINGS = 2**: indicates that per-character bindings are currently active.

**Details**

- The return value of this function depends on the last call to `SaveBindings`.

## GetCurrentGraphicsAPI

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-06-15

Returns the currently selected graphics API.

```lua
gxAPI = GetCurrentGraphicsAPI()
```

Blizzard UI call (Forever, `Blizzard_SettingsDefinitions_Shared/Graphics.lua:1363`):

```lua
local currentApiCvar = GetCurrentGraphicsAPI();
```

**Returns**

- **graphicsAPI**: `gxAPI` - Can be any of; D3D12, D3D11, D3D11_LEGACY, *gll* or *opengl*

## GetCurrentLevelSpells

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-05-19

Needs summary.

```lua
id = GetCurrentLevelSpells(level)
```

Blizzard UI call (Era, `Blizzard_LevelUpDisplay/Cata/LevelUpDisplay.lua:353`):

```lua
local spells = {GetCurrentLevelSpells(self.level)};
```

**Arguments**

For the level you put in, it returns the ID of the spell that will become available.

**Returns**

The ID of the spell you will learn at that level.

## GetDeathRecapLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns a chat link for a specific death.

```lua
recapLink = GetDeathRecapLink(recapID)
```

**Arguments**

- **recapID**: `number` - The specific death to view, from 1 to the most recent death.

**Returns**

- **events**: `string` : deathLink

**Patch changes**

Patch 6.1.0: Added

## GetDefaultLanguage

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the character's default language.

```lua
language, languageID = GetDefaultLanguage()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Mainline/ChatFrameMenuButton.lua:195`):

```lua
local defaultLanguage, defaultLanguageId = GetDefaultLanguage();
```

**Returns**

- **language**: `string` - The player's default language, usually the faction's common language (i.e. "Common" and "Orcish").
- **languageID**: `number` : LanguageID

## GetDetailedItemLevelInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns detailed item level info.

```lua
effectiveILvl, isPreview, baseILvl = GetDetailedItemLevelInfo(itemID or itemString or itemName or itemLink)
```

**Arguments**

One of the following four ways to specify which item to query:
- **itemId**: `number` - Numeric ID of the item. e.g. 30234 for Nordrassil Wrath-Kilt
- **itemName**: `string` - Name of an item owned by the  player at some point during this play session, e.g. "Nordrassil Wrath-Kilt".
- **itemString**: `string` - A fragment of the itemString for the item, e.g. "item:30234:0:0:0:0:0:0:0" or "item:30234".
- **itemLink**: `string` - The full itemLink.

**Returns**

- **effectiveILvl**: `number` - same as in tooltip.
- **isPreview**: `boolean` - True means it would have a + in the tooltip, a minimal level for item used in loot preview in encounter journal
- **baseILvl**: `number` - base item level

**Details**

effectiveLevel:
- matches all the upgrades (WF/TF) applied to item
- does not show scaling down in timewalking instances - i.e. matches number in parenthesis in tooltip
- does not show correct item level for artifact off-hand items - it always stays as 750 instead of matching main hand

**Patch changes**

Patch 7.1.0: Added.

## GetEclipseDirection

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Indicates which Eclipse state the player is moving towards.

```lua
direction = GetEclipseDirection()
```

Blizzard UI call (Era, `Blizzard_UnitFrame/Cata/EclipseBarFrame.lua:95`):

```lua
local direction = GetEclipseDirection();
```

**Returns**

- **direction**
 String - which Eclipse state the player is moving towards:
* "moon"
* "sun"
* "none"

**Details**

If the player is a Balance-specialized Druid, this function returns either "moon" or "sun". If the player is not specialized into the Balance talent tree, or is not a Druid, this function returns "none".

It is unknown at this time whether the return values from this function are localized.

Note that the return value from this function indicates which Eclipse state the player is heading toward, not which Eclipse state the player is currently in, if any.

In the game's default UI, the value returned by this function corresponds with the direction the pointer on the player's Eclipse Bar is facing.

**Patch changes**

Patch 7.0.3: Removed.

## GetEditBoxMetatable

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-02

Returns the metatable used by EditBox objects.

```lua
metatable = GetEditBoxMetatable()
```

Blizzard UI call (Forever, `Blizzard_SharedXML/Shared/InputBox/InputBoxTemplates.lua:318`):

```lua
GetEditBoxMetatable().__index.SetEnabled(self, enable);
```

**Returns**

- **metatable**: `table` - The metatable used by EditBox objects.

**Details**

- The metatable returned by this function is shared between all non-forbidden EditBox object instances.

**Patch changes**

- Patch 10.1.0: Added.

## geterrorhandler

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns the currently set error handler.

```lua
handler = geterrorhandler()
```

Blizzard UI call (Forever, `Blizzard_PrintHandler/Blizzard_PrintHandler.lua:88`):

```lua
local func = geterrorhandler();
```

**Returns**

- **handler**: `function` - The current error handler. Receives a message as an argument, normally a string that is the second return value from `pcall()`.

## GetExtraBarIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the action bar page containing the extra bar/button.

```lua
extraPage = GetExtraBarIndex()
```

**Returns**

- **extraPage**: `number` - index of the action bar page containing the extra action button.

**Patch changes**

Patch 4.3.0: Added.

## GetFactionInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-03

Returns info for a faction.

```lua
= GetFactionInfo(factionIndex)
= GetFactionInfoByID(factionID)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/ReputationFrame.lua:40`):

```lua
local name, description, standingID, barMin, barMax, barValue, atWarWith, canToggleAtWar, isHeader, isCollapsed, hasRep, isWatched, isChild, factionID, hasBonusRepGain, canBeLFGBonus = GetFactionInfo(factionIndex);
```

**Returns**

- **1. name**: `string` - Name of the faction
- **2. description**: `string` - Description as shown in the detail pane that appears when you click on the faction row
- **3. standingID**: `number` - StandingId representing the current standing (eg. 4 for Neutral, 5 for Friendly).
- **4. barMin**: `number` - Minimum reputation since beginning of Neutral to reach the current standing.
- **5. barMax**: `number` - Maximum reputation since the beginning of Neutral before graduating to the next standing.
- **6. barValue**: `number` - Total reputation earned with the faction versus 0 at the beginning of Neutral.
- **7. atWarWith**: `boolean` - True if the player is at war with the faction
- **8. canToggleAtWar**: `boolean` - True if the player can toggle the "At War" checkbox
- **9. isHeader**: `boolean` - True if the faction is a header (collapsible group title)
- **10. isCollapsed**: `boolean` - True if the faction is a header **and** is currently collapsed
- **11. hasRep**: `boolean` - True if the faction is a header **and** has its own reputation (eg. The Tillers)
- **12. isWatched**: `boolean` - True if the "Show as Experience Bar" checkbox for the faction is currently checked
- **13. isChild**: `boolean` - True if the faction is a second-level header (eg. Sholazar Basin) **or** is the child of a second-level header (eg. The Oracles)
- **14. factionID**: `number` - Unique FactionID.
- **15. hasBonusRepGain**: `boolean` - True if the player has purchased a Grand Commendation to unlock bonus reputation gains with this faction
- **16. canSetInactive**: `boolean`

**Patch changes**

Patch 9.1.5: Changed `canBeLFGBonus` return value to `canSetInactive`.
Patch 5.2.0: Added new return values: *hasBonusRepGain*, *canBeLFGBonus*
Patch 5.0.4: Added new return value: *factionID*

## GetFactionInfoByID

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-03

Returns info for a faction.

```lua
= GetFactionInfo(factionIndex)
= GetFactionInfoByID(factionID)
```

Blizzard UI call (Era, `Blizzard_QuestChoice/Blizzard_QuestChoice.lua:144`):

```lua
factionName = format(REWARD_REPUTATION, GetFactionInfoByID(factionID));
```

**Returns**

- **1. name**: `string` - Name of the faction
- **2. description**: `string` - Description as shown in the detail pane that appears when you click on the faction row
- **3. standingID**: `number` - StandingId representing the current standing (eg. 4 for Neutral, 5 for Friendly).
- **4. barMin**: `number` - Minimum reputation since beginning of Neutral to reach the current standing.
- **5. barMax**: `number` - Maximum reputation since the beginning of Neutral before graduating to the next standing.
- **6. barValue**: `number` - Total reputation earned with the faction versus 0 at the beginning of Neutral.
- **7. atWarWith**: `boolean` - True if the player is at war with the faction
- **8. canToggleAtWar**: `boolean` - True if the player can toggle the "At War" checkbox
- **9. isHeader**: `boolean` - True if the faction is a header (collapsible group title)
- **10. isCollapsed**: `boolean` - True if the faction is a header **and** is currently collapsed
- **11. hasRep**: `boolean` - True if the faction is a header **and** has its own reputation (eg. The Tillers)
- **12. isWatched**: `boolean` - True if the "Show as Experience Bar" checkbox for the faction is currently checked
- **13. isChild**: `boolean` - True if the faction is a second-level header (eg. Sholazar Basin) **or** is the child of a second-level header (eg. The Oracles)
- **14. factionID**: `number` - Unique FactionID.
- **15. hasBonusRepGain**: `boolean` - True if the player has purchased a Grand Commendation to unlock bonus reputation gains with this faction
- **16. canSetInactive**: `boolean`

**Patch changes**

Patch 9.1.5: Changed `canBeLFGBonus` return value to `canSetInactive`.
Patch 5.2.0: Added new return values: *hasBonusRepGain*, *canBeLFGBonus*
Patch 5.0.4: Added new return value: *factionID*

## GetFilteredAchievementID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the ID of a filtered achievement by index.

```lua
achievementID = GetFilteredAchievementID(index)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Mainline/Blizzard_AchievementUI.lua:3572`):

```lua
local achievementID = GetFilteredAchievementID(index);
```

**Arguments**

- **index**: `number` - The index of the filtered achievement to return the ID of, between 1 and `GetNumFilteredAchievements()`.

**Returns**

- **achievementID**: `number` - The ID of an achievement.

**Patch changes**

Patch 7.0.3: Added.

## GetFirstBagBankSlotIndex

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the index of the first bag slot within the bank container.

```lua
index = GetFirstBagBankSlotIndex()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/BankFrame.lua:266`):

```lua
BankFrameItemButton_UpdateLocked(BankSlotsFrame["Bag"..(slot-GetFirstBagBankSlotIndex())]);
```

**Returns**

- **index**: `number` - The slot index of the first bank bag.

**Details**

- This function was added to resolve an inconsistency with the value of the `NUM_BANKGENERIC_SLOTS` constant and the actual slot index assigned to the first bank bag. On Classic Era, this constant is defined as `24` matching the number of displayed item slots in the bank frame, however bag slots start at index `28` as they do on Burning Crusade Classic.

## GetFirstTradeSkill

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Returns the index of the first non-header trade skill entry.

```lua
skillId = GetFirstTradeSkill()
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:41`):

```lua
TradeSkillFrame_SetSelection(GetFirstTradeSkill());
```

**Arguments**

()

**Returns**

skillId

- **skillId**: `number` - The ID of the first visible non-header trade skill entry.

## GetFlyoutInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Describes an action bar flyout.

```lua
name, description, numSlots, isKnown = GetFlyoutInfo(flyoutID)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/SpellFlyout.lua:295`):

```lua
local _, _, numSlots, isKnown = GetFlyoutInfo(flyoutID);
```

**Arguments**

- **flyoutID**: `number`

**Returns**

- **name**: `string` - Title line in the tooltip.
- **description**: `string` - Second line in the tooltip.
- **numSlots**: `number` - Maximum number of slots contained in the flyout, accessed with `GetFlyoutSlotInfo()`.
- **isKnown**: `boolean`

## GetFlyoutSlotInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-11-23

Describes an action bar flyout slot.

```lua
flyoutSpellID, overrideSpellID, isKnown, spellName, slotSpecID = GetFlyoutSlotInfo(flyoutID, slot)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/SpellFlyout.lua:313`):

```lua
local spellID, overrideSpellID, isKnownSlot, spellName, slotSpecID = GetFlyoutSlotInfo(flyoutID, i);
```

**Arguments**

- **flyoutID**: `number` - The second return value of `GetSpellBookItemInfo()` or `GetActionInfo()`.
- **slot**: `number`

**Returns**

- **flyoutSpellID**: `number`
- **overrideSpellID**: `number`
- **isKnown**: `boolean`
- **spellName**: `string`
- **slotSpecID**: `number`

**Details**

- The in-game error handler erroneously describes only two return values when there are at least five.

**Patch changes**

Patch 5.0.4: Several return values added.
Patch 4.0.1: Added.

## GetFontStringMetatable

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-02

Returns the metatable used by FontString objects.

```lua
metatable = GetFontStringMetatable()
```

Blizzard UI call (Forever, `Blizzard_UnitFrame/Shared/UnitFrameUtil.lua:130`):

```lua
local FontStringMetatable = CopyTable(GetFontStringMetatable().__index);
```

**Returns**

- **metatable**: `table` - The metatable used by FontString objects.

**Details**

- The metatable returned by this function is shared between all non-forbidden FontString object instances.

**Patch changes**

- Patch 10.1.0: Added.

## GetFrameMetatable

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-02

Returns the metatable used by Frame objects.

```lua
metatable = GetFrameMetatable()
```

Blizzard UI call (Forever, `Blizzard_FrameXML/SecureTemplates.lua:4`):

```lua
local LOCAL_CHECK_Frame = CopyTable(GetFrameMetatable().__index);
```

**Returns**

- **metatable**: `table` - The metatable used by Frame objects.

**Details**

- The metatable returned by this function is shared between all non-forbidden Frame object instances.

**Patch changes**

- Patch 10.1.0: Added.

## GetFramesRegisteredForEvent

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns all frames registered for the specified event, in dispatch order.

```lua
frame1, frame2, ... = GetFramesRegisteredForEvent(event)
```

**Arguments**

- **event**: `string` - Event for which to return registered frames, e.g. "PLAYER_LOGOUT"

**Returns**

- **frame1, ...**: Widget - widget registered for the specified event.

**Details**

- The first frame returned will be the first to receive the given event, and likewise the last returned will receive the event last.  A frame can be moved to the end of this event list order by unregistering and then reregistering for the event.
- Currently, frames registered via `Frame:RegisterAllEvents` will be returned before all other frames, but they will actually receive events last (as they are used to profile the normal frames' handlers). This suggests that the above ordering is not always reliable. (Last checked 8.3.7)

**Patch changes**

Patch 2.3.0: Added.

## GetGlyphClearInfo

**Versions:** MoP `[----M]` · Wowpedia page edited 2020-04-04

Returns information about the current cost of removing a glyph.

```lua
name, count, icon, spellId, cost = GetGlyphClearInfo()
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/Cata/StaticPopupGlyphs.lua:14`):

```lua
local name, count, _, _, cost = GetGlyphClearInfo();
```

**Returns**

- **name**: String - Reagent item name.
- **count**: Number - Amount of the reagent the player currently has available.
- **icon**: String - Reagent texture path.
- **spellId**: Number - Spell ID of the spell removing a glyph.
- **cost**: Number - Amount of the reagent required to remove a glyph.

## GetGlyphInfo

**Versions:** MoP `[----M]` · Wowpedia page edited 2020-04-04

__NOTOC__
Returns the information about glyphs

```lua
name, glyphType, isKnown, icon, glyphId, glyphLink, spec, specMatches, excluded = GetGlyphInfo(index)
```

Blizzard UI call (Era, `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:258`):

```lua
local name, glyphType, isKnown, icon, glyphID, _, subText = GetGlyphInfo(index);
```

**Arguments**

- **index**: Number - Index of glyph as is shown in the glyph panel, ascending from 1.

**Returns**

- **name**: String - The name of the glyph or "header" if a header
- **glyphType**: Number - Type of the glyph (1 - Major, 2 - Minor)
- **isKnown**: Boolean - True if the player has learned the glyph in question or a filter index if a header
- **icon**: Texture for glyph button widget or nil if a header
- **glyphId**: Number - the id of the glyph or nil if a header
- **glyphLink**: String - the link of the selected glyph or nil if a header
- **spec**: String - the specialization that the glyph is specific to or nil if applicable to all specializations
- **specMatches**: Boolean - True if the glyph is usable in player's current specialization
- **excluded**: Boolean - True if player is using another glyph that is exclusive with the glyph in question

## GetGlyphSocketInfo

**Versions:** MoP `[----M]` · Wowpedia page edited 2022-08-12

Returns information on a glyph socket.

```lua
enabled, glyphType, glyphSpellID, iconFile = GetGlyphSocketInfo(socketID[, talentGroup])
```

Blizzard UI call (Era, `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:429`):

```lua
local enabled, glyphType, glyphTooltipIndex, glyphSpell, iconFilename, glyphID = GetGlyphSocketInfo(id, talentGroup);
```

**Arguments**

- **socketID**: `number` - The socket index to query, ranging from 1 through `NUM_GLYPH_SLOTS`.
- **talentGroup**: `number?` - The talent specialization group to query. Defaults to 1.

**Returns**

- **enabled**: `boolean` - True if the socket has a glyph inserted.
- **glyphType**: `number` - The type of glyph accepted by this socket. Either `GLYPHTYPE_MAJOR` or `GLYPHTYPE_MINOR`.
- **glyphSpellID**: `number?` - The spell ID of the socketed glyph.
- **iconFile**: `number?` - FileID - The file ID of the sigil icon associated with the socketed glyph.

**Patch changes**

====<font color="#4ec9b0">Retail</font>====
Patch 7.0.3: Removed.
Patch 5.0.3: Added `isInspect` and `inspectUnit` arguments.
Patch 4.0.6: Added `glyphID` return value.
Patch 4.0.3: Added `glyphTooltipIndex` return value before `glyphSpellID`.
Patch 3.1.0: Added `talentGroup` argument.
Patch 3.0.2: Added.

====<font color="#4ec9b0">Classic</font>====
Patch 3.4.0: Added.

## GetGraphicsAPIs

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the supported graphics APIs for the system, D3D11_LEGACY, D3D11, D3D12, etc.

```lua
cvarValues, ... = GetGraphicsAPIs()
```

Blizzard UI call (Forever, `Blizzard_SettingsDefinitions_Shared/Graphics.lua:1346`):

```lua
local apis = {GetGraphicsAPIs()};
```

**Returns**

(variable returns: cvarValue1, cvarValue2, ...)
- **cvarValues**: `string` - a value for CVar gxApi.

| Value | Description |
|---|---|
| D3D11_LEGACY | Old single-threaded rendering backend using DirectX 11 |
| D3D11 | New multi-threaded rendering backend using DirectX 11 |
| D3D12 | Multi-threaded rendering backend using DirectX 12 |
| metal |  |
| gll |  |
| opengl |  |

**Patch changes**

Patch 4.1.0: Added.

## GetGuildBankItemInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-25

Returns item info for a guild bank slot.

```lua
texture, itemCount, locked, isFiltered, quality = GetGuildBankItemInfo(tab,slot)
```

Blizzard UI call (Forever, `Blizzard_GuildBankUI/Mainline/Blizzard_GuildBankUI.lua:195`):

```lua
texture, itemCount, locked, isFiltered, quality = GetGuildBankItemInfo(tab, i);
```

**Arguments**

- **tab**: `number` - The index of the tab in the guild bank
- **slot**: `number` - The index of the slot in the chosen tab.

**Returns**

- **texture**: `number` - The id of the texture to use for the item. Returns nil if there is no item.
- **itemCount**: `number` - The size of the item stack at the chosen slot. Returns 0 if there is no item.
- **locked**: `boolean` - Whether or not the slot is locked. Returns nil if it's not locked or the item doesn't exist, 1 otherwise.
- **isFiltered**: `boolean` - Returns true if the slot should be hidden because of the users filter, false otherwise.
- **quality**: `number` - The quality of the item at the chose slot. Returns nil if there is no item.

## GetGuildBankItemLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the item link for a guild bank slot.

```lua
itemLink = GetGuildBankItemLink(tab,slot)
```

Blizzard UI call (Forever, `Blizzard_GuildBankUI/Mainline/Blizzard_GuildBankUI.lua:690`):

```lua
if ( HandleModifiedItemClick(GetGuildBankItemLink(GetCurrentGuildBankTab(), self:GetID())) ) then
```

**Arguments**

- **tab**: `number` - The index of the tab in the guild bank
- **slot**: `number` - The index of the slot in the provided tab.

**Returns**

- **itemLink**: `string` - The item link for the item. Returns nil if there is no item.

## GetGuildBankMoney

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-04-13

Returns the amount of money in the guild bank.

```lua
retVal1 = GetGuildBankMoney()
```

Blizzard UI call (Forever, `Blizzard_GuildBankUI/Mainline/Blizzard_GuildBankUI.lua:477`):

```lua
amount = GetGuildBankMoney();
```

**Returns**

- **retVal1**: `number` - money in copper

**Details**

Will return 0 (zero) if the guild bank frame was not opened, or a cached value from the last time the guild bank frame was opened on any character since the game client was started.

## GetGuildBankMoneyTransaction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

__NOTOC__
Returns info for a money transaction from the guild bank.

```lua
type, name, amount, years, months, days, hours = GetGuildBankMoneyTransaction(index)
```

Blizzard UI call (Forever, `Blizzard_GuildBankUI/Mainline/Blizzard_GuildBankUI.lua:786`):

```lua
local type, name, amount, year, month, day, hour = GetGuildBankMoneyTransaction(i);
```

**Arguments**

- **index**: `number` - The index of the transaction to select. From 1 to GetNumGuildBankMoneyTransactions().

**Returns**

- **type**: `string` - The Type of transaction ("deposit" | "withdrawal" | "repair").
- **user**: `string` - The User that performed a Transaction. A nil return indicates that this data is cached or possibly invalid! In the Blizzard UI nil users are said to be "Unknown"
- **amount**: `number` - The Copper value of the Transaction.
- **years**: `number` -  The number of years since this transaction took place.
- **months**: `number` -  The number of months since this transaction took place.
- **days**: `number` - The number of days since this transaction took place.
- **hours**: `number` -  Hours Since the Transaction took place.

----

**Details**

Displays details about a specific Money transaction in the Guild Bank.

WARNING:
This Lua function crashes the game client if the index is out of range. If QueryGuildBankLog(MAX_GUILDBANK_TABS+1) is not called and/or there is no player proximity to the guild bank this will return invalid (cached, lagged, or possibly random) data. When called incorrectly "repair" type transactions have been observed when the Blizzard UI does not show any repair transactions in that guild bank.

## GetGuildBankTabInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

__NOTOC__
Returns info for a guild bank tab.

```lua
name, icon, isViewable, canDeposit, numWithdrawals, remainingWithdrawals, filtered = GetGuildBankTabInfo(tab)
```

Blizzard UI call (Forever, `Blizzard_GuildBankUI/Mainline/Blizzard_GuildBankUI.lua:295`):

```lua
name, icon, isViewable, canDeposit, numWithdrawals, remainingWithdrawals = GetGuildBankTabInfo(i);
```

**Arguments**

("tab")

- **tab**: `number` - The index of the guild bank tab. (result of GetCurrentGuildBankTab())

**Returns**

name, icon, isViewable, canDeposit, numWithdrawals, remainingWithdrawals, filtered

- **name**: `string` - Title of the bank tab.
- **icon**: `string` - Path to the bank tab icon texture.
- **isViewable**: `boolean` - True if the player can click on the bank tab.
- **canDeposit**: `boolean` - True if the player can deposit items.
- **numWithdrawals**: `number` - Available withdrawals per day.
- **remainingWithdrawals**: `number` - Remaining withdrawals for the day.
- **filtered**: `boolean` - True if the requested tab is filtered out.

**Details**

As of 4.0.3, the *remainingWithdrawals* value seems to be bugged, in that it returns the value for the currently selected tab rather than the tab passed to the function. This bug can be demonstrated by entering */dump GetGuildBankTabInfo(1)* while viewing different tabs of the bank; the value returned reflects the currently viewed tab, rather than the first tab. You can get around this by calling QueryGuildBankTab(tabNum) before calling this function.

## GetGuildBankTabPermissions

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Gets display / player's access info. Limited data available without bank proximity.

```lua
canView, canDeposit, canEdit, stacksPerDay = GetGuildBankTabPermissions(tab)
```

Blizzard UI call (Forever, `Blizzard_GuildControlUI/Blizzard_GuildControlUI.lua:209`):

```lua
local isViewable, canDeposit, _, numWithdrawals = GetGuildBankTabPermissions(index);	-- returns permissions for the selected rank
```

**Arguments**

- **tab**: `number` - guild bank tab number

**Returns**

- **canView**: `boolean` - 1 if the selected rank can view this guild bank tab, nil otherwise.
- **canDeposit**: `boolean` - 1 if the selected rank can deposit to this guild bank tab, nil otherwise.
- **canEdit**: `boolean` - 1 if the selected rank can edit the bank tab text, nil otherwise.
- **stacksPerDay**: `number` - Amount of withdrawable stacks per day or 0 if none.

## GetGuildBankTransaction

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns info for an item transaction from the guild bank.

```lua
type, name, itemLink, count, tab1, tab2, year, month, day, hour = GetGuildBankTransaction(tab, index)
```

Blizzard UI call (Forever, `Blizzard_GuildBankUI/Mainline/Blizzard_GuildBankUI.lua:758`):

```lua
type, name, itemLink, count, tab1, tab2, year, month, day, hour = GetGuildBankTransaction(tab, i);
```

**Arguments**

- **tab**: `number` - Tab number, ascending from 1 to GetNumGuildBankTabs().
- **index**: `number` - Transaction index, ascending from 1 to GetNumGuildBankTransactions(tab). Higher indices correspond to more recent entries.

**Returns**

- **type**: `string` - Transaction type. ("deposit", "withdraw" or "move")
- **name**: `string` - Name of player who made the transaction.
- **itemLink**: `string` - itemLink of transaction item.
- **count**: `number` - Amount of items.
- **tab1**: `number` - For type=="move", this is the origin tab.
- **tab2**: `number` - For type=="move", this is the destination tab.
- **year**: `number` - The number of years since this transaction took place.
- **month**: `number` - The number of months since this transaction took place.
- **day**: `number` - The number of days since this transaction took place.
- **hour**: `number` - The number of hours since this transaction took place.

## GetGuildBankWithdrawGoldLimit

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns withdraw limit for currently selected rank in guild control.

```lua
dailyGoldWithdrawlLimit = GetGuildBankWithdrawGoldLimit()
```

Blizzard UI call (Forever, `Blizzard_GuildControlUI/Blizzard_GuildControlUI.lua:441`):

```lua
self.goldBox.startValue = GetGuildBankWithdrawGoldLimit();
```

**Arguments**

<big>**Arguments**</big>
none

<big>**Returns**</big>
- **dailyGoldWithdrawlLimit**: `number` - amount (in GOLD) the currently selected Guild Rank can withdraw per day

**Details**

In order for this to work properly, you need to have a rank set in the guildControl

Example of checking the daily limit for the currently logged on character...

 -- create somewhere to store the result and default it
 local dailyGoldWithdrawlLimit = 0

 -- need to get the guildRankIndex for the currently logged on player
 guildName, _, guildRankIndex = GetGuildInfo("player")
 -- guildName is nil if the character isn't in a guild
 if (guildName ~= nil) then
   -- This character is in a guild, so set the current rank so the limit will work
   GuildControlSetRank(guildRankIndex)
   dailyGoldWithdrawlLimit = GetGuildBankWithdrawGoldLimit()
 end
 

 NOTE: this return value is in GOLD unlike many other currency returns in WOW where they give you copper pieces...

## GetGuildBankWithdrawMoney

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns the amount of money the player is allowed to withdraw from the guild bank.

```lua
withdrawLimit = GetGuildBankWithdrawMoney()
```

Blizzard UI call (Forever, `Blizzard_GuildBankUI/Mainline/Blizzard_GuildBankUI.lua:471`):

```lua
local withdrawLimit = GetGuildBankWithdrawMoney();
```

**Returns**

- **withdrawLimit**: Amount of money the player is allowed to withdraw from the guild bank (in copper), or 2^64 if the player has unlimited withdrawal privileges (is Guild Master)

**Details**

Returns the amount remaining for the day; that is (Daily amount) - (amount already spent).

## GetGuildFactionInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Returns the guild name and faction standing of the player.

```lua
guildName, description, standingID, barMin, barMax, barValue = GetGuildFactionInfo()
```

**Returns**

- **guildName**: `string` - The name of the guild the unit is in or the localized word of "Guild"
- **description**: `string` - A localized faction description.
- **standingID**: `number` - players faction standing (see StandingId)
- **barMin**: `number`
- **barMax**: `number`
- **barValue**: `number`

## GetGuildInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-26

Returns guild info for a player unit.

```lua
guildName, guildRankName, guildRankIndex, realm = GetGuildInfo(unit)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/TabardFrame.lua:91`):

```lua
local guildName, rankName, rank = GetGuildInfo("player");
```

**Arguments**

- **unit**: `string` : UnitId - The unit whose guild information you wish to query.

**Returns**

- **guildName**: `string` - The name of the guild the unit is in (or nil?).
- **guildRankName**: `string` - unit's rank in unit's guild.
- **guildRankIndex**: `number` - unit's rank (index). - zero based index (0 is Guild Master, 1 and above are lower ranks)
- **realm**: `string?` - The name of the realm the guild is in, or nil if the guild's realm is the same as your current one

**Details**

- This function only works in close proximity to the unit you are trying to get info from.  It is the same distance that the character portrait loads if you are in party with them.  It will abandon the data shortly after you leave the area, even if the portrait is remembered.
- If using with UnitId "player" on loading it happens that this value is nil even if the player is in a guild. Here's a little function which checks in the `GUILD_ROSTER_UPDATE` and `PLAYER_GUILD_UPDATE` events, if guild name is available. As long as it is not, no actions are fired by my guild event handling.

 local function IsPlayerInGuild()
     return IsInGuild() and GetGuildInfo("player")
 end

## GetGuildRecipeInfoPostQuery

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
This function returns information about the last tradeskill you were looking at when you clicked "View Crafters" on a guild listing.

```lua
professionID, recipeID, unknown = GetGuildRecipeInfoPostQuery()
```

Blizzard UI call (Forever, `Blizzard_Professions/Blizzard_ProfessionsGuildMemberList.lua:42`):

```lua
local skillLineID, recipeID, numMembers = GetGuildRecipeInfoPostQuery();
```

**Returns**

- **professionID**: `number` - this is the same value as would be returned using GetGuildTradeSkillInfo(index)
- **recipeID**: `number` - this is the same value as is used by wowhead.com for recipe spells
- **unk1**: unknown - memory fails now, but it was either 0, 1, true, false, or nil in each case; it had been of no interest at time of test; perhaps it is the number of crafters

**Details**

This function can be used only after the event GUILD_RECIPE_KNOWN_BY_MEMBERS or the client will crash, judging from past performance (without extensive troubleshooting on the use of this particular function).

## GetGuildRecipeMember

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Renders the name and online status of a guild member having a certain recipe.

```lua
name, online = GetGuildRecipeMember(index)
```

Blizzard UI call (Forever, `Blizzard_Professions/Blizzard_ProfessionsGuildMemberList.lua:79`):

```lua
local displayName, fullName, classFileName, online = GetGuildRecipeMember(index);
```

**Arguments**

- **index**: `number` - index, beginning with 1, of a list of members who can craft the recipe

**Returns**

- **name**: `string` - crafting member name
- **online**: `boolean` - if the user is online

**Details**

Unless the client has seen the guild trade window--as in ViewGuildRecipes()--and clicked a recipe and clicked the button **View&nbsp;Crafters** this session, this function will crash the client, as of 4.0.3.

Following this, the returns will change only after each click of "View Crafters". QueryGuildMembersForRecipe() effects this change; SelectTradeSkill() can be used to make the selection.

## GetGuildRosterInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-09-09

Returns info for a guild member.

```lua
name, rankName, rankIndex, level, classDisplayName, zone, publicNote, officerNote, isOnline, status, class, achievementPoints, achievementRank, isMobile, canSoR, repStanding, guid = GetGuildRosterInfo(index)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:3403`):

```lua
local _fullName, _rank, _rankIndex, _level, _class, _zone, publicNote, officerNote, _online, _status, _classFile, _achievementPoints, _achievementRank, _deprecated1, _deprecated2, _guildRepStanding, memberGUID = GetGuildRosterInfo(GetGuildRosterSelection());
```

**Arguments**

- **index**: `number` - Ranging from 1 to `GetNumGuildMembers()`

**Returns**

- **name**: `string` - Name of character with realm (e.g. "Arthas-Silvermoon")
- **rankName**: `string` - Name of character's guild rank (e.g. Guild Master, Officer, Member, ...)
- **rankIndex**: `number` - Index of rank starting at 0 for GM (add 1 for GuildControlGetRankName(index))
- **level**: `number` - Character's level
- **classDisplayName**: `string` - Localized class name (e.g. "Mage", "Warrior", "Guerrier", ...)
- **zone**: `string` - Character's location (last location if offline)
- **publicNote**: `string` - Character's public note, returns "" if you can't view notes or no note
- **officerNote**: `string` - Character's officer note, returns "" if you can't view notes or no note
- **isOnline**: `boolean` - true: online - false: offline
- **status**: `number` - 0: none - 1: AFK - 2: Busy (Do Not Disturb) (changed in 4.3.2)
- **class**: `string` - Localization-independent class name (e.g. "MAGE", "WARRIOR", "DEATHKNIGHT", ...)
- **achievementPoints**: `number` - Character's achievement points
- **achievementRank**: `number` - Where the character ranks in guild if sorted by achievement points
- **isMobile**: `boolean` - true: player logged into app with this character
- **canSoR**: `boolean` - true: can use Scroll of Resurrection on character (deprecated)
- **repStanding**: `number` - Standing ID for character's guild reputation
- **guid**: `string` - Character's GUID

## GetGuildRosterLastOnline

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Returns time since the guild member was last online.

```lua
yearsOffline, monthsOffline, daysOffline, hoursOffline = GetGuildRosterLastOnline(index)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:3279`):

```lua
local year, month, day, hour = GetGuildRosterLastOnline(guildIndex);
```

**Arguments**

- **index**: `number` - index of the guild roster entry you wish to query.

**Returns**

- **yearsOffline**: `number` - number of years since the member was last online. May return nil.
- **monthsOffline**: `number` - number of months since the member was last online. May return nil.
- **daysOffline**: `number` - number of days since the member was last online. May return nil.
- **hoursOffline**: `number` - number of hours since the member was last online. May return nil.

## GetGuildRosterMOTD

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the guild message of the day.

```lua
motd = GetGuildRosterMOTD()
```

**Returns**

- **motd**: `string` - Returns the guild MOTD, or an empty string if not set or not in a guild

## GetGuildRosterSelection

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Returns the index of the selected guild member in the roster.
----
<dl><dt>*Arguments*</dt></dl>
<dl><dd>None</dd></dl>
----
<dl><dt>*Returns*</dt></dl>
<dl><dd>The index of the current selected guild member in the guild roster.</dd></dl>
----
<dl><dt>*Example*</dt></dl>
<pre>local selectedGuildMember = GetGuildRosterSelection();</pre>
<hr />

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:2935`):

```lua
if ( GetGuildRosterSelection() > 0 ) then
```

## GetGuildRosterShowOffline

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

__NOTOC__
Returns true if the guild roster is showing offline members.

```lua
showoffline = GetGuildRosterShowOffline()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:2917`):

```lua
local showOffline = GetGuildRosterShowOffline();
```

**Returns**

- **showoffline**: Flag : 1 if online members are shown, nil otherwise.

## GetGuildTabardFiles

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-09-10

Returns File IDs of tabard textures used in guild bank logo.

```lua
tabardBackgroundUpper, tabardBackgroundLower, tabardEmblemUpper, tabardEmblemLower, tabardBorderUpper, tabardBorderLower = GetGuildTabardFiles()
```

Blizzard UI call (Forever, `Blizzard_GuildBankUI/Mainline/Blizzard_GuildBankUI.lua:496`):

```lua
local tabardBackgroundUpper, tabardBackgroundLower, tabardEmblemUpper, tabardEmblemLower, tabardBorderUpper, tabardBorderLower = GetGuildTabardFiles();
```

**Returns**

- **tabardBackgroundUpper**: `number` : FileID
- **tabardBackgroundLower**: `number` : FileID
- **tabardEmblemUpper**: `number` : FileID
- **tabardEmblemLower**: `number` : FileID
- **tabardBorderUpper**: `number` : FileID
- **tabardBorderLower**: `number` : FileID

**Patch changes**

Patch 8.2.0: Replaced texture paths with FileDataIDs.

## GetGuildTradeSkillInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for a profession in the guild roster.

```lua
= GetGuildTradeSkillInfo(index)
```

**Arguments**

- **index**: `number` - The index of the tradeskill from GetNumGuildTradeSkill().

**Returns**

- **1. skillID**: `number` - The ID for the tradeskill
- **2. isCollapsed**: `boolean` - If the tradeskill is a header, whether or not it is expanded in the guild UI
- **3. iconTexture**: `string` - The icon for the tradeskill
- **4. headerName**: `string` - If the tradeskill is a header, this is the text ("Alchemy", "Jewelcrafting", etc)
- **5. numOnline**: `number` - If the tradeskill is a header, this is the number of characters in the guild who have this tradeskill and are online
- **6. numVisible**: `number` - If the tradeskill is a header, this is the number of characters in the guild who have this tradeskill and visible (depends on the view offline members checkbox)
- **7. numPlayers**: `number` - If the tradeskill is a header, this is the number of characters in the guild who have this tradeskill
- **8. playerName**: `string` - If the tradeskill is not a header, this is the name of the character who has this tradeskill
- **9. playerNameWithRealm**: `string` - Same as playerName but includes realm, as "name-realm" (with embedded spaces removed)
- **10. class**: `string` - If the tradeskill is not a header, this is the (localized?) class of the character who has the tradeskill
- **11. online**: `boolean` - If the tradeskill is not a header, this is whether or not the character who has the tradeskill is online
- **12. zone**: `string` - If the tradeskill is not a header, this is the zone the character who has the tradeskill is currently in
- **13. skill**: `number` - If the tradeskill is not a header, this is the character tradeskill level
- **14. classFileName**: `string` - If the tradeskill is not a header, this is the class of the character who has the tradeskill
- **15. isMobile**: `boolean` - If the tradeskill is not a header, this is whether or not the character is online with the Armory App
- **16. isAway**: `number` - If the tradeskill is not a header, this is whether or not the character is away

**Patch changes**

Patch 5.4.2: Added `playerNameWithRealm` return.

## GetHomePartyInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns names of characters in your home (non-instance) party.

```lua
homePlayers = GetHomePartyInfo([homePlayers])
```

Blizzard UI call (Era, `Blizzard_UnitFrame/Classic/PlayerFrame.lua:567`):

```lua
self.homePlayers = GetHomePartyInfo(self.homePlayers);
```

**Arguments**

- **homePlayers**: `table` - table to populate and return; a new table is created if this argument is omitted.

**Returns**

- **homePlayers**: `table` - array containing your (non-instance) party members' names, or nil if you're not in any non-instance party.

**Patch changes**

Patch 5.1.0: Added.

## GetInboxHeaderInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns info for a message in the mailbox.

```lua
packageIcon, stationeryIcon, sender, subject, money, CODAmount, daysLeft, hasItem, wasRead, wasReturned, textCreated, canReply, isGM = GetInboxHeaderInfo(index)
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:340`):

```lua
packageIcon, stationeryIcon, sender, subject, money, CODAmount, daysLeft, itemCount, wasRead, x, y, canReply, isGM, firstItemQuantity, firstItemLink = GetInboxHeaderInfo(index);
```

**Arguments**

- **index**: `number` - the index of the message (ascending from 1).

**Returns**

- **packageIcon**: `string` - texture path for package icon if it contains a package (nil otherwise).
- **stationeryIcon**: `string` - texture path for mail message icon.
- **sender**: `string` - name of the player who sent the message.
- **subject**: `string` - the message subject.
- **money**: `number` - The amount of money attached.
- **CODAmount**: `number` - The amount of COD payment required to receive the package.
- **daysLeft**: `number` - The number of days (fractional) before the message expires.
- **hasItem**: `number` - Either the number of attachments or nil if no items are present.  Note that items that have been taken from the mailbox continue to occupy empty slots, but hasItem is the total number of items remaining in the mailbox.  Use ATTACHMENTS_MAX_RECEIVE for the total number of attachments rather than this.
- **wasRead**: `boolean` - 1 if the mail has been read, nil otherwise.  Using GetInboxText() marks an item as read.
- **wasReturned**: `boolean` - 1 if the mail was returned, nil otherwise.
- **textCreated**: `boolean` - 1 if a letter object has been created from this mail, nil otherwise.
- **canReply**: `boolean` - 1 if this letter can be replied to, nil otherwise.
- **isGM**: `boolean` - 1 if this letter was sent by a GameMaster.

**Details**

- This function may be called from anywhere in the world, but will only be current as of the last time `CheckInbox` was called.
- Details of an Auction House message can be extracted with `GetInboxInvoiceInfo`.

## GetInboxInvoiceInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-09

Returns info for an auction house invoice.

```lua
invoiceType, itemName, playerName, bid, buyout, deposit, consignment = GetInboxInvoiceInfo(index)
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:790`):

```lua
local invoiceType, itemName, playerName, bid, buyout, deposit, consignment, moneyDelay, etaHour, etaMin, count, commerceAuction = GetInboxInvoiceInfo(InboxFrame.openMailID);
```

**Arguments**

- **index**: `number` - The index of the message, starting from 1.

**Returns**

- **invoiceType**: `string?` - One of "buyer", "seller" or "seller_temp_invoice"; or nil if there is no invoice.
- **itemName**: `string?` - The name of the item sold/bought, or nil if there is no invoice.
- **playerName**: `string?` - The player that sold/bought the item, or nil if there were multiple buyers/sellers involved. Will also return nil if there is no invoice.
- **bid**: `number` - The amount of money bid on the item.
- **buyout**: `number` - The amount of money set as buyout for the auction.
- **deposit**: `number` - The amount paid as deposit for the auction.
- **consignment**: `number` - The fee charged by the auction house for selling your consignment.

**Details**

- During the 1 hour delay on auction house payments, the message "Sale Pending: [item name]" may be queried with GetInboxInvoiceInfo() to determine the bid, buyout, deposit and consignment fee amounts.  This is useful, since `GetInboxHeaderInfo()` for that message (correctly) reports 0 money attached.

**Patch changes**

Patch 2.1.0: *seller_temp_invoice* added.

## GetInboxItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for an item attached to a message in the mailbox.

```lua
name, itemID, texture, count, quality, canUse  = GetInboxItem(index, itemIndex)
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:712`):

```lua
local name, id, itemTexture, count, quality, canUse, isCurrency = GetInboxItem(InboxFrame.openMailID, i);
```

**Arguments**

- **index**: `number` - The index of the message to query, in the range [1,GetInboxNumItems()]
- **itemIndex**: `number` - The index of the item to query, in the range [1,ATTACHMENTS_MAX_RECEIVE]

**Returns**

- **name**: `string` - The localized name of the item
- **itemID**: `number` - Numeric ID of the item.
- **texture**: `string` - The path to the icon texture for the item
- **count**: `number` - The number of items in the stack
- **quality**: `number` - The quality index of the item
- **canUse**: `boolean` - 1 if the player can use the item, or nil otherwise

**Details**

- As of 2.3.3 this function is bugged and the quality is always returned as -1. If you need to know the item's quality, get a link for the item using `GetInboxItemLink`, and pass the link to `GetItemInfo`.

**Patch changes**

Patch 7.0.3: itemID return added between name and texture.

## GetInboxItemLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns the item link of an item attached to a message in the mailbox.

```lua
itemLink = GetInboxItemLink(message, attachment)
```

**Arguments**

- **message**: `number` - The index of the message to query, in the range of [1,GetInboxNumItems()]
- **attachment**: `number` - The index of the attachment to query, in the range of [1,ATTACHMENTS_MAX_RECEIVE]

**Returns**

- **itemLink**: itemLink - The itemLink for the specified item

**Details**

- ATTACHMENTS_MAX_RECEIVE is defined in Constants.lua, and currently (Jan 2014) has a value of 16. Using this variable instead of a hardcoded 16 is recommended in case Blizzard changes the maximum number of items that may be attached to a received message.

## GetInboxNumItems

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of messages in the mailbox.

```lua
numItems, totalItems = GetInboxNumItems()
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:317`):

```lua
local numItems, totalItems = GetInboxNumItems();
```

**Returns**

- **numItems**: `number`
- **totalItems**: `number`

**Patch changes**

Patch 3.2.0: Added `totalItems` return.

## GetInboxText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the text of a message in the mailbox.
----
- ***Arguments***
- **index**: `number` - the index of the message (1 is the first message)
----
- ***Returns***
- **bodyText**: `string` - the text of the message.
- **stationaryMiddle**: `string` - the texture for the middle of the stationary.
- **stationaryEdge**: `string` - the texture for the edge of the stationary.
- **isTakeable**: `boolean` - whether the copy of the mail text has been taken.
- **isInvoice**: `boolean` - not nil if the message is an auction house Invoice. see GetInboxInvoiceInfo()

```lua
bodyText, stationaryMiddle, stationaryEdge, isTakeable, isInvoice = GetInboxText(index)
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:781`):

```lua
local bodyText, stationeryID1, stationeryID2, isTakeable, isInvoice, isConsortium = GetInboxText(InboxFrame.openMailID);
```

## GetInspectArenaData

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the inspected unit's rated PvP stats.

```lua
rating, seasonPlayed, seasonWon, weeklyPlayed, weeklyWon = GetInspectArenaData(bracketId)
```

Blizzard UI call (Era, `Blizzard_InspectUI/Classic/InspectPVPFrame.lua:66`):

```lua
rating, played, wins, _, _, rank, teamSize = GetInspectArenaData(index);
```

**Arguments**

- **bracketId**: `number` - rated PvP bracket to query, ascending from 1 for 2v2, 3v3, and 5v5 arenas, and Rated Battlegrounds respectively.

**Returns**

- **rating**: `number` - inspected unit's current personal rating in the specified bracket.
- **seasonPlayed**: `number` - number of games played in the bracket during the current season.
- **seasonWon**: `number` - number of games won in the bracket during the current season.
- **weeklyPlayed**: `number` - number of games played in the bracket during the current week.
- **weeklyWon**: `number` - number of games won in the bracket during the current week.

**Details**

- Information is available when the `INSPECT_HONOR_UPDATE` event fires, or when `HasInspectHonorData` returns true.
- You must request information from the server by calling `RequestInspectHonorData`.

**Patch changes**

Patch 5.4.0: Added, replaced `GetInspectArenaTeamData`.

## GetInspectHonorData

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns honor info for the inspected player unit.

```lua
todayHK, todayHonor, yesterdayHK, yesterdayHonor, lifetimeHK, lifetimeRank = GetInspectHonorData()
```

Blizzard UI call (Era, `Blizzard_InspectUI/Classic/InspectPVPFrame.lua:234`):

```lua
local sessionHK, sessionDK, yesterdayHK, yesterdayHonor, thisweekHK, thisweekHonor, lastweekHK, lastweekHonor, lastweekStanding, lifetimeHK, lifetimeDK, lifetimeRank = GetInspectHonorData();
```

**Returns**

- **todayHK**: `number` - Honor kills made today.
- **todayHonor**: `number` - Honor rewarded today.
- **yesterdayHK**: `number` - Amount of honor kills made yesterday.
- **yesterdayHonor**: `number` - The honor rewarded yesterday.
- **lifetimeHK**: `number` - Total lifetime honor kills.
- **lifetimeRank**: `number` - Highest PvP rank ever attained.

**Details**

- Before this function can return any information, `NotifyInspect`(unit) must be called first, followed by a call to the `RequestInspectHonorData` function.

## GetInspectPVPRankProgress

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Gets the inspected unit's progress towards the next PvP rank.

```lua
rankProgress = GetInspectPVPRankProgress()
```

Blizzard UI call (Era, `Blizzard_InspectUI/Vanilla/InspectHonorFrame.lua:72`):

```lua
InspectHonorFrameProgressBar:SetValue(GetInspectPVPRankProgress());
```

**Returns**

- **rankProgress**: `number` - The progress made toward the next PVP rank normalized between 0 and 1

**Details**

- Requires you to be inspecting a unit and call `GetInspectHonorData()` first before this api returns updated information.
- If not inspecting a unit, `NotifyInspect`("unit") must be called first.

**Patch changes**

Patch 2.0.1: Removed.
Patch 1.6.0: Added.

## GetInspectSpecialization

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the specialization for the inspected player unit.

```lua
id = GetInspectSpecialization(unit)
```

Blizzard UI call (Era, `Blizzard_InspectUI/Mists/InspectTalentFrame.lua:161`):

```lua
spec = GetInspectSpecialization(INSPECTED_UNIT);
```

**Arguments**

- **unit**: `string` : UnitId - The player to inspect.

**Returns**

- **id**: `number` - SpecializationID.

**Details**

- Requires calling `NotifyInspect()` and awaiting `INSPECT_READY`; returns 0 until inspect info is available.

**Patch changes**

Patch 5.0.4: Added.

## GetInventoryAlertStatus

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns the durability status of an equipped item.

```lua
alertStatus = GetInventoryAlertStatus(index)
```

Blizzard UI call (Forever, `Blizzard_DurabilityFrame/DurabilityFrame.lua:73`):

```lua
color = INVENTORY_ALERT_COLORS[GetInventoryAlertStatus(index)];
```

**Arguments**

- **index**: `string` - one of the following:
* Head
* Shoulders
* Chest
* Waist
* Legs
* Feet
* Wrists
* Hands
* Weapon
* Shield
* Ranged

**Returns**

- **alertStatus**: `number` - 0 for normal (6 or more durability points left), 1 for yellow (5 to 1 durability points left), 2 for broken (0 durability points left).

**Details**

- Used primarily for DurabilityFrame, ie the armor man placed under the Minimap when your equipment is damaged or broken.

## GetInventoryItemBroken

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if an inventory item has zero durability.

```lua
isBroken = GetInventoryItemBroken(unit, invSlotId)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Camelot/PaperDollFrame.lua:2187`):

```lua
if ( GetInventoryItemBroken("player", self:GetID())
```

**Arguments**

- **unit**: `string` : UnitId - The unit whose inventory is to be queried.
- **invSlotId**: `number` : InventorySlotId - to be queried, obtained via GetInventorySlotInfo.

**Returns**

- **isBroken**: Flag - Returns nil if the specified item is not broken, or 1 if it is.

## GetInventoryItemCooldown

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-29

Get cooldown information for an inventory item.

```lua
start, duration, enable = GetInventoryItemCooldown(unit, invSlotId)
```

Blizzard UI call (Forever, `Blizzard_CooldownViewer/CooldownViewer.lua:1017`):

```lua
local startTime, duration, enable, isOnGCD = GetInventoryItemCooldown("player", equipSlot);
```

**Arguments**

- **unit**: `string` : UnitId - The unit whose inventory is to be queried.
- **invSlotId**: `number` : InventorySlotId - to be queried, obtained via GetInventorySlotInfo.

**Returns**

- **start**: `number` - The start time of the cooldown period, or 0 if there is no cooldown (or no item in the slot)
- **duration**: `number` - The duration of the cooldown period (NOT the remaining time). 0 if the item has no use/cooldown or the slot is empty.
- **enable**: `number` - Returns 1 or 0. 1 if the inventory item is capable of having a cooldown, 0 if not.

## GetInventoryItemCount

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-29

Determine the quantity of an item in an inventory slot.

```lua
count = GetInventoryItemCount(unit, invSlotId)
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Mainline/EquipmentManager.lua:233`):

```lua
count = GetInventoryItemCount("player", slot);
```

**Arguments**

- **unit**: `string` : UnitId - The unit whose inventory is to be queried.
- **invSlotId**: `number` : InventorySlotId - to be queried, obtained via GetInventorySlotInfo.

**Returns**

- **count**: `number` - Returns 1 on empty slots (Thus, on empty ammo slot, 1 is returned). For containers (Bags, etc.), this returns the number of items stored inside the container (Thus, empty containers return 0). Under all other conditions, this function returns the amount of items in the specified slot.

## GetInventoryItemDurability

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-29

Returns the durability of an equipped item.

```lua
current, maximum = GetInventoryItemDurability(invSlotId)
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Mainline/EquipmentManager.lua:234`):

```lua
durability, maxDurability = GetInventoryItemDurability(slot);
```

**Arguments**

- **invSlotId**: `number` : InventorySlotId

**Returns**

- **current**: `number` - current durability value.
- **maximum**: `number` - maximum durability value.

## GetInventoryItemGems

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-11

Returns item ids of the gems socketed in the item in the specified inventory slot.

```lua
gem1, gem2, ... = GetInventoryItemGems(invSlot);
```

Blizzard UI call (Era, `Blizzard_FrameXML/Wrath/EquipmentManager.lua:288`):

```lua
gem1, gem2, gem3 = GetInventoryItemGems(slot);
```

**Arguments**

- **invSlot**: Number (InventorySlotId) - Index of the inventory slot to query.

**Returns**

- **gem1, gem2, ...**: Number - Item ID of the gem(s) socketed within the item in the queried slot.

**Patch changes**

- Patch 7.0.3: Removed.

## GetInventoryItemID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-29

Returns the item ID for an equipped item.

```lua
itemId, unknown = GetInventoryItemID(unit, invSlotId)
```

Blizzard UI call (Forever, `Blizzard_MainMenuBarBagButtons/Shared/MainMenuBarBagButtons.lua:254`):

```lua
local itemID = GetInventoryItemID("player", self:GetID());
```

**Arguments**

- **unit**: `string` : UnitId - The unit whose inventory is to be queried.
- **invSlotId**: `number` : InventorySlotId - to be queried, obtained via GetInventorySlotInfo.

**Returns**

- **itemId**: `number` - item id of the item in the inventory slot; nil if there is no item.
- **unknown**: `number` - ?

## GetInventoryItemLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-02-12

Returns the item link for an equipped item.

```lua
itemLink = GetInventoryItemLink(unit, invSlotId)
```

Blizzard UI call (Forever, `Blizzard_InspectUI/Camelot/Blizzard_InspectUI.lua:278`):

```lua
local itemLink = GetInventoryItemLink(inspectUnit, paperDollButton:GetID());
```

**Arguments**

- **unit**: `string` : UnitId - The unit whose inventory is to be queried.
- **invSlotId**: `number` : InventorySlotId - The inventory slot to be queried.

**Returns**

- **itemLink**: `string?` : ItemLink - The item link for the specified item.

## GetInventoryItemQuality

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-12-13

Returns the quality of an equipped item.

```lua
quality = GetInventoryItemQuality(unitId, invSlotId)
```

Blizzard UI call (Forever, `Blizzard_InspectUI/Mainline/InspectPaperDollFrame.lua:253`):

```lua
local quality = GetInventoryItemQuality(unit, button:GetID());
```

**Arguments**

- **unitId**: `string` : UnitId - The unit whose inventory is to be queried.
- **invSlotId**: `number` : InventorySlotId - The slot ID to be queried, obtained via `GetInventorySlotInfo()`.

**Returns**

- **quality**: `Enum.ItemQuality`

## GetInventoryItemTexture

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-29

Returns the texture for an equipped item.

```lua
texture = GetInventoryItemTexture(unit, invSlotId)
```

Blizzard UI call (Forever, `Blizzard_InspectUI/Mainline/InspectPaperDollFrame.lua:247`):

```lua
local textureName = GetInventoryItemTexture(unit, button:GetID());
```

**Arguments**

- **unit**: `string` : UnitId
- **invSlotId**: `number` : InventorySlotId

## GetInventorySlotInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-04-13

Returns info for an equipment slot.

```lua
invSlotId, textureName, checkRelic = GetInventorySlotInfo(invSlotName)
```

Blizzard UI call (Era, `Blizzard_CharacterFrame/TBC/PaperDollFrame.lua:1292`):

```lua
local id, textureName, checkRelic = GetInventorySlotInfo(strsub(slotName,10));
```

**Arguments**

- **invSlotName**: `string` - InventorySlotName to query (e.g. "HEADSLOT").

**Returns**

- **invSlotId**: `number` : InventorySlotId - The ID to use to refer to that slot in the other GetInventory functions.
- **textureName**: `string` - The texture to use for the empty slot on the paper doll display.
- **checkRelic**: `boolean`

## GetInviteConfirmationInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Retrieves information about a player that could be invited.

```lua
confirmationType, name, guid, rolesInvalid, willConvertToRaid, level, spec, itemLevel = GetInviteConfirmationInfo(invite)
```

Blizzard UI call (Forever, `Blizzard_LFGUtil/Mainline/LFGUtil.lua:168`):

```lua
local confirmationType, name, guid, rolesInvalid, willConvertToRaid, _, _, _, isCrossFaction, playerFactionGroup, localizedFaction = GetInviteConfirmationInfo(invite);
```

**Arguments**

- **invite**: unknown - return value of function `GetNextPendingInviteConfirmation`

**Returns**

- **confirmationType**: `number` - Integer value related to constants like LE_INVITE_CONFIRMATION_REQUEST
- **name**: `string` - name of the player
- **guid**: `string` - a string containing the hexadecimal representation of the player's GUID. Player-[server ID]-[player UID] (Example: "Player-976-0002FD64")
- **rolesInvalid**: `boolean` - The player has no valid roles.
- **willConvertToRaid**: `boolean` - Inviting this player or group will convert your party to a raid.
- **level**: `number` - player level
- **spec**: `number` - player specialization id. The player specialization name can be requested by `GetSpecializationInfoByID`.
- **itemLevel**: `number` - player item level

## GetInviteReferralInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-12-10

Returns info for Quick join invites.

```lua
outReferredByGuid, outReferredByName, outRelationType, outIsQuickJoin, outClubId = C_PartyInfo.GetInviteReferralInfo(inviteGUID)
```

Blizzard UI call (Era, `Blizzard_StaticPopup_Game/Classic/InviteConfirmationDialog.lua:16`):

```lua
local suggesterGuid, suggesterName, relationship, isQuickJoin = GetInviteReferralInfo(firstInvite);
```

**Arguments**

- **inviteGUID**: `string`

**Returns**

- **outReferredByGuid**: `string`
- **outReferredByName**: `string`
- **outRelationType**: Enum.PartyRequestJoinRelation
- **outIsQuickJoin**: `boolean`
- **outClubId**: `string`

|  |  |  |
|---|---|---|
| + Enum.PartyRequestJoinRelation |  |  |
| Value | Field | Description |
| <center>0</center> | None |  |
| <center>1</center> | Friend |  |
| <center>2</center> | Guild |  |
| <center>3</center> | Club |  |
| <center>4</center> | NumPartyRequestJoinRelations |  |

**Patch changes**

Patch 8.1.0: Moved to `C_PartyInfo.GetInviteReferralInfo`. The previous alias is deprecated. [https://www.townlong-yak.com/framexml/8.1.5/Blizzard_Deprecated/Deprecated_8_1_0.lua#194]
Patch 7.1.0: Added as `GetInviteReferralInfo`.

## GetItemClassInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-12-11

Returns the name of the item type.

```lua
name = GetItemClassInfo(classID)
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionData.lua:228`):

```lua
name = GetItemClassInfo(classID);
```

**Arguments**

- **classID**: `number` - ID of the ItemType

**Returns**

- **name**: `string` - Name of the item type

**Patch changes**

Patch 7.0.3: Added.

## GetItemCooldown

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-05-02

Returns cooldown info for an item ID.

```lua
startTime, duration, enable = GetItemCooldown(itemInfo)
```

**Arguments**

- **itemInfo**: `number,string` :

**Returns**

- **startTime**: `number` - The time when the cooldown started (as returned by GetTime()) or zero if no cooldown.
- **duration**: `number` - The number of seconds the cooldown will last, or zero if no cooldown.
- **enable**: `number` - 1 if the item is ready or on cooldown, 0 if the item is used, but the cooldown didn't start yet (e.g. potion in combat).

**Details**

As of patch 4.0.1, you can no longer use this function to return the Cooldown of an item link or name, you MUST pass in the itemID.

If you need the original behavior, here is a function that simulates that function...

```lua
function GetItemCooldown_Orig(searchItemLink)
	local bagID = 1;
	local bagName = GetBagName(bagID);
	local searchItemName = GetItemInfo(searchItemLink);
	if (searchItemName == nil) then return nil end
	while (bagName ~= nil) do
		local slots = GetContainerNumSlots(bagID);
		for slot = 1, slots, 1 do
			local _, _, _, _, _, _, itemLink = GetContainerItemInfo(bagID, slot);
			if (itemLink ~= nil) then
				local startTime, duration, isEnabled = GetContainerItemCooldown(bagID, slot);
				if (startTime ~= nil and startTime > 0 and itemLink ~= nil) then
					if (searchItemName == itemName) then
						return startTime, duration, isEnabled;
					end
				end
			end
		end
		-- Restart While Loop
		bagID = bagID + 1;
		bagName = GetBagName(bagID);
	end
	return nil;
end
```

## GetItemCount

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-16

Returns the number (or available charges) of an item in the inventory.

```lua
count = GetItemCount(itemInfo [, includeBank, includeUses, includeReagentBank])
```

**Arguments**

- **itemInfo**: `number,string` -
- **includeBank**: `boolean?` - If true, includes the bank
- **includeUses**: `boolean?` - If true, includes each charge of an item similar to `GetActionCount()`
- **includeReagentBank**: `boolean?` - If true, includes the reagent bank

**Returns**

- **count**: `number` - The number of items in your possession, or charges if includeUses is true and the item has charges.

**Patch changes**

Patch 7.2.0: Added *includeReagentBank* optional argument.
Patch 2.3.0: Added *includeUses* optional argument.
Patch 2.0.1: Added.

## GetItemFamily

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Returns the bag type that an item can go into, or for bags the type of items that it can contain.

```lua
bagType = GetItemFamily(itemId or itemName or itemLink)
```

**Arguments**

(itemId or "itemName" or "itemLink")

- **itemId**: `number` - The numeric ID of the item. ie. 12345
- **itemName**: `string` - The Name of the Item, ex: "Hearthstone"
- **itemLink**: `string` - The itemLink, when Shift-Clicking items.

**Returns**

- **bagType**: Bitfield - What type of bags an item can go into or if the item is a container what it can contain

**Details**

New function for 2.4 that allows you to find out what items can go into what bags.  If the item you pass is a container itself it will return what items it can contain since containers can always only go in general purpose bags.  This function only returns info for the items in the item cache just like GetItemInfo. If the item is not in the item cache the function will return *nil*.

 The best way of **testing if an item is a bag** (or quiver) is to GetItemInfo() it and check if the 9th return value is "INVTYPE_BAG". All other tests require localization.

## GetItemGem

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-14

Returns the gem for a socketed equipment item.

```lua
itemName, itemLink = GetItemGem(item, index)
```

**Arguments**

- **item**: `string` - The name of the equipment item (the item must be equipped or in your inventory for this to work) or the ItemLink
- **index**: `number` - The index of the desired gem: 1, 2, or 3

**Returns**

- **itemName**: `string` - The name of the gem at the specified index.
- **itemLink**: `string` : ItemLink

**Details**

- Using the name may be ambiguous if you have more than one of the named item.

**Patch changes**

Patch 2.1.0: Added.

## GetItemIcon

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns the icon texture for an item.

```lua
icon = GetItemIcon(itemID)
```

**Arguments**

- **itemID**: `number` - The ID of the item to query e.g. 23405 for Farstrider's Tunic.

**Returns**

- **icon**: `number` : FileID - Icon texture used by the item.

**Details**

- Unlike `GetItemInfo()`, this function does not require the item to be readily available from the item cache.

## GetItemInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-30

Returns info for an item.

```lua
= GetItemInfo(item)
```

**Arguments**

- **item**: `number,string` :
* Accepts any valid item ID but returns `nil` if the item is not cached yet.
* Accepts an item link, or in `item:%d` format.
* Accepts a localized item name but this requires the item to be or have been in the player's inventory (bags/bank) for that session.

**Returns**

Returns `nil` if the item is not cached yet or does not exist.
- **1. itemName**: `string` - The localized name of the item.
- **2. itemLink**: `string` : ItemLink - The localized link of the item.
- **3. itemQuality**: `Enum.ItemQuality` - The quality of the item, e.g. `2` for Uncommon and `3` for Rare quality items.
- **4. itemLevel**: `number` - The base item level, not including upgrades. See `GetDetailedItemLevelInfo()` for getting the actual item level.
- **5. itemMinLevel**: `number` - The minimum level required to use the item, or `0` if there is no level requirement.
- **6. itemType**: `string` : ItemType - The localized type name of the item: Armor, Weapon, Quest, etc.
- **7. itemSubType**: `string` : ItemType - The localized sub-type name of the item: Bows, Guns, Staves, etc.
- **8. itemStackCount**: `number` - The max amount of an item per stack, e.g. 200 for Runecloth.
- **9. itemEquipLoc**: `string` : ItemEquipLoc - The inventory equipment location in which the item may be equipped e.g. `"INVTYPE_HEAD"`, or an empty string if it cannot be equipped.
- **10. itemTexture**: `number` : FileID - The texture for the item icon.
- **11. sellPrice**: `number` - The vendor price in copper, or `0` for items that cannot be sold.
- **12. classID**: `number` : ItemType - The numeric ID of `itemType`
- **13. subclassID**: `number` : ItemType - The numeric ID of `itemSubType`
- **14. bindType**: `number` : LE_ITEM_BIND - When the item becomes soulbound, e.g. `1` for Bind on Pickup items.
- **15. expacID**: `number` : LE_EXPANSION - The related Expansion, e.g. `8` for Shadowlands. On Classic this appears to be always `254`.
- **16. setID**: `number?` : [ItemSetID](https://wow.tools/dbc/?dbc=itemset) - For example [761](https://www.wowhead.com/item-set=761/winter-garb) for Red Winter Hat (itemID 21524).
- **17. isCraftingReagent**: `boolean` - Whether the item can be used as a crafting reagent.

**Patch changes**

Patch 7.1.0: Added `bindType, expacID, setID, isCraftingReagent` returns.
Patch 7.0.3: Added `classID, subclassID` returns. Item icon is now returned as a FileID rather than a path.

## GetItemInfoInstant

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-30

Returns readily available info for an item.

```lua
itemID, itemType, itemSubType, itemEquipLoc, icon, classID, subclassID = GetItemInfoInstant(item)
```

**Arguments**

- **item**: `number,string` :
* Accepts any valid item ID.
* Accepts an item link, or in `item:%d` format.
* Accepts a localized item name but this requires the item to be or have been in the player's inventory (bags/bank) for that session.

**Returns**

- **itemID**: `number` - ID of the item.
- **itemType**: `string` : ItemType - The localized type name of the item: Armor, Weapon, Quest, etc.
- **itemSubType**: `string` : ItemType - The localized sub-type name of the item: Bows, Guns, Staves, etc.
- **itemEquipLoc**: `string` : ItemEquipLoc - The inventory equipment location in which the item may be equipped e.g. `"INVTYPE_HEAD"`, or an empty string if it cannot be equipped.
- **icon**: `number` : FileID - The texture for the item icon.
- **classID**: `number` : ItemType - The numeric ID of `itemType`
- **subclassID**: `number` : ItemType - The numeric ID of `itemSubType`

**Details**

- This function only returns info that don't require a query to the server. Which has the advantage over `GetItemInfo()` it will always return data for valid items.

**Patch changes**

Patch 7.0.3: Added.

## GetItemQualityColor

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-12-13

Returns the color for an item quality.

```lua
r, g, b, hex = GetItemQualityColor(quality)
```

**Arguments**

- **quality**: `Enum.ItemQuality`

**Returns**

- **r**: `number` - Red component of the color (0 to 1, inclusive).
- **g**: `number` - Green component of the color (0 to 1, inclusive).
- **b**: `number` - Blue component of the color (0 to 1, inclusive).
- **hex**: `string` - UI escape sequence for this color, without the leading "|c".

**Details**

- It is recommended to use the global [ITEM_QUALITY_COLORS](https://www.townlong-yak.com/framexml/9.0.1/UIParent.lua#170) table instead of repeatedly calling this function.

- In particular, `ITEM_QUALITY_COLORS[quality].hex` already includes the leading "|c" escape sequence whereas the fourth return value of this function does not.

- If an invalid quality index is specified, GetItemQualityColor() returns white (same as index 1):
r = 1
g = 1
b = 1
hex = |cffffffff

**Patch changes**

Patch 4.2.0: The fourth return value no longer includes the leading `<nowiki>|c</nowiki>`.
Patch 1.9.1: Added.

## GetItemSpecInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns which specializations an item is useful for.

```lua
specTable = GetItemSpecInfo(itemLink or itemID or itemName [, specTable])
```

**Arguments**

- **itemLink or itemID or itemName**: Mixed : link, id, or name of the item to query.
- **specTable**: `table` - if provided, this table will be populated with the results and returned; otherwise, a new table will be created.

**Returns**

- **specTable**: `table` - if the item is flagged as being for specific specializations, an array containing the SpecializationIDs of specializations of the player's class for which the queried item is suitable; nil if information is unavailable.

**Details**

- The supplied `specTable` is not wiped; only the array keys necessary to return the result are modified.
- Spec information is only available for some items.
- The returned specialization IDs are not sorted. You can use `table.sort` to bring them into the same order as the Specialization pane displays.

**Patch changes**

Patch 5.4.0: Added.

## GetItemSpell

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns the spell effect for an item.

```lua
spellName, spellID = GetItemSpell(itemID or itemString or itemName or itemLink)
```

**Arguments**

One of the following four ways to specify which item to query:
- **itemId**: `number` - Numeric ID of the item.
- **itemName**: `string` - Name of an item owned by the player at some point during this session.
- **itemString**: `string` - A fragment of the itemString for the item, e.g. "item:30234:0:0:0:0:0:0:0" or "item:30234".
- **itemLink**: `string` - The full itemLink.

**Returns**

- **spellName**: `string` - The name of the spell.
- **spellID**: `number` - The spell's unique identifier.

**Details**

- Useful for determining whether an item is usable.

## GetItemStats

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-05-19

__NOTOC__
Returns a table of stats for an item.

```lua
stats = GetItemStats(itemLink, [statTable])
```

**Arguments**

itemLink
String - An item link for which to get stats.
statTable
Table - An optional, empty table that will be filled with stats and returned.  If this parameter is omitted, a new table is returned.

**Returns**

stats
Table - A table of item stats.  If statTable was supplied, it will also be returned.

**Details**

If statTable is supplied, it should be empty.  GetItemStats will add the stats of the item to this table without clearing it first.  Stats left over from a previous call to GetItemStats will be overwritten if present on the new item.  For example, if the table already contains 10 Strength and 20 Stamina and GetItemStats is called on an item with 30 Intellect and 30 Stamina, the new table will contain 10 Strength, 30 Intellect, and 30 Stamina, *not* 50 Stamina.

 local stats = {}
 GetItemStats("item:41002", stats)
 table.wipe(stats)
 GetItemStats("item:41003", stats)

## GetItemSubClassInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-12-11

Returns the name of the item subtype.

```lua
name, isArmorType = GetItemSubClassInfo(classID, subClassID)
```

**Arguments**

- **classID**: `number` - ID of the ItemType
- **subClassID**: `number` - ID of the item subtype

**Returns**

- **name**: `string` - Name of the item subtype
- **isArmorType**: `boolean` - Seems to only return true for `classID 4: Armor - subClassID 0 to 4` Miscellaneous, Cloth, Leather,	Mail, Plate

**Patch changes**

Patch 7.0.3: Added.

## GetLanguageByIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the languages that the character can speak by index.

```lua
language, languageID = GetLanguageByIndex(index)
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Mainline/ChatFrameMenuButton.lua:121`):

```lua
local language, languageID = GetLanguageByIndex(i);
```

**Arguments**

- **index**: `number` - Ranging from 1 up to `GetNumLanguages()`

**Returns**

- **language**: `string`
- **languageID**: `number` : LanguageID

## GetLatestThreeSenders

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns up to three senders of unread mail.

```lua
sender1, sender2, sender3 = GetLatestThreeSenders()
```

Blizzard UI call (Era, `Blizzard_Minimap/Classic/Minimap.lua:254`):

```lua
local sender1,sender2,sender3 = GetLatestThreeSenders();
```

**Returns**

- **sender1, sender2, sender3**: String/nil - Name of the sender ("Bob", "Alliance Auction House", ...), or nil if unavailable.

## GetLFGBootProposal

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns info for a LFG votekick in progress.

```lua
totalVotes, bootVotes, timeLeft, reason = GetLFGBootProposal()
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Mainline/LFDFrame.lua:49`):

```lua
local voteInProgress, didVote, myVote, targetName, totalVotes, bootVotes, timeLeft, reason = GetLFGBootProposal();
```

**Returns**

- **inProgress**: `boolean` - true if a Kick vote is currently in progress, false otherwise.
- **didVote**: `boolean` - true if you have already voted, false otherwise.
- **myVote**: `boolean` - true if you've voted to kick the player, false otherwise.
- **targetName**: `string` - name of the player being voted on.
- **totalVotes**: `number` - total votes cast so far.
- **bootVotes**: `number` - votes in favor of kicking the player cast so far.
- **timeLeft**: `number` - amount of time left to vote.
- **reason**: `string` - reason given for initiating a vote kick vote against a player.

## GetLFGDeserterExpiration

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the time at which you may once again use the dungeon finder after prematurely leaving a group.

```lua
expiryTime = GetLFGDeserterExpiration()
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Mainline/LFDFrame.lua:499`):

```lua
local deserterExpiration = GetLFGDeserterExpiration();
```

**Returns**

- **expiryTime**: `number?` - time (`GetTime()` value) at which you may once again use the dungeon finder; nil if you're not currently under the effects of the deserter penalty.

**Patch changes**

Patch 3.3.3: Added.

## GetLFGDungeonEncounterInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info about a specific encounter in an LFG/RF dungeon.

```lua
bossName, texture, isKilled, unknown4 = GetLFGDungeonEncounterInfo(dungeonID, encounterIndex)
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Shared/LFGFrame.lua:1448`):

```lua
local bossName, _, isKilled = GetLFGDungeonEncounterInfo(dungeonID, i);
```

**Arguments**

- **dungeonID**: `number` - Ranging from 1 to around 2000 in patch 8.1.5
- **encounterIndex**: `number` - Index from 1 to `GetLFGDungeonNumEncounters()`. For multi-part raids, many bosses will never be accessible to players because they were in an earlier 'wing'.

**Returns**

- **bossName**: `string` - The localized name of the encounter in question
- **texture**: `string` - The file path for a texture associated with the encounter, usually an achievement icon. If Blizzard hasn't designated one for the encounter, expect this return to be nil.
- **isKilled**: `boolean` - True if you have killed/looted the boss since the last reset period
- **unknown4**: `boolean` - Unused by Blizzard, has an unknown purpose, and seems to always be false

**Patch changes**

Patch 4.3.0: Added.

## GetLFGDungeonInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for a LFG dungeon.

```lua
name, typeID, subtypeID, minLevel, maxLevel, recLevel, minRecLevel, maxRecLevel, expansionLevel, groupID, textureFilename, difficulty, maxPlayers, description, isHoliday, bonusRepAmount, minPlayers, isTimeWalker, name2, minGearLevel, isScalingDungeon, lfgMapID = GetLFGDungeonInfo(dungeonID)
```

Blizzard UI call (Forever, `Blizzard_LFGUtil/Mainline/LFGUtil.lua:27`):

```lua
local _, typeID, subtypeID, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, lfgMapID = GetLFGDungeonInfo(lfgID);
```

**Arguments**

- **dungeonID**: `number` : LfgDungeonID

**Returns**

- **1. name**: `string` - The name of the dungeon/event
- **2. typeID**: `number` - 1=TYPEID_DUNGEON or LFR, 2=raid instance, 4=outdoor area, 6=TYPEID_RANDOM_DUNGEON
- **3. subtypeID**: `number` - 0=Unknown, 1=LFG_SUBTYPEID_DUNGEON, 2=LFG_SUBTYPEID_HEROIC, 3=LFG_SUBTYPEID_RAID, 4=LFG_SUBTYPEID_SCENARIO, 5=LFG_SUBTYPEID_FLEXRAID
- **4. minLevel**: `number` - Earliest level permitted to walk into the instance portal
- **5. maxLevel**: `nummber` - Highest level permitted to walk into the instance portal
- **6. recLevel**: `nummber` - Recommended level to queue for this dungeon
- **7. minRecLevel**: `number` - Earliest level to queue for this dungeon
- **8. maxRecLevel**: `number` - Highest level to queue for this dungeon
- **9. expansionLevel**: `number` - Refers to `GetAccountExpansionLevel()` values
- **10. groupID**: `number` - Unknown
- **11. textureFilename**: `string` - For example "Interface\LFDFRAME\LFGIcon-%s.blp" where %s is the textureFilename value
- **12. difficulty**: `number` : DifficultyID
- **13. maxPlayers**: `number` - Maximum players allowed
- **14. description**: `string` - Usually empty for most dungeons but events contain descriptions of the event, like Love is in the Air daily or Brewfest, e.g. (string)
- **15. isHoliday**: `boolean` - If true then this is a holiday event
- **16. bonusRepAmount**: `number` - Unknown
- **17. minPlayers**: `number` - Minimum number of players (before the group disbands?); usually nil
- **18. isTimeWalker**: `boolean` - If true then it's Timewalking Dungeon
- **19. name2**: `string` - Currently unknown.  *Note: seems to show the alternative name used by the Instance Lockout interface, as returned by `GetSavedInstanceInfo()`.*
- **20. minGearLevel**: `number` - The minimum average item level to queue for this dungeon; may be 0 if item level is ignored.
- **21. isScalingDungeon**: `boolean`
- **22. lfgMapID**: `number` : InstanceID

**Patch changes**

Patch 8.3.0: Added `lfgMapID` return.
Patch 7.3.5: Added `isScalingDungeon` return.
Patch 7.0.3: Added `isTimeWalker, name2, minGearLevel` returns.
Patch 5.4.0: Added `subtypeID, bonusRepAmount and minPlayers` returns.
Patch 4.3.0: Added. Replaces `LFGGetDungeonInfoByID()`

## GetLFGDungeonNumEncounters

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-07-29

Returns the number of encounters and number of completed encounters for a specified dungeon ID.

```lua
numEncounters, numCompleted = GetLFGDungeonNumEncounters(dungeonID)
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Shared/LFGFrame.lua:1331`):

```lua
local numEncounters, numCompleted = GetLFGDungeonNumEncounters(dungeonID);
```

**Arguments**

- **dungeonID**: `number` : LfgDungeonID

**Returns**

- **numEncounters**: `number` - Number of encounters in the specified dungeon.
- **numCompleted**: `number` - Number of completed encounters in the specified dungeon.

**Patch changes**

Patch 4.3.0: Added.

## GetLFGDungeonRewardCapBarInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the weekly limits reward for a currency (e.g. Valor Point Cap).

```lua
currencyID, DungeonID, Quantity, Limit, overallQuantity, overallLimit, periodPurseQuantity, periodPurseLimit, purseQuantity, purseLimit = GetLFGDungeonRewardCapBarInfo(VALOR_TIER1_LFG_ID)
```

**Arguments**

- **VALOR_TIER1_LFG_ID**: Number: id of the dungeon type for which information is being sought (currently 301)

**Returns**

- **currencyID**: `number` - ID for the currency
- **DungeonID**: `number` - ID for the dungeon type
- **Quantity**: `number` - Quantity gained from basic dungeons
- **Limit**: `number` - Limit gained from basic dungeons
- **overallQuantity**: `number` - Quantity gained from high end dungeons (Zandalari)
- **overallLimit**: `number` - Limit gained from high end dungeons (Zandalari)
- **periodPurseQuantity**: `number` - Quantity gained from all sources (raids)
- **periodPurseLimit**: `number` - Limit gained from all sources (raids)
- **purseQuantity**: `number` - Currently possessed amount
- **purseLimit**: `number` - Limit for possessed amount

## GetLFGProposal

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns information about the current LFD group invite.

```lua
completedEncounters, numMembers, isLeader, isHoliday, proposalCategory = GetLFGProposal()
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Shared/LFGFrame.lua:585`):

```lua
local proposalExists, id, typeID, subtypeID, name, backgroundTexture, role, hasResponded, totalEncounters, completedEncounters, numMembers, isLeader, _, _, isSilent = GetLFGProposal();
```

**Returns**

- **proposalExists**: `boolean` - true if your character has a pending LFD invitation, nil otherwise.
- **id**: `number` - dungeonID (?)
- **typeID**: `number` - LFG type ID - one of `TYPEID_DUNGEON` (1), `TYPEID_RANDOM_DUNGEON` (6).
- **subtypeID**: `number` - One of the `LFG_SUBTYPEID_*` values:
* LFG_SUBTYPEID_DUNGEON = 1
* LFG_SUBTYPEID_HEROIC = 2
* LFG_SUBTYPEID_RAID = 3
* LFG_SUBTYPEID_SCENARIO = 4
* LFG_SUBTYPEID_FLEXRAID = 5
- **name**: `string` - Instance name (unless the invitation is to a random dungeon).
- **texture**: `string` - Invitation background texture name (appended to "Interface\\LFGFrame\\UI-LFG-BACKGROUND-").
- **role**: `string` - Proposed player role; one of "HEALER", "TANK", "DAMAGER", or "NONE".
- **hasResponded**: `boolean` - true if your character has already accepted/rejected the invitation, false otherwise.
- **totalEncounters**: `number` - total number of bosses in the dungeon.
- **completedEncounters**: `number` - number of bosses in the dungeon already killed.
- **numMembers**: `number` - number of members in the proposed party.
- **isLeader**: `boolean` - true if your character is selected to be the party leader, false otherwise.
- **isHoliday**: `boolean` - true if the proposal is for a holiday event queue, false otherwise.
- **proposalCategory**: `number` - queue category; one of the `LE_LFG_CATEGORY` constants.

## GetLFGQueueStats

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for the current LFG queue.

```lua
GetLFGQueueStats(category [, activeID])
```

Blizzard UI call (Forever, `Blizzard_QueueStatusFrame/Mainline/QueueStatusFrame.lua:733`):

```lua
local hasData,  leaderNeeds, tankNeeds, healerNeeds, dpsNeeds, totalTanks, totalHealers, totalDPS, instanceType, instanceSubType, instanceName, averageWait, tankWait, healerWait, damageWait, myWait, queuedTime = GetLFGQueueStats(category, activeID);
```

**Arguments**

The first argument has two forms, affecting how the function behaves (see details):
- **category**: `number` - Depending on which type of LFG you're looking for.
- **activeID**: `number?` - Specific LFG 'forming group' ID

**Returns**

- **hasData**: `boolean`  - indicates if you are in queue
- **leaderNeeds**: `boolean` - if group still needs a leader designated
- **tankNeeds**: `boolean` - waiting for a tank
- **healerNeeds**: `boolean` - waiting for a designated healer
- **dpsNeeds**: `boolean` - needing more DPS'ers
- **totalTanks**: `number` - total tanks needed for this queue
- **totalHealers**: `number` - total healers needed for this queue
- **totalDPS**: `number` - total DPS'ers needed for this queue
- **instanceType**: `number` - unknown relation
- **instanceSubType**: `number` - unknown relation
- **instanceName**: `string` - as selected in LFD Finder
- **averageWait**: `number` - average wait for an entire group to be assembled
- **tankWait**: `number` - average wait time for queuing Tanks
- **healerWait**: `number` - average wait time for queuing Healers
- **dpsWait**: `number` - average wait time for queuing DPS'ers
- **myWait**: `number` - predicted wait time for you
- **queuedTime**: `number` - appears to be the absolute time of when the queue began.  Use against GetTime()
- **activeID**: unknown

**Patch changes**

Patch 5.4.0: Added `activeID` argument/return.

## GetLFGRandomCooldownExpiration

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the time at which you may once again queue for a random dungeon.

```lua
expiryTime = GetLFGRandomCooldownExpiration()
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Mainline/LFDFrame.lua:506`):

```lua
myExpireTime = GetLFGRandomCooldownExpiration();
```

**Returns**

- **expiryTime**: `number?` - time (`GetTime()` value) at which you may once again queue for a random dungeon if you're currently unable to do so, nil otherwise.

**Patch changes**

Patch 3.3.3: Added.

## GetLFGRoles

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the roles the player signed up for in the Dungeon Finder.

```lua
isLeader, isTank, isHealer, isDPS = GetLFGRoles()
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Mainline/LFGList.lua:3629`):

```lua
local _, tank, healer, dps = GetLFGRoles();
```

**Returns**

- **isLeader**: `boolean`  - if you signed up as a candidate for group leader
- **isTank**: `boolean` - if you signed up as a tank
- **isHealer**: `boolean` - if you signed up as a healer
- **isDPS**: `boolean` - if you signed up as DPS

## GetLFGRoleShortageRewards

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Returns info for the LFG Call to Arms rewards.

```lua
eligible, forTank, forHealer, forDamage, itemCount, money, xp = GetLFGRoleShortageRewards(dungeonID, shortageSeverity)
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Mainline/LFDFrame.lua:153`):

```lua
local eligible, forTank, forHealer, forDamage, itemCount, money, xp = GetLFGRoleShortageRewards(dungeonID, i);
```

**Arguments**

- **dungeonID**: `number` : LfgDungeonID - The type of the dungeons to queue for. See table below.
- **shortageSeverity**: `number` - A number from 1 to LFG_ROLE_NUM_SHORTAGE_TYPES. See below for specific shortage types.

**Returns**

eligible, forTank, forHealer, forDamage, itemCount, money, xp  
- **eligible**: `boolean` - Unknown. Possibly whether there are any shortages of this type, possibly whether the player is somehow eligible to participate
- **forTank**: `boolean` - Whether this shortage type applies to the tank role
- **forHealer**: `boolean` - Whether this shortage type applies to the healer role
- **forDamage**: `boolean` - Whether this shortage type applies to the damage role
- **itemCount**: `number` - Unknown. Related to the potential rewards
- **money**: `number` - Unknown. Most likely the amount of money you get as a reward
- **xp**: `number` - Unknown. Most likely the amount of xp you get as a reward

## GetLFGRoleUpdateBattlegroundInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the name of the battleground queue triggering a role check.

```lua
queueName = GetLFGRoleUpdateBattlegroundInfo()
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Mainline/LFDFrame.lua:805`):

```lua
displayName = GetLFGRoleUpdateBattlegroundInfo();
```

**Returns**

- **queueName**: `string` - name of the battleground queue triggering a role check.

**Details**

- While a battleground role check is in progress, `GetLFGRoleUpdate` returns `true` for the first and fifth return values.

**Patch changes**

Patch 5.3.0: Added.

## GetLFGRoleUpdateSlot

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the objectives you are currently flagged to as LFG.

```lua
dungeonID, dungeonType, dungeonSubType = GetLFGRoleUpdateSlot(index)
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Mainline/LFDFrame.lua:807`):

```lua
local dungeonID, dungeonType, dungeonSubType = GetLFGRoleUpdateSlot(1);
```

**Arguments**

- **index**: `number`

**Returns**

- **dungeonID**: `number` : LfgDungeonID
- **dungeonType**: `number`
- **dungeonSubType**: `number`

**Details**

Known dungeon types are defined in [Constants.lua](https://github.com/Gethe/wow-ui-source/blob/9.2.0/Interface/FrameXML/Constants.lua#L777)

```lua
TYPEID_DUNGEON = 1;
TYPEID_RANDOM_DUNGEON = 6;

LFG_SUBTYPEID_DUNGEON = 1;
LFG_SUBTYPEID_HEROIC = 2;
LFG_SUBTYPEID_RAID = 3;
LFG_SUBTYPEID_SCENARIO = 4;
LFG_SUBTYPEID_FLEXRAID = 5;
LFG_SUBTYPEID_WORLDPVP = 6;
```

## GetLFRChoiceOrder

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Seems to be for used ordering the LFR list.

```lua
raidList = GetLFRChoiceOrder([LFRRaidList])
```

**Arguments**

- **LFRRaidList**: `table` - ?

**Returns**

- **raidList**: `table` - Key = ?; Value = Dungeon ID

## GetLootInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-12-10

Returns a table with all of the loot info for the current loot window.

```lua
info = GetLootInfo()
```

**Returns**

- **info**: `table[]`

| Field | Type | Description |
|---|---|---|
| isQuestItem | `boolean?` |  |
| item | `string` | Item Name, e.g. "Linen Cloth" or "65 Copper" |
| locked | `boolean` | Whether you are eligible to loot this item or not. Locked items are by default shown tinted red. |
| quality | `number` | Item Enum_Item.ItemQuality/Quality |
| quantity | `number` | The quantity of the item in a stack. The quantity for coin is always 0. |
| roll | `boolean` |  |
| texture | `number` | Texture FileID |

**Patch changes**

Patch 6.0.2: Added.

## GetLootRollItemInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-22

__NOTOC__
Returns information about the loot event with rollID.

```lua
texture, name, count, quality, bindOnPickUp, canNeed, canGreed, canDisenchant, reasonNeed, reasonGreed, reasonDisenchant, deSkillRequired, canTransmog = GetLootRollItemInfo(rollID)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/GroupLootFrame.lua:317`):

```lua
local texture, name, count, quality, bindOnPickUp, canNeed, canGreed, canDisenchant, reasonNeed, reasonGreed, reasonDisenchant, deSkillRequired, canTransmog = GetLootRollItemInfo(self.rollID);
```

**Arguments**

- **rollID**: `number` - The number increments by 1 for each new roll. The count is not reset by reloading the UI.

**Returns**

- **texture**: `string` - The path of the texture of the item icon.
- **name**: `string` - The name of the item.
- **count**: `number` - The quantity of the item.
- **quality**: `number` - The quality of the item. Starting with 1 for common, going up to 5 for legendary.
- **bindOnPickUp**: `boolean` - Returns 1 when the item is bind on pickup, nil otherwise.
- **canNeed**: `boolean` - Returns 1 when you can roll need on the item, nil otherwise.
- **canGreed**: `boolean` - Returns 1 when you can roll greed on the item, nil otherwise.
- **canDisenchant**: `boolean` - Returns 1 when you can disenchant the item, nil otherwise.
- **reasonNeed**: `number` - See details.
- **reasonGreed**: `number` - See details.
- **reasonDisenchant**: `number` - See details.
- **deSkillRequired**: `number` - Required skill in enchanting to disenchant the item.
- **canTransmog**: `boolean` - Returns 1 when you can transmogrify the item, nil otherwise.

**Details**

The return values reasonNeed/reasonGreed/reasonDisenchant can be numbers from 0 to 5. The following logic is used in FrameXML:

If the player cannot roll need/greed/disenchant, the respective loot button is disabled and gets a tooltip from one of the following global strings, where the number is determined by the return values reasonNeed/reasonGreed/reasonDisenchant:

- LOOT_ROLL_INELIGIBLE_REASON1: "Your class may not roll need on this item."
- LOOT_ROLL_INELIGIBLE_REASON2: "You already have the maximum amount of this item."
- LOOT_ROLL_INELIGIBLE_REASON3: "This item may not be disenchanted."
- LOOT_ROLL_INELIGIBLE_REASON4: "You do not have an Enchanter of skill %d in your group."
- LOOT_ROLL_INELIGIBLE_REASON5: "Need rolls are disabled for this item."

For example *NeedButton.reason = _G["LOOT_ROLL_INELIGIBLE_REASON"..reasonNeed]*. If the player *can* roll need/greed/disenchant the respective value of reasonNeed/reasonGreed/reasonDisenchant returns 0.

**Patch changes**

Patch 1.11: Added *bindOnPickUp* return.

## GetLootRollItemLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Retrieves the itemLink of an item being rolled on.

```lua
itemLink = GetLootRollItemLink(id)
```

**Arguments**

- **id**: `number` - id is a number used by the server to keep track of items being rolled on.  It is generated server side and transmitted to the client.

**Returns**

- **itemLink**: itemLink

## GetLootSlotInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns info for a loot slot.

```lua
lootIcon, lootName, lootQuantity, currencyID, lootQuality, locked, isQuestItem, questID, isActive = GetLootSlotInfo(slot)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/LootFrame.lua:228`):

```lua
local texture, item, quantity, currencyID, itemQuality, locked, isQuestItem, questID, isActive, isCoin = GetLootSlotInfo(slotIndex);
```

**Arguments**

- **slot**: `number` - the index of the loot (1 is the first item, typically coin)

**Returns**

- **lootIcon**: `string` - The path of the graphical icon for the item.
- **lootName**: `string` - The name of the item.
- **lootQuantity**: `number` - The quantity of the item in a stack. *Note: Quantity for coin is always 0.*
- **currencyID**: `number` - The identifying number of the currency loot in slot, if applicable. *Note: Returns nil for slots with coin and regular items.*
- **lootQuality**
 Number - The quality code for that item.
- **locked**: `boolean` - Whether you are eligible to loot this item or not. Locked items are by default shown tinted red.
- **isQuestItem**: `boolean` - Self-explanatory.
- **questID**: `number` - The identifying number for the quest.
- **isActive**: `boolean` - True if the item starts a quest that you are not currently on.

**Details**

- When returning coin data, the 'quantity' is always 0 and the 'item' contains the amount and text.  It also includes a line break after each type of coin.  The linebreak can be removed by string substitution.
 print("coins: "..string.gsub(item,"\n"," "))

**Patch changes**

Patch 8.0.1: Added new fourth return value (currencyID); moved subsequent return values down one

## GetLootSlotLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the item link for a loot slot.

```lua
itemLink = GetLootSlotLink(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/LootFrame.lua:69`):

```lua
local link = GetLootSlotLink(frame:GetSlotIndex());
```

**Arguments**

- **index**: `number` - The index of the item in the list to retrieve info from (1 to GetNumLootItems())

**Returns**

- **itemLink**: `string` - The itemLink for the specified item, or nil if `index` is invalid.

## GetLootSlotType

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-11-06

Returns an integer loot type for a given loot slot.

```lua
slotType = GetLootSlotType(slotIndex)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/LootFrame.lua:92`):

```lua
local lootSlotType = GetLootSlotType(elementData.slotIndex);
```

**Arguments**

- **slotIndex**: `number` - Position in loot window to query, from 1 - `GetNumLootItems()`.

**Returns**

- **slotType**: `number` - Type ID indicating slot content type:
* 0: `LOOT_SLOT_NONE` / `Enum.LootSlotType.None` - No contents
* 1: `LOOT_SLOT_ITEM` / `Enum.LootSlotType.Item` - A regular item
* 2: `LOOT_SLOT_MONEY` / `Enum.LootSlotType.Money` - Gold/silver/copper coin
* 3: `LOOT_SLOT_CURRENCY` / `Enum.LootSlotType.Currency` - Other currency amount, such as Valor Points
<p>As of 10.0.0.46455 the constants LOOT_SLOT_NONE, LOOT_SLOT_ITEM, LOOT_SLOT_MONEY, LOOT_SLOT_CURRENCY are no longer defined. A new enumerator table is defined (Enum.LootSlotType) with the same values.

## GetLootSourceInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-01

Returns information about the source of the objects in a loot slot.

```lua
guid, quantity, ... = GetLootSourceInfo(lootSlot)
```

**Arguments**

- **lootSlot**: `number` - index of the loot slot, ascending from 1 up to `GetNumLootItems()`

**Returns**

(Variable returns: `guid1, quantity1, guid2, quantity2, ...`)
- **guid**: `string` - GUID of the source being looted. Can also return `GameObject` guids for objects like ore veins and herbs, and Item guids for containers like lockboxes.
- **quantity**: `number` - Quantity of the object being looted from this source.

**Patch changes**

Patch 5.0.4: Added.

## GetLootThreshold

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the loot threshold quality for e.g. master loot.

```lua
threshold = GetLootThreshold()
```

Blizzard UI call (Forever, `Blizzard_UnitPopup/Mainline/UnitPopupButtons.lua:795`):

```lua
local color = ITEM_QUALITY_COLORS[GetLootThreshold()].color;
```

**Returns**

- **threshold**: `number` - The minimum quality of item which will be rolled for or assigned by the master looter. The value is 0 to 7, which represents Poor to Heirloom.

## GetMacroBody

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns the body (macro text) of a macro.

```lua
body = GetMacroBody(macro)
```

**Arguments**

- **macro**: `number,string` - Macro index or name.

**Returns**

- **body**: `string?` - The macro body or nothing if the macro doesn't exsist.

## GetMacroIndexByName

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the index for a macro by name.

```lua
macroSlot = GetMacroIndexByName(name)
```

**Arguments**

- **name**: `string` - Macro name to query.

**Returns**

- **macroSlot**: `number` - Macro slot index containing a macro with the queried name, or 0 if no such slot exists.

**Details**

- Slots 1-120 are used for general macros, and 121-138 for character-specific macros.

## GetMacroInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-18

Returns info for a macro.

```lua
name, icon, body = GetMacroInfo(macro)
```

Blizzard UI call (Forever, `Blizzard_MacroUI/Blizzard_MacroUI.lua:299`):

```lua
local name, texture, body = GetMacroInfo(actualIndex);
```

**Arguments**

- **macro**: `number,string` - Macro slot index or the name of the macro. Slots 1 through 120 are general macros; 121 through 138 are per-character macros.

**Returns**

- **name**: `string` - The name of the macro.
- **icon**: `fileID` - Macro icon texture.
- **body**: `string` - Macro contents.

**Patch changes**

Patch 3.0.2: Removed `isLocal` return.

## GetMacroSpell

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information about the spell a given macro is set to cast.

```lua
id = GetMacroSpell(slot or macroName)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/WoWLabs/ActionButtonOverrides.lua:115`):

```lua
local spellID = GetMacroSpell(id);
```

**Arguments**

The sole argument has two forms:
- **slot**: `number` - The macro slot to query.
- **macroName**: `string` - The name of the macro to query.

**Returns**

- **id**: `number` - The ability's spellId.

**Details**

- Action-bar addons use this function to display dynamic macro icons, tooltips and glow effects.  As a macro's cast sequence changes, this function indicates which will be cast next.

**Patch changes**

Patch 8.0.1: Removed original two return values, name and rank.
Patch 4.3.0: Added third return value, id.
Patch 2.3.0: Added.

## GetMasterLootCandidate

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-02-12

Returns the name of an eligible player for receiving master loot by index.

```lua
candidate = GetMasterLootCandidate(slot, index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/GroupLootFrame.lua:271`):

```lua
local name, class, className = GetMasterLootCandidate(LootFrame.selectedSlot, i);
```

**Arguments**

- **slot**: `number` - The loot slot number of the item you want to get information about
- **index**: `number` - The number of the player whose name you wish to return. Typically between 1 and 40.

**Returns**

- **candidate**: `string` - The name of the player.

**Details**

- Only valid if the player is the master looter.

## GetMaxBattlefieldID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the max number of battlefields you can queue for.

```lua
maxBattlefieldID = GetMaxBattlefieldID()
```

Blizzard UI call (Forever, `Blizzard_FrameXMLUtil/PVPUtil.lua:17`):

```lua
for i = 1, GetMaxBattlefieldID() do
```

**Returns**

- **maxBattlefieldID**: `number` - Max number of Battlefields

**Details**

- Replaces `MAX_BATTLEFIELD_QUEUES`

## GetMaxTalentTier

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-08-03

Returns the number of available talent tiers.

```lua
tiers = GetMaxTalentTier()
```

**Returns**

- **tiers**: `number` - number of talent tiers available to the player's character, based on the character's level.

**Details**

- Information concerning levels at which talent tiers become available is stored in the `CLASS_TALENT_LEVELS` global variable, and can be queried like this:
 local _, class = UnitClass("player")
 local tierLevels = CLASS_TALENT_LEVELS[class] or CLASS_TALENT_LEVELS.DEFAULT
 print("Your first talent point is available at level", tierLevels[1]);

**Patch changes**

Patch 5.0.4: added

## GetMerchantItemCostInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns "alternative currency" information about an item.

```lua
itemCount = GetMerchantItemCostInfo(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:725`):

```lua
local itemCount = GetMerchantItemCostInfo(self:GetID());
```

**Arguments**

- **index**: `number` - The index of the item in the merchant's inventory

**Returns**

- **itemCount**: `number` - The number of different types of items required to purchase the item.

**Details**

The itemCount is the number of different types of items required, not how many of those types.  For example, the Scout's Tabard which requires 3 Arathi Basin Marks of Honor and 3 Warsong Gulch Marks of Honor would return a 2 for the item count.  To find out how many of each item is required, use the GetMerchantItemCostItem function.

## GetMerchantItemCostItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns info for the currency cost for a merchant item.

```lua
itemTexture, itemValue, itemLink, currencyName = GetMerchantItemCostItem(index, itemIndex)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:727`):

```lua
local itemTexture, itemValue, itemLink, currencyName = GetMerchantItemCostItem(self:GetID(), i);
```

**Arguments**

- **index**: `number` - Slot in the merchant's inventory to query.
- **itemIndex**: `number` - The index for the required item cost type, ascending from 1 to `itemCount` returned by `GetMerchantItemCostInfo`.

**Returns**

- **itemTexture**: `string` - The texture that represents the item's icon
- **itemValue**: `number` - The number of that item required
- **itemLink**: `string` - An itemLink for the cost item, nil if a currency.
- **currencyName**: `string` - Name of the currency required, nil if an item.

**Details**

- `itemIndex` counts into the number of different "alternate currency" tokens required to buy the item under consideration.  For example, looking at the 25-player Tier 9 vendor, a chestpiece costs 75 Emblems of Triumph and 1 Trophy of the Crusade.  This function would be called with arguments (N,1) to retrieve information about the Emblems and (N,2) to retrieve information about the Trophy, where N is the index of the chestpiece in the merchant window.

## GetMerchantItemID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-29

Returns the itemID of an item of the current merchant window.

```lua
itemID = GetMerchantItemID(Index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:359`):

```lua
local merchantItemID = GetMerchantItemID(index);
```

**Arguments**

- **Index**: `number` - Index

**Returns**

- **itemID**: `itemID` - itemID of Merchant Item at Index

## GetMerchantItemInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

__NOTOC__
Returns info for a merchant item.

```lua
name, texture, price, quantity, numAvailable, isPurchasable, isUsable, extendedCost = GetMerchantItemInfo(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/MerchantFrame.lua:200`):

```lua
name, texture, price, stackCount, numAvailable, isPurchasable, isUsable, extendedCost, currencyID = GetMerchantItemInfo(index);
```

**Arguments**

- **index**: `number` - The index of the item in the merchant's inventory

**Returns**

- **name**: `string` - The name of the item
- **texture**: `string` - The texture that represents the item's icon
- **price**: `number` - The price of the item (in copper)
- **quantity**: `number` - The quantity that will be purchased (the *batch size*, e.g. 5 for vials)
- **numAvailable**: `number` - The number of this item that the merchant has in stock. -1 for unlimited stock.
- **isPurchasable**
- **isUsable**: `number` - Is 1 if the player can use this item, nil otherwise
- **extendedCost**: `number` - Is 1 if the item has extended (PvP) cost info, nil otherwise

**Patch changes**

Patch 7.2.0: Added isPurchasable.

## GetMerchantItemLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns the item link for a merchant item.

```lua
link = GetMerchantItemLink(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:1223`):

```lua
local link = GetMerchantItemLink(button:GetID())
```

**Arguments**

- **index**: `number` - The index of the item in the merchant's inventory

**Returns**

- **itemLink**: `string?` - returns a string that will show as a clickable link to the item

## GetMerchantItemMaxStack

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the maximum stack size for a merchant item.

```lua
maxStack = GetMerchantItemMaxStack(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:714`):

```lua
local maxStack = GetMerchantItemMaxStack(self:GetID());
```

**Arguments**

- **index**: `number` - The index of the item in the merchant's inventory.

**Returns**

- **maxStack**: `number` - The maximum stack size for the item.

## GetMerchantNumItems

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

__NOTOC__
Returns the number of different items a merchant sells.

```lua
numItems = GetMerchantNumItems()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:253`):

```lua
local numMerchantItems = GetMerchantNumItems();
```

**Returns**

- **numItems**: `number` - the number of items the merchant carries.

**Details**

If you are not currently interacting with a merchant, the last known value is returned.

## GetModifiedClick

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the modifier key assigned to the given action.

```lua
key = GetModifiedClick(action)
```

Blizzard UI call (Forever, `Blizzard_FrameXML/SecureTemplates.lua:177`):

```lua
local useMouseoverCasting = GetCVarBool("enableMouseoverCast") and (GetModifiedClick("MOUSEOVERCAST") == "NONE" or IsModifiedClick("MOUSEOVERCAST"));
```

**Arguments**

- **action**: `string` - The action to query. Actions defined by Blizzard:
AUTOLOOTTOGGLE, CHATLINK, COMPAREITEMS, DRESSUP, FOCUSCAST, OPENALLBAGS, PICKUPACTION, QUESTWATCHTOGGLE, SELFCAST, SHOWITEMFLYOUT, SOCKETITEM, SPLITSTACK, STICKYCAMERA, TOKENWATCHTOGGLE

**Returns**

- **key**: `string` - The modifier key assigned to this action. May be one of:
 ALT, CTRL, SHIFT, NONE

## GetMultiCastTotemSpells

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Returns a list of valid spells for a totem bar slot.

```lua
totem1, totem2, totem3, totem4, totem5, totem6, totem7 = GetMultiCastTotemSpells(slot)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/MultiCastActionBarFrame.lua:275`):

```lua
if ( GetTotemInfo(slot) and GetMultiCastTotemSpells(slot) ) then
```

**Arguments**

- **slot**: `number` - The totem bar slot number:
* Call of the Elements
* 133 - Fire
* 134 - Earth
* 135 - Water
* 136 - Air
* Call of the Ancestors
* 137 - Fire
* 138 - Earth
* 139 - Water
* 140 - Air
* Call of the Spirits
* 141 - Fire
* 142 - Earth
* 143 - Water
* 144 - Air

**Returns**

- **totem1**: `number` - The spell Id of the first valid spell for the slot
- **totem2**: `number` - The spell Id of the second valid spell for the slot
- **totem3**: `number` - The spell Id of the third valid spell for the slot
- **totem4**: `number` - The spell Id of the fourth valid spell for the slot
- **totem5**: `number` - The spell Id of the fifth valid spell for the slot
- **totem6**: `number` - The spell Id of the sixth valid spell for the slot
- **totem7**: `number` - The spell Id of the seventh valid spell for the slot

## GetNextAchievement

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the next achievement in a chain.

```lua
nextAchievementID = GetNextAchievement(achievementID)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:1831`):

```lua
nextID, completed = GetNextAchievement(id);
```

**Arguments**

- **achievementID**: `number` - The ID of the Achievement

**Returns**

- **nextAchievementID**: `number` or nil - The ID of the next Achievement in chain.

**Patch changes**

Patch 3.0.2: Added.

## GetNextStableSlotCost

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the next stable slot's cost in copper.

```lua
nextSlotCost = GetNextStableSlotCost()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/PetStable.lua:208`):

```lua
elseif ( GetMoney() >= GetNextStableSlotCost() ) then
```

**Returns**

- **nextSlotCost**: `number` - The cost of the next stable slot in copper.

**Patch changes**

Patch 4.0.1: Removed.

## GetNextTalentLevel

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2020-01-08

Returns the next level that you will receive a talent point. For instance, my 80 receives 81 as a value, and my level 1 receives 10 as a value.

```lua
nextLevel = GetNextTalentLevel([level]);
```

Blizzard UI call (Era, `Blizzard_LevelUpDisplay/Cata/LevelUpDisplay.lua:348`):

```lua
if self.level == GetNextTalentLevel(self.level-1)  then
```

**Arguments**

- **level**: Number - The level to take into account. (defaults to the character's current level).

**Returns**

- **nextLevel**: Number - The level at which your character will gain its next talent point.

**Patch changes**

- Patch 5.0.4: Removed.

## GetNumActiveQuests

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of quests which can be turned in at a non-gossip quest giver.

```lua
nbrActiveQuests = GetGossipActiveQuests()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestFrame.lua:336`):

```lua
local numActiveQuests = GetNumActiveQuests();
```

**Returns**

This returns the number of active quests from a non-gossip quest NPC.
- **nbrActiveQuests**: `number` - The number of active quests.

## GetNumArchaeologyRaces

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns the number of Archaeology races in the game.

```lua
numRaces = GetNumArchaeologyRaces()
```

Blizzard UI call (Forever, `Blizzard_ArchaeologyUI/Blizzard_ArchaeologyUI.lua:138`):

```lua
for raceIndex = 1, GetNumArchaeologyRaces() do
```

**Returns**

- **numRaces**: `number` - The number of Archaeology races in the game.

## GetNumArtifactsByRace

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2023-08-13

Returns the amount of artifacts the player has acquired from the provided race.

```lua
numProjects = GetNumArtifactsByRace(raceIndex)
```

Blizzard UI call (Forever, `Blizzard_ArchaeologyUI/Blizzard_ArchaeologyUI.lua:139`):

```lua
local numProjects = GetNumArtifactsByRace(raceIndex);
```

**Arguments**

- **raceIndex**: `number` - Index of the race to be selected.

**Returns**

- **numProjects**: `number` - Number of artifacts for that race.

**Details**

- Opening the Archaeology window populates the values.
- The value returned is the number of completed artifacts for that race plus one for the in progress artifact. If the player hasn't collected the race's fragments yet, the value will be 0.
- Artifacts are only counted once so no matter how many times an artifact has been repeated it counts as one.

## GetNumAuctionItems

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Retrieves the number of auction items of a certain type.

```lua
batch,count = GetNumAuctionItems(list)
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:947`):

```lua
local numBatchAuctions, totalAuctions = GetNumAuctionItems("list");
```

**Arguments**

(string type)

- **type**: One of the following:
    - **"list"**: Items up for auction, the "Browse" tab in the dialog.
    - **"bidder"**: Items the player has bid on, the "Bids" tab in the dialog.
    - **"owner"**: Items the player has up for auction, the "Auctions" tab in the dialog.

**Returns**

- **batch**: The size of the batch being viewed, 50 for a page view.
- **count**: The total number of items in the query.

For a GetAll query, the batch and count are the same.

**Bug** seen in 4.0.1: If an AH has over 42554 items, *batch* will be retured as 42554, and *count* will be a seemingly random VERY HIGH number - ~1 billion has been seen.

## GetNumAutoQuestPopUps

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns the number of displayed popup quest notifications.

```lua
numPopups = GetNumAutoQuestPopUps()
```

Blizzard UI call (Forever, `Blizzard_ObjectiveTracker/Blizzard_AutoQuestPopUpTracker.lua:18`):

```lua
for i = 1, GetNumAutoQuestPopUps() do
```

**Returns**

- **numPopups**: `number` - number of popup quest notifications

## GetNumAvailableQuests

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of available quests at a non-gossip quest giver.

```lua
nbrAvailableQuests = GetGossipAvailableQuests()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestFrame.lua:337`):

```lua
local numAvailableQuests = GetNumAvailableQuests();
```

**Returns**

This returns the number of available quests from a non-gossip quest NPC.
- **nbrAvailableQuests**: `number` - The number of available quests.

## GetNumBankSlots

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns the number of purchased bank bag slots.

```lua
numSlots, full = GetNumBankSlots()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/BankFrame.lua:212`):

```lua
local numSlots,full = GetNumBankSlots();
```

**Returns**

- **numSlots**: `number` - Number of bag slots already purchased.
- **full**: `boolean` - True if no further slots are available.

## GetNumBattlefields

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the number of available instances for the selected battleground at the battlemaster.

```lua
numBattlefields = GetNumBattlefields()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/BattlefieldFrame.lua:103`):

```lua
local numBattlefields = GetNumBattlefields() + 1;
```

**Returns**

- **numBattlefields**: `number`

**Details**

- Battleground types are selected by `RequestBattlegroundInstanceInfo`(index)

**Patch changes**

Patch 4.0.1: Removed.

## GetNumBattlefieldScores

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Returns the number of players listed in the battlefield scoreboard.
Which is an effective way of counting the players in a battlefield.

```lua
local numBattlefieldScores = GetNumBattlefieldScores()
```

Blizzard UI call (Retail, `Blizzard_PVPMatch/PVPMatchUtil.lua:133`):

```lua
for index = 1, GetNumBattlefieldScores() do
```

## GetNumBattlefieldStats

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Appears to return the number of columns in the battleground/field scoreboard, other than the common ones (Killing Blows, Kills, Deaths, Bonus Honour):

```lua
local numStats = GetNumBattlefieldStats()
```

Blizzard UI call (Era, `Blizzard_FrameXML/TBC/WorldStateFrame.lua:213`):

```lua
local numStatColumns = GetNumBattlefieldStats();
```

**Returns**

- **numStats**: `number` - Number of columns available for the battleground (2 for Warsong Gulch and Arathi Basin, 7 for Alterac Valley)

## GetNumBattlegroundTypes

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2022-07-21

Returns the number of battleground types.

```lua
numBattlegrounds = GetNumBattlegroundTypes()
```

Blizzard UI call (Forever, `Blizzard_PVPUI/Mainline/Blizzard_PVPUI.lua:889`):

```lua
for index = 1, GetNumBattlegroundTypes() do
```

**Returns**

- **numBattlegrounds**: `number` - the number of distinct battleground types offered by the server. The player may not be able to join all of those due to level restrictions.

## GetNumBindings

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of bindings and headers in the key bindings window.

```lua
numKeyBindings = GetNumBindings()
```

Blizzard UI call (Forever, `Blizzard_SettingsDefinitions_Frame/Keybindings.lua:24`):

```lua
for bindingIndex = 1, GetNumBindings() do
```

**Returns**

- **numKeyBindings**: The total number of key bindings (including headers) listed in the key bindings window.

## GetNumBuybackItems

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-08

Returns the number of items available for buyback.

```lua
numItems = GetNumBuybackItems()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:263`):

```lua
local numBuybackItems = GetNumBuybackItems();
```

**Returns**

- **numItems**: `number` - the number of items available for buyback; the maximum index for `GetBuybackItemInfo()`.

**Details**

- Returns 0 when not at a merchant.

## GetNumClasses

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Returns the number of player classes in the game.

```lua
numClasses = GetNumClasses()
```

Blizzard UI call (Forever, `Blizzard_Collections/Classic/Blizzard_HeirloomCollection.lua:177`):

```lua
for index = 1, GetNumClasses() do
```

**Returns**

- **numClasses**: `number`

**Details**

- This returns `11` (Druid) in Classic since it actually returns the highest class ID.

**Patch changes**

Patch 5.0.4: Added.

## GetNumCompanions

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-07

Returns the number of mounts.

```lua
count = GetNumCompanions(type)
```

Blizzard UI call (Era, `Blizzard_CharacterFrame/Wrath/PetPaperDollFrame.lua:150`):

```lua
for i=1,GetNumCompanions(mode) do
```

**Arguments**

- **type**: `string` - Type of companions to count: "CRITTER", or "MOUNT".

**Returns**

- **count**: `number` - The number of companions of a specific type.

**Patch changes**

Patch 5.0.4: Companions are now account-wide. This function only returns the correct value for mounts -- the non-combat companion count is based on the companions the character has acquired prior to the patch. Use the C_PetJournal API to query battle pet-related information.
Patch 3.0.2: Added.

## GetNumComparisonCompletedAchievements

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of completed achievements for the comparison player.

```lua
total, completed = GetNumComparisonCompletedAchievements(achievementID)
```

**Arguments**

- **achievementID**: `number` - ID of the achievement to retrieve information for.

**Returns**

- **total**: `number` - Total number of achievements currently in the game.
- **completed**: `number` - Number of achievements completed by the comparison unit.

**Details**

- Does not include Feats of Strength
- Only accurate after the after SetAchievementComparisonUnit is called and the INSPECT_ACHIEVEMENT_READY event has fired.
- Inaccurate after ClearAchievementComparisonUnit has been called.

**Patch changes**

Patch 3.0.2: Added.

## GetNumCompletedAchievements

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the total and completed number of achievements.

```lua
total, completed = GetNumCompletedAchievements()
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Mainline/Blizzard_AchievementUI.lua:590`):

```lua
numAchievements, numCompleted = GetNumCompletedAchievements(InGuildView());
```

**Returns**

total, completed 

- **total**: `number` - total number of available achievements
- **completed**: `number` - total number of completed achievements

**Details**

Unknown whether this takes Feats of Strength into account.

**Patch changes**

Patch 3.0.2: Added.

## GetNumCrafts

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the number of crafts in the currently opened crafting window. Usually used to loop through all available crafts to perfom  API GetCraftInfo on them.

```lua
numberOfCrafts = GetNumCrafts()
```

Blizzard UI call (Era, `Blizzard_CraftUI/TBC/Blizzard_CraftUI.lua:122`):

```lua
local numCrafts = GetNumCrafts();
```

**Patch changes**

Patch 3.0.2: Removed.

## GetNumDisplayChannels

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-02-06

This function returns the number of channels and headers currently displayed by ChannelFrame. Usually used to loop through all available channels/headers to perfom API GetChannelDisplayInfo on them. 
 
Note that this function only retrieves the number of *visible* channels/headers! Those subchannels that are hidden by a collapsed header are not counted.
----
This is part of the World of Warcraft API

```lua
channelCount = GetNumDisplayChannels()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Mainline/ChatFrameUtilOverrides.lua:141`):

```lua
for i = 1, GetNumDisplayChannels() do
```

## GetNumFactions

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Returns the number of lines in the faction display.

```lua
numFactions = GetNumFactions()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/ReputationFrame.lua:24`):

```lua
local numFactions = GetNumFactions();
```

**Returns**

- **numFactions**: `number` - The number of lines in your faction display (based on known factions and expanded/collapsed faction lines)

## GetNumFilteredAchievements

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of achievements after filtering.

```lua
numFiltered = GetNumFilteredAchievements()
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Mainline/Blizzard_AchievementUI.lua:3560`):

```lua
local numResults = GetNumFilteredAchievements();
```

**Returns**

- **numFiltered**: `number` - The number of achievements that match the search string.

**Patch changes**

Patch 7.0.3: Added.

## GetNumFlexRaidDungeons

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of available Flexible Raid instances.

```lua
numInstances = GetNumFlexRaidDungeons()
```

**Returns**

- **numInstances**: `number` - number of instances available for flexible raid groups.

**Details**

- The return value does not take your character or instance availability into account; it is simply the number of flexible raid instances the client is aware of.

**Patch changes**

Patch 5.4.0: Added.

## GetNumGlyphs

**Versions:** MoP `[----M]` · Wowpedia page edited 2020-04-04

__NOTOC__
Get the number of glyphs available for the character's class.

```lua
numGlyphs = GetNumGlyphs()
```

Blizzard UI call (Era, `Blizzard_GlyphUI/Cata/Blizzard_GlyphUI.lua:241`):

```lua
local numGlyphs = GetNumGlyphs();
```

**Returns**

- **numGlyphs**: Number - the number of glyphs that the character can learn.

## GetNumGlyphSockets

**Versions:** MoP `[----M]` · Wowpedia page edited 2022-09-11

Returns the number of glyph sockets the player will have access to at max level.

```lua
numGlyphSockets = GetNumGlyphSockets();
```

**Returns**

- **numGlyphSockets**: Number - Number of glyph sockets the player will have access to at max level.

**Details**

- Sockets have individual level requirements; not every socket may be usable at the character's particular level.
- Returns the same value as NUM_GLYPH_SLOTS.

## GetNumGroupMembers

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns the number of players in the group.

```lua
numMembers = GetNumGroupMembers([groupType])
```

Blizzard UI call (Forever, `Blizzard_CompactRaidFrames/Blizzard_CompactRaidFrameContainer.lua:471`):

```lua
for i=1, GetNumGroupMembers() do
```

**Arguments**

- **groupType**: `number?`

**Returns**

- **numGroupMembers**: `number` - total number of players in the group (either party or raid), 0 if not in a group.

**Patch changes**

Patch 5.0.4: Replaced `GetNumRaidMembers` and `GetRealNumRaidMembers`.

## GetNumGuildMembers

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

__NOTOC__
Returns the number of total and online guild members.

```lua
numTotalGuildMembers, numOnlineGuildMembers, numOnlineAndMobileMembers = GetNumGuildMembers()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:2915`):

```lua
local totalMembers, onlineMembers = GetNumGuildMembers();
```

**Returns**

- **numTotalGuildMembers**: `number` - Total number of players in the Guild, or 0 if not in a guild.
- **numOnlineGuildMembers**: `number` - Number of players currently online in Guild, or 0 if not in a guild.
- **numOnlineAndMobileMembers**: `number` - Number of players currently online in Guild (includes players online through the mobile application), or 0 if not in a guild.

**Details**

You may need to call GuildRoster() first in order to obtain correct data. May return wrong values immediately after quitting a guild. Maximum returned value is 500.

There is another problem with the return values as they depend on SetGuildRosterShowOffline() setting. A simple program like

    DEFAULT_CHAT_FRAME:AddMessage("Firing SetGuildRosterShowOffline(false)");
    SetGuildRosterShowOffline(false)
    DEFAULT_CHAT_FRAME:AddMessage("GetNumGuildMembers(): "..tostring(GetNumGuildMembers()));
    DEFAULT_CHAT_FRAME:AddMessage("Firing SetGuildRosterShowOffline(true)");
    SetGuildRosterShowOffline(true)
    DEFAULT_CHAT_FRAME:AddMessage("GetNumGuildMembers(): "..tostring(GetNumGuildMembers()));

will show the difference.

Take care, if your function called by `GUILD_ROSTER_UPDATE` event handling wants to set the show offline status via SetGuildRosterShowOffline(). This may cause, due to guild roster updates, a loop, where a user that has opened the guild panel can't switch the status anymore, even if you reset the original status in your function.

This is because SetGuildRosterShowOffline() fires an `GUILD_ROSTER_UPDATE` event if changed.

## GetNumLanguages

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of languages your character can speak.

```lua
numLanguages = GetNumLanguages()
```

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Mainline/ChatFrameMenuButton.lua:120`):

```lua
for i = 1, GetNumLanguages() do
```

**Returns**

- **numLanguages**: `number`

## GetNumLootItems

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of items in the loot window.

```lua
numLootItems = GetNumLootItems()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/LootFrame.lua:227`):

```lua
for slotIndex = 1, GetNumLootItems() do
```

**Returns**

- **numLootItems**: `number` - The slot number of the last item in the loot window.

## GetNumMacros

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of account and character macros.

```lua
global, perChar = GetNumMacros()
```

Blizzard UI call (Forever, `Blizzard_MacroUI/Blizzard_MacroIconSelector.lua:52`):

```lua
local numAccountMacros, numCharacterMacros = GetNumMacros();
```

**Returns**

- **global**: `number` - Number of macros accessible to all characters.
- **perChar**: `number` - Number of macros accessible to the current character only.

## GetNumPetitionNames

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the number of signatures on the current petition.

```lua
numNames = GetNumPetitionNames()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/PetitionFrame.lua:39`):

```lua
local numNames = GetNumPetitionNames();
```

**Returns**

- **numNames**: `number` - The number of names that have signed the petition

## GetNumQuestChoices

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of available rewards for the current quest.

```lua
numChoices = GetNumQuestChoices()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestFrame.lua:743`):

```lua
local numChoices = GetNumQuestChoices();
```

**Returns**

- **numChoices**: `number` - number of rewards the player can choose between.

## GetNumQuestItems

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of required items to complete the current quest.

```lua
numRequiredItems = GetNumQuestItems()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestFrame.lua:231`):

```lua
local numRequiredItems = GetNumQuestItems();
```

**Returns**

- **numRequiredItems**: `number` - The number of required items for the quest

## GetNumQuestLeaderBoards

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns the number of objectives for a quest.

```lua
numQuestLogLeaderBoards = GetNumQuestLeaderBoards([questID])
```

Blizzard UI call (Forever, `Blizzard_ObjectiveTracker/Blizzard_QuestObjectiveTracker.lua:212`):

```lua
local numObjectives = GetNumQuestLeaderBoards(questLogIndex);
```

**Arguments**

<big>**Arguments**</big>
- **questID**: `number` - Identifier of the quest. If not provided, default to the currently selected Quest, via SelectQuestLogEntry().

<big>**Returns**</big>
- **numQuestLogLeaderBoards**: `number` - The number of objectives this quest possesses (Can be 0).

**Details**

Previous versions of this page stated that the function returns three values, but did not list what the other two values were.

## GetNumQuestLogChoices

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of options someone has when getting a quest item.

```lua
numQuestChoices = GetNumQuestLogChoices(questID, [includeCurrencies])
```

Blizzard UI call (Forever, `Blizzard_BoostTutorial/Blizzard_TutorialLogic.lua:1964`):

```lua
for i = 1, GetNumQuestLogChoices(questID) do
```

**Arguments**

- **questID**: `number`
- **includeCurrencies**: `boolean?`

**Returns**

- **numQuestchoices**: `number` - The number of quest item options for this quest

## GetNumQuestLogEntries

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns the number of entries in the quest log.

```lua
numEntries, numQuests = GetNumQuestLogEntries()
```

Blizzard UI call (Forever, `Blizzard_Game/Classic/EventImplementation.lua:152`):

```lua
local _numEntries, numQuests = GetNumQuestLogEntries();
```

**Returns**

- **numEntries**: `number` - Number of entries in the Quest Log, including collapsable zone headers.
- **numQuests**: `number` - Number of actual quests in the Quest Log, not counting zone headers.

## GetNumQuestLogRewards

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of unconditional rewards for the current quest in the quest log.

```lua
numQuestRewards = GetNumQuestLogRewards()
```

Blizzard UI call (Forever, `Blizzard_AdventureMap/AM_QuestDialog.lua:124`):

```lua
for itemIndex = 1, GetNumQuestLogRewards(self.questID) do
```

**Returns**

- **numQuestRewards**: `number` - The number of rewards for this quest

**Details**

- This refers to items always awarded upon quest completion; for quests where the player is allowed to choose a reward, see `GetNumQuestLogChoices()`.

## GetNumQuestRewards

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of unconditional rewards at a quest giver.

```lua
numRewards = GetNumQuestRewards()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestInfo.lua:646`):

```lua
numQuestRewards = GetNumQuestRewards();
```

**Returns**

- **numRewards**: `number` - number of unconditional item rewards.

## GetNumQuestWatches

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-10

Returns the number of tracked quests.

```lua
numWatches = GetNumQuestWatches()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/QuestLogFrame.lua:626`):

```lua
for i=1, GetNumQuestWatches() do
```

**Returns**

- **numWatches**: `number`

## GetNumRewardCurrencies

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns the number of currency rewards for the quest currently being viewed in the quest log or quest info frame.

```lua
numCurrencies = GetNumRewardCurrencies()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:481`):

```lua
numQuestCurrencies = 0;--GetNumRewardCurrencies();
```

**Returns**

- **numCurrencies**: `number` - The number of currency rewards

## GetNumRFDungeons

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of available Raid Finder dungeons.

```lua
numRFDungeons = GetNumRFDungeons()
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Shared/RaidFinder.lua:53`):

```lua
for i=1, GetNumRFDungeons() do
```

**Returns**

- **numRFDungeons**: `number` - Number of Raid Finder dungeons

## GetNumSavedInstances

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of instances for which the character is locked out.

```lua
numInstances = GetNumSavedInstances()
```

Blizzard UI call (Forever, `Blizzard_RaidFrame/Mainline/RaidFrame.lua:183`):

```lua
for index = 1, GetNumSavedInstances() do
```

**Returns**

- **numInstances**: `number` - number of instances with available lockouts, 0 if none.

**Details**

- Returns the number of records that can be queried via `GetSavedInstanceInfo`(...).
- The count returned includes not just locked instances, but expired and extended lockouts as well.
- The count does not include world bosses, which use `GetNumSavedWorldBosses()`.

**Patch changes**

Patch 1.11.0: Added.

## GetNumSavedWorldBosses

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of world bosses the player currently cannot receive loot from.

```lua
numSavedWorldBosses = GetNumSavedWorldBosses()
```

Blizzard UI call (Forever, `Blizzard_RaidFrame/Mainline/RaidFrame.lua:187`):

```lua
for index = 1, GetNumSavedWorldBosses() do
```

**Returns**

- **numSavedWorldBosses**: `number` - number of world bosses the player is saved for.

**Patch changes**

Patch 5.4.0: Added.

## GetNumShapeshiftForms

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2010-10-20

Returns the number of shapeshift buttons (stances for Warriors, auras for Paladins, forms for Druids, etc) the player currently has.  
The function might return 0 if called before the event UNIT_AURA has fired off.

Blizzard UI call (Forever, `Blizzard_BoostTutorial/Blizzard_BoostTutorial.lua:130`):

```lua
for i = 1, GetNumShapeshiftForms() do
```

## GetNumSkillLines

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the number of skill lines in the skill window, including headers.

```lua
numSkills = GetNumSkillLines()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/SkillFrame.lua:290`):

```lua
local numSkills = GetNumSkillLines();
```

**Returns**

- **numSkills**: `number`

**Patch changes**

Patch 4.0.1: Removed.

## GetNumSockets

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-06-09

__NOTOC__
Returns the number of sockets for an item in the socketing window.

**Arguments**

none

**Returns**

Sockets
Number - The number of sockets in the item currently in the item socketing window.  If the item socketing window is closed, 0.

**Details**

This function is only useful if the item socketing window is currently visible.

## GetNumSpecGroups

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of specialization group (dual specs) the player has.

```lua
numSpecGroups = GetNumSpecGroups([b])
```

Blizzard UI call (Era, `Blizzard_TalentUI/Mists/Blizzard_TalentUI.lua:531`):

```lua
local activeTalentGroup, numTalentGroups = C_SpecializationInfo.GetActiveSpecGroup(false), GetNumSpecGroups(false);
```

**Arguments**

- **b**: `boolean` - In theory this returns information for the inspected target instead of the player. In practice, this seems to return 0 if true. Defaults to false.

**Returns**

- **numSpecGroups**: `number` - number of available specialization groups; 1 for characters that have not learned dual-specializations, 2 for those that have.

**Patch changes**

Patch 5.0.4: Replaced `GetNumTalentGroups`.

## GetNumSpecializations

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-17

Returns the number of available specializations.

```lua
numSpecializations = GetNumSpecializations([isInspect, isPet])
```

Blizzard UI call (Forever, `Blizzard_FrameXML/WardrobeCustomSets.lua:450`):

```lua
for specIndex = 1, GetNumSpecializations() do
```

**Arguments**

- **isInspect**: `boolean` - if true, return information for the inspected unit; false by default
- **isPet**: `boolean` - if true, return information for the player's pet; false by default
If both arguments are false, the function returns information concerning the player.

**Returns**

- **numSpecialization**: `number` - number of available specializations.

**Patch changes**

Patch 5.0.4: Replaced `GetNumTalentTabs`.

## GetNumSpecializationsForClassID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of specializations available to a particular class.

```lua
numSpecializations = GetNumSpecializationsForClassID(classID)
```

**Arguments**

- **classID**: `number` : ClassId

**Returns**

- **numSpecializations**: `number` - number of specializations available to characters of the specified class.

**Details**

- Druids currently have 4 available specializations, demon hunters have 2; other classes have 3.

**Patch changes**

Patch 5.0.4: Added.

## GetNumSpellTabs

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns the number of tabs in the spellbook.

```lua
numTabs = GetNumSpellTabs()
```

Blizzard UI call (Era, `Blizzard_FrameXMLBase/Classic/IconDataProviderOverrides.lua:5`):

```lua
for i = 1, GetNumSpellTabs() do
```

**Returns**

- **numTabs**: `number` - number of ability tabs in the player's spellbook (e.g. 4 -- "General", "Arcane", "Fire", "Frost")

**Details**

- Each of the player's professions also gets a spellbook tab, but these tabs are not included in the count returned by this function.

## GetNumStableSlots

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the amount of stable slots.

```lua
numSlots = GetNumStableSlots()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/PetStable.lua:74`):

```lua
local numSlots = GetNumStableSlots();
```

**Returns**

- **numSlots**: `number`

**Patch changes**

Patch 4.0.1: Removed.

## GetNumSubgroupMembers

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns the number of other players in the party or raid subgroup.

```lua
numSubgroupMembers = GetNumSubgroupMembers([groupType])
```

Blizzard UI call (Forever, `Blizzard_CompactRaidFrames/Blizzard_CompactRaidFrameContainer.lua:378`):

```lua
for i=1, GetNumSubgroupMembers() do
```

**Arguments**

- **groupType**: `number?`

**Returns**

- **numSubgroupMembers**: `number` - number of players in the player's sub-group, excluding the player.

**Patch changes**

Patch 5.0.4: Replaced `GetNumPartyMembers` and `GetRealNumPartyMembers`.

## GetNumTalentGroups

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-11-01

Returns the total number of talent groups for the player.

```lua
num = GetNumTalentGroups([isInspect])
```

Blizzard UI call (Era, `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:532`):

```lua
local activeTalentGroup, numTalentGroups = C_SpecializationInfo.GetActiveSpecGroup(false, PlayerTalentFrame.pet), GetNumTalentGroups(false, PlayerTalentFrame.pet);
```

**Arguments**

- **isInspect**: `boolean? default=false`

**Returns**

- **num**: `number` - The number of talent groups. `1` by default, `2` if Dual Talent Specialization is purchased.

**Details**

- Using `isInspect` requires calling `NotifyInspect()` and awaiting `INSPECT_READY`. If not done, it returns information for the player instead.

## GetNumTalents

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the amount of talents for a specialization.

```lua
numTalents = GetNumTalents(tabIndex)
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Cata/TalentFrameBase.lua:67`):

```lua
local numTalents = GetNumTalents(selectedTab, TalentFrame.inspect, TalentFrame.pet);
```

**Arguments**

- **tabIndex**: `number` - Ranging from 1 to `GetNumTalentTabs()`

**Returns**

- **numTalents**: `number` - The amount of talents offered by a specialization.

**Patch changes**

Patch 6.0.2: Removed.

## GetNumTalentTabs

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the total number of talent tabs for the player.

```lua
numTabs = GetNumTalentTabs([isInspect])
```

Blizzard UI call (Era, `Blizzard_FrameXML/Classic/TalentFrameBase_Shared.lua:327`):

```lua
numTabs = GetNumTalentTabs(inspect, pet);
```

**Arguments**

- **isInspect**: `boolean` - Optional, will return the number of talent tabs for the current inspect target if true (see `NotifyInspect`).

**Returns**

- **numTabs**: `number` - The number of talent tabs available (for example Elemental, Enhancement, and Restoration for Shamans).

**Patch changes**

Patch 5.0.4: Removed.
Patch 2.3.0: Added `inspect, pet` arguments.

## GetNumTrackedAchievements

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the number of tracked achievements.

```lua
numTracked = GetNumTrackedAchievements()
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:934`):

```lua
local count = GetNumTrackedAchievements();
```

**Returns**

- **numTracked**: `number` - number of achievements you are currently tracking, up to 10.

**Patch changes**

Patch 3.1.0: Added.

## GetNumTradeSkills

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Get the number of trade skill entries (including headers)

```lua
numSkills = GetNumTradeSkills()
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:202`):

```lua
local numTradeSkills = GetNumTradeSkills();
```

**Returns**

- **numSkills**: `number` - The number of trade skills which are available (including headers)

**Patch changes**

Patch 7.0.3: Removed.

## GetNumTrainerServices

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the number of trainer services.
----
- ***Returns***
- **numTrainerServices**: `number` : Total number of trainer services (used like index). Note that if you are working with an invalid target (for example, a merchant) the return value will be the last valid value, rather than 0.
----
- ***Example***
Prints the number of trainer services to the chatwindow

```lua
numTrainerServices = GetNumTrainerServices()
ChatFrame1:AddMessage(GetNumTrainerServices());
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Mainline/Blizzard_TrainerUI.lua:460`):

```lua
local numTrainerServices = GetNumTrainerServices();
```

## GetNumUnspentTalents

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the number of unspent talents.

```lua
numUnspentTalents = GetNumUnspentTalents()
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Mainline/TalentFrameBase.lua:140`):

```lua
local numUnspentTalents = GetNumUnspentTalents();
```

**Returns**

- **numUnspentTalents**: `number` - Number of unspent talents -- level-appropriate talent tiers in which the player has not selected a talent.

**Patch changes**

Patch 5.0.4: Replaced `GetUnspentTalentPoints`.

## GetOptOutOfLoot

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if the player is automatically passing on all loot.

```lua
optedOut = GetOptOutOfLoot()
```

Blizzard UI call (Forever, `Blizzard_UnitPopupShared/UnitPopupSharedButtonMixins.lua:3439`):

```lua
return OPT_OUT_LOOT_TITLE:format(GetOptOutOfLoot() and YES or NO);
```

**Returns**

- **optedOut**: `boolean` - 1 if the player is currently passing on all loot, nil otherwise.

## GetOwnerAuctionItems

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Updates owned auction list.

```lua
GetOwnerAuctionItems()
```

Blizzard UI call (Era, `Blizzard_AuctionUI/Classic/Blizzard_AuctionUI.lua:316`):

```lua
GetOwnerAuctionItems(AuctionFrameAuctions.page);
```

**Details**

Manually calling this function doesn't appear to do anything by itself. Having an event handler registered for the event, calling it shortly after an auction is posted or calling it in an OnShow handler can make it work.

## GetPartyAssignment

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns true if a group member is assigned the main tank/assist role.

```lua
isAssigned = GetPartyAssignment(assignment [, raidmember, exactMatch])
```

Blizzard UI call (Forever, `Blizzard_UnitPopupShared/UnitPopupSharedButtonMixins.lua:2111`):

```lua
if not (GetPartyAssignment("MAINTANK", unit) or GetPartyAssignment("MAINASSIST", unit)) then
```

**Arguments**

- **assignment**: `string` - The role to search, either "MAINTANK" or "MAINASSIST" (not case-sensitive).
- **raidmember**: `string` : UnitId
- **exactMatch**: `boolean`

**Returns**

- **isAssigned**: `boolean`

**Patch changes**

Patch 2.0.1: Added.

## GetPersonalRatedInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information about the player's personal PvP rating in a specific bracket.

```lua
rating, seasonBest, weeklyBest, seasonPlayed, seasonWon, weeklyPlayed, weeklyWon, cap = GetPersonalRatedInfo(index)
```

Blizzard UI call (Forever, `Blizzard_PVPUI/Mainline/Blizzard_PVPUI.lua:1372`):

```lua
local rating, seasonBest, weeklyBest, seasonPlayed, seasonWon, weeklyPlayed, weeklyWon, lastWeeksBest, hasWon, pvpTier, ranking, roundsSeasonPlayed, roundsSeasonWon, roundsWeeklyPlayed, roundsWeeklyWon = GetPersonalRatedInfo(bracketIndex);
```

**Arguments**

- **index**: `number` - PvP bracket index ascending from 1 for 2v2, 3v3, 5v5 and 10v10 rated battlegrounds.

**Returns**

- **rating**: `number` - the player's current rating.
- **seasonBest**: `number` - the player's season best rating.
- **weeklyBest**: `number` - the player's weekly best rating.
- **seasonPlayed**: `number` - number of games played in this bracket this season.
- **seasonWon**: `number` - number of games won in this bracket this season.
- **weeklyPlayed**: `number` - number of games played in this bracket this week.
- **weeklyWon**: `number` - number of games won in this bracket this season.
- **cap**: `number` - projected conquest cap in points.

**Patch changes**

Patch 5.4.0: Added.

## GetPetActionCooldown

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Returns cooldown info for an action on the pet action bar.

```lua
startTime, duration, enable = GetPetActionCooldown(index)
```

Blizzard UI call (Forever, `Blizzard_GamepadActionBars/Camelot/PetActionFlyoutButton.lua:86`):

```lua
local start, duration, enable = GetPetActionCooldown(self:GetPetActionID());
```

**Arguments**

- **index**: `number` - The index of the pet action button you want to query for cooldown info.

**Returns**

- **startTime**: `number` - The time when the cooldown started (as returned by GetTime()) or zero if no cooldown
- **duration**: `number` - The number of seconds the cooldown will last, or zero if no cooldown
- **enable**: `boolean` - 0 if no cooldown, 1 if cooldown is in effect (probably)

## GetPetActionInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-21

__NOTOC__
Returns info for an action on the pet action bar.

```lua
name, texture, isToken, isActive, autoCastAllowed, autoCastEnabled, spellID, checksRange, inRange = GetPetActionInfo(index)
```

Blizzard UI call (Forever, `Blizzard_GamepadActionBars/Camelot/PetActionFlyoutButton.lua:91`):

```lua
local _, _, _, _, _, _, _, checksRange, inRange = GetPetActionInfo(self:GetPetActionID());
```

**Arguments**

- **index**: `number` - The index of the pet action button you want to query.

**Returns**

- **name**: `string` - The name of the action (or its global ID if isToken is true).
- **texture**: `string` - The name (or its global ID, if isToken is true) of the texture for the action.
- **isToken**: `boolean` - Indicates if the action is a reference to a global action, or not (guess)
- **isActive**: `boolean` - Returns true if the ability is currently active.
- **autoCastAllowed**: `boolean` - Returns true if this ability can use autocast.
- **autoCastEnabled**: `boolean` - Returns true if autocast is currently enabled for this ability.
- **;spellID**: `number` - Returns the spell ID associated with this ability.
- **checksRange**: `boolean` - Returns true if this ability has a numeric range requirement.
- **inRange**: `boolean` - Returns true if this ability is currently in range.

**Details**

Information based on a post from Sarf plus some guesswork, so may not be 100% accurate

## GetPetActionSlotUsable

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-21

Indicates if the current player's pet can currently use the specified pet action.
isUsable = GetPetActionSlotUsable(index)

Blizzard UI call (Forever, `Blizzard_GamepadActionBars/Camelot/PetActionFlyoutButton.lua:104`):

```lua
if GetPetActionSlotUsable(self:GetPetActionID()) then
```

**Arguments**

- **index**: `number` - The index of the pet action button you want to query.

**Returns**

- **isUsable**: `boolean` - Returns true if the pet action is currently usable, false otherwise.

## GetPetExperience

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Returns the pet's current and total XP required for the next level.

```lua
currXP, nextXP = GetPetExperience()
```

Blizzard UI call (Forever, `Blizzard_StatusTrackingBar/Camelot/PetExpBar.lua:9`):

```lua
local currXP, nextXP = GetPetExperience();
```

**Returns**

- **currXP**: `number` - The current XP total
- **nextXP**: `number` - The XP total required for the next level

## GetPetFoodTypes

**Versions:** Retail, Era, TBC, MoP `[-RETM]` · Wowpedia page edited 2022-06-09

Returns the food types the pet can eat.

```lua
petFoodList = { GetPetFoodTypes() }
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/PetStable.lua:143`):

```lua
PetStablePetInfo.tooltip = format(PET_DIET_TEMPLATE, BuildListString(GetPetFoodTypes()));
```

**Returns**

multiple Strings (not a table)

## GetPetHappiness

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the pet's happiness, damage percentage, and loyalty gain rate.

```lua
happiness, damagePercentage, loyaltyRate = GetPetHappiness()
```

Blizzard UI call (Era, `Blizzard_UnitFrame/Classic/PetFrame.lua:169`):

```lua
local happiness, damagePercentage, loyaltyRate = GetPetHappiness();
```

**Returns**

- **happiness**: `number` - the numerical happiness value of the pet (1 = unhappy, 2 = content, 3 = happy)
- **damagePercentage**: `number` - damage modifier, happiness affects this (unhappy = 75%, content = 100%, happy = 125%)
- **loyaltyRate**: `number` - the rate at which your pet is currently gaining loyalty (< 0, losing loyalty, > 0, gaining loyalty)

**Patch changes**

Patch 4.1.0: Removed.

## GetPetitionInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns info for the petition being viewed.

```lua
petitionType, title, bodyText, maxSigs, originator, isOriginator, minSigs = GetPetitionInfo()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/PetitionFrame.lua:8`):

```lua
local petitionType, title, bodyText, maxSignatures, originatorName, isOriginator, minSignatures = GetPetitionInfo();
```

**Returns**

- **petitionType**: `string` - The type of petition (ex. "guild" or "arena")
- **title**: `string` - The title of the group being created
- **bodyText**: `string` - The body text of the petition
- **maxSigs**: `number` - The maximum number of signatures allowed on the petition
- **originator**: `string` - The name of the person who started the petition
- **isOriginator**: `boolean` - Whether the player is the originator of the petition
- **minSigs**: `number` - The minimum number of signatures required for the petition

## GetPetLoyalty

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns pet loyalty flavor text.

```lua
petLoyaltyText = GetPetLoyalty()
```

Blizzard UI call (Era, `Blizzard_CharacterFrame/TBC/PetPaperDollFrame.lua:65`):

```lua
PetLoyaltyText:SetText(GetPetLoyalty());
```

**Returns**

- **petLoyaltyText**: `string` - The localized pet loyalty level, i.e. `"(Loyalty Level 6) Best Friend"`.

**Patch changes**

Patch 3.0.2: Removed. Pets now have talents rather than trainable skills.

## GetPetTrainingPoints

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Gets the training point information about the current pet.

```lua
totalPoints, spent = GetPetTrainingPoints()
```

Blizzard UI call (Era, `Blizzard_CharacterFrame/TBC/PetPaperDollFrame.lua:76`):

```lua
local totalPoints, spent = GetPetTrainingPoints();
```

**Returns**

- **totalPoints**: `number` - The total of points spent and points available.
- **spent**: `number` - The number of points spent.

**Patch changes**

Patch 3.0.2: Removed. Pets now have talents rather than trainable skills.

## GetPlayerTradeMoney

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the amount of money the player has in the trade window.
----
- ***Arguments***
(none)
----
- ***Returns***
- **playerTradeMoney**: `string` : A string in the format of ggggsscc where g is gold, s is silver, and c is copper.
----
- ***Example***
- ***Result***
This function will return a string "692214", for 69g 22s 14c.
----
- ***Description***
 Retreives the amount of money the current user (you) are giving to another player for a trade session.

```lua
playerTradeMoney = GetPlayerTradeMoney()
x = GetPlayerTradeMoney();
```

Blizzard UI call (Forever, `Blizzard_MoneyFrame/Shared/MoneyFrame.lua:242`):

```lua
local money = (GetMoney() - GetCursorMoney() - GetPlayerTradeMoney());
```

## GetPossessInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for an action on the possession bar.

```lua
texture, spellID, enabled = GetPossessInfo(index)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/PossessActionBar.lua:32`):

```lua
texture, spellID, enabled = GetPossessInfo(i);
```

**Arguments**

- **index**: `number` - The slot of the possess bar to check, ascending from 1.

**Returns**

- **texture**: `string` - The icon texture used for this slot, nil if the slot is empty
- **spellID**: `number` - The name of the action in this slot, nil if the slot is empty.
- **enabled**: `boolean` - true if there is an action in this slot, nil otherwise.

**Details**

- The possession bar is shown by the default UI (like a stance bar) while the player is controlling another target, such as while channeling Mind Control.
- Typically, the first slot contains the spell used to control the other unit (which does nothing), while the second slot has a "Cancel" action that ends the effect.

**Patch changes**

Patch 8.0.1: The second parameter was changed from spell name to spell ID. [https://us.battle.net/forums/en/wow/topic/20762318007]

## GetPreviousAchievement

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the previous achievement in a chain.

```lua
previousAchievementID = GetPreviousAchievement(achievementID)
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:1264`):

```lua
baseAchievementID = GetPreviousAchievement(baseAchievementID);
```

**Arguments**

- **achievementID**: `number` - The ID of the Achievement

**Returns**

- **previousAchievementID**: `number` or nil - The ID of the previous Achievement in chain.

**Patch changes**

Patch 3.0.2: Added.

## GetPrimaryTalentTree

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2020-04-01

Returns the index of your primary talent tree.

```lua
primaryTabId = GetPrimaryTalentTree([isInspect[, isPet[, talentGroup]]])
```

**Arguments**

- **isInspect**: Boolean (Optional) - If true returns the information for the inspected unit instead of the player.
- **isPet**: Boolean (Optional) - If true returns the information for the inspected pet.
- **talentGroup**: Number (Optional) - The number of the talentgroup you want to look at. i.e. 1 for Primary, 2 for Secondary.

**Returns**

- **primaryTabId**: Number - Returns the index of the tab with the most number of talents in it, i.e. the primary talent tree (1, 2, or 3), or nil if no primary tree has been selected.

**Details**

- Talent information is not available until `PLAYER_ALIVE` has fired.

**Patch changes**

- Patch 5.0.4: Replaced by `GetSpecialization`.
- Patch 4.0.1: Added.

## GetProfessionInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-12-13

Gets details on a profession from its index including name, icon, and skill level.

```lua
name, icon, skillLevel, maxSkillLevel, numAbilities, spelloffset, skillLine, skillModifier, specializationIndex, specializationOffset = GetProfessionInfo(index)
```

Blizzard UI call (Forever, `Blizzard_Professions/Camelot/Blizzard_ProfessionsFrame.lua:48`):

```lua
local name, texture, rank, maxRank, numSpells, spellOffset, skillLine, rankModifier, specializationIndex, specializationOffset, skillLineName = GetProfessionInfo(skillIndex);
```

**Arguments**

- **index**: `number` - The skillLineIDs from `GetProfessions`

**Returns**

name, icon, skillLevel, maxSkillLevel, numAbilities, spelloffset, skillLine, skillModifier
- **name**: `string` - The localized skill name
- **icon**: `string` - the location of the icon image
- **skillLevel**: `number` - the current skill level
- **maxSkillLevel**: `number` - the current skill cap (75 for apprentice, 150 for journeyman etc.)
- **numAbilities**: `number` - The number of abilities/icons listed. These are the icons you put on your action bars.
- **spelloffset**: `number` - The offset id of the first Spell of this profession. (you can CastSpell(spelloffset + 1, "Spell") to use the first spell of this profession)
- **skillLine**: `number` - Reference to the profession.
- **skillModifier**: `number` - Additional modifiers to your profession levels. IE: Lures for Fishing.
- **specializationIndex**: `number` - A value indicating which specialization is known (ie. Transmute specialist for Alchemist)
- **specializationOffset**: `number` - Haven't figured this one out yet

**Details**

This also seems to return some kind of data on the talent trees and guild perks.

**Patch changes**

Patch 4.0.1: Added.

## GetProfessions

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the spell tab indices of the character's current professions.

```lua
prof1, prof2, archaeology, fishing, cooking = GetProfessions()
```

Blizzard UI call (Forever, `Blizzard_Professions/Camelot/Blizzard_ProfessionsFrame.lua:4`):

```lua
local prim1, prim2, sec1, sec2, sec3, sec4, sec5 = GetProfessions();
```

**Returns**

- **prof1**: `number` - spell tab index for the first primary profession, or nil if not learned.
- **prof2**: `number` - spell tab index for the second primary profession, or nil if not learned.
- **archaeology**: `number` - spell tab index for Archaeology, or nil if not learned.
- **fishing**: `number` - spell tab index for Fishing, or nil if not learned.
- **cooking**: `number` - spell tab index for Cooking, or nil if not learned.

**Details**

- The returned indices can be passed to `GetProfessionInfo` or `GetSpellTabInfo` functions.
- Indices are not fixed and can change when a character learns or unlearns a profession.
- Classic uses `GetNumPrimaryProfessions()` instead.

**Patch changes**

Patch 8.0.1: Removed `firstAid` return.
Patch 4.0.1: Added

## GetProgressText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns quest progress text at a quest giver.
----
- ***Returns***
- **progress**: `string` : The progress text
----
- ***Example***
- ***Result***
----
- ***Description***
 Quest Progress texts are displayed by NPCs visited and queried about active quests, completed or not. If the quest is completed, the player can hit the Continue button to have the option to complete the quest.

```lua
progress = GetProgressText()
local progress = GetProgressText();
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestFrame.lua:214`):

```lua
QuestProgressText:SetText(GetProgressText());
```

## GetPVPLastWeekStats

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Gets the player's PVP contribution statistics for the previous week.

```lua
hk, dk, contribution, rank = GetPVPLastWeekStats()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/HonorFrame_Shared.lua:50`):

```lua
hk, dk, contribution, rank = GetPVPLastWeekStats();
```

**Returns**

- **hk**: `number` - The number of honorable kills.
- **dk**: `number` - The number of dishonorable kills.
- **contribution**: `number` - The estimated number of honor contribution points.
- **rank**: `number` - The honor rank the player had.

**Patch changes**

Patch 2.0.1: Removed.
Patch 1.4.0: Added.

## GetPVPRankInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns information about a specific PvP rank.

```lua
rankName, rankNumber = GetPVPRankInfo(rankID [, faction])
```

Blizzard UI call (Era, `Blizzard_InspectUI/Vanilla/InspectHonorFrame.lua:48`):

```lua
rankName, rankNumber = GetPVPRankInfo(UnitPVPRank("target"));
```

**Arguments**

- **rankID**: `number` - The PvP rank ID as returned by `UnitPVPRank()`
- **faction**: `number?` - 0 for Horde, 1 for Alliance. Defaults to the player's faction. Previously accepted a UnitId but now takes a faction ID.[https://github.com/Gethe/wow-ui-source/blob/163ac1f68d1026f4faad2eb27a54838f080bc21a/FrameXML/WorldStateFrame.lua#L188]

**Returns**

- **rankName**: `string` - The localized name of the PvP rank.
- **rankNumber**: `number` - The PvP rank number.

**Values**

Dishonorable ranks like "Pariah" exist but were never used in Vanilla.

| Rank ID | Alliance | Horde | Rank Number |
|---|---|---|---|
| 0 |  |  | <center>0</center> |
| 1 | Pariah | Pariah | <center>-4</center> |
| 2 | Outlaw | Outlaw | <center>-3</center> |
| 3 | Exiled | Exiled | <center>-2</center> |
| 4 | Dishonored | Dishonored | <center>-1</center> |
| 5 | Private (Legacy)/Private | Scout (Legacy)/Scout | <center>1</center> |
| 6 | Corporal (Legacy)/Corporal | Grunt (Legacy)/Grunt | <center>2</center> |
| 7 | Sergeant (Alliance Legacy)/Sergeant | Sergeant (Horde Legacy)/Sergeant | <center>3</center> |
| 8 | Master Sergeant (Legacy)/Master Sergeant | Senior Sergeant (Legacy)/Senior Sergeant | <center>4</center> |
| 9 | Sergeant Major (Legacy)/Sergeant Major | First Sergeant (Legacy)/First Sergeant | <center>5</center> |
| 10 | Knight (Legacy)/Knight | Stone Guard (Legacy)/Stone Guard | <center>6</center> |
| 11 | Knight-Lieutenant (Legacy)/Knight-Lieutenant | Blood Guard (Legacy)/Blood Guard | <center>7</center> |
| 12 | Knight-Captain (Legacy)/Knight-Captain | Legionnaire (Legacy)/Legionnaire | <center>8</center> |
| 13 | Knight-Champion (Legacy)/Knight-Champion | Centurion (Legacy)/Centurion | <center>9</center> |
| 14 | Lieutenant Commander (Legacy)/Lieutenant Commander | Champion (Legacy)/Champion | <center>10</center> |
| 15 | Commander (Legacy)/Commander | Lieutenant General (Legacy)/Lieutenant General | <center>11</center> |
| 16 | Marshal (Legacy)/Marshal | General (Legacy)/General | <center>12</center> |
| 17 | Field Marshal (Legacy)/Field Marshal | Warlord (Legacy)/Warlord | <center>13</center> |
| 18 | Grand Marshal (Legacy)/Grand Marshal | High Warlord (Legacy)/High Warlord | <center>14</center> |

**Patch changes**

Patch 5.4.0: Removed.
Patch 1.4.0: Added.

## GetPVPRankProgress

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the player's progress to the next PvP rank.

```lua
progress = GetPVPRankProgress()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/HonorFrame_Shared.lua:92`):

```lua
HonorFrameProgressBar:SetValue(GetPVPRankProgress());
```

**Returns**

- **progress**: `number` - Progress towards the next rank, value normalized between 0 and 1.

**Patch changes**

Patch 5.4.0: Removed.
Patch 1.6.0: Added.

## GetPVPRoles

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns which roles the player is willing to perform in PvP battlegrounds.

```lua
tank, healer, dps = GetPVPRoles()
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Shared/LFGFrame.lua:398`):

```lua
local tank, healer, dps = GetPVPRoles();
```

**Returns**

- **tank**: `boolean` - true if the player is marked as willing to tank, false otherwise.
- **healer**: `boolean` - true if the player is marked as willing to heal, false otherwise.
- **dps**: `boolean` - true if the player is marked as willing to deal damage, false otherwise.

**Patch changes**

Patch 5.3.0: Added.

## GetPvpTalentInfoByID

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-11-16

Returns information about a PvP (honor) talent.

```lua
talentID, name, icon, selected, available, spellID, unlocked, row, column, known, grantedByAura = GetPvpTalentInfoByID(talentID[, specGroupIndex, isInspect, inspectUnit])
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Mainline/TalentFrameBase.lua:270`):

```lua
local _, name, texture = GetPvpTalentInfoByID(selectedTalentID);
```

**Arguments**

- **talentID**: `number` - Talent ID.
- **specGroupIndex**: `number?` - Index of active specialization group (`GetActiveSpecGroup`); if nil, the selected/available return values will always be false.
- **isInspect**: `boolean?` - If non-nil, returns information based on inspectedUnit.
- **inspectedUnit**: `string?` - Inspected unitId.

**Returns**

- **1. talentID**: `number` - Talent ID.
- **2. name**: `string` - Talent name.
- **3. texture**: `number` - FileID
- **4. selected**: `boolean` - true if the talent is chosen, false otherwise.
- **5. available**: `boolean` - true if the talent tier is chosen, or if it is level-appropriate for the player and the player has no talents selected in that tier, false otherwise.
- **6. spellID**: `number` - Spell ID that is added to the spellbook.
- **7. unlocked**: `boolean` - Whether the talent is unlocked.
- **8. row**: `number` - The row the talent is from.
- **9. column**: `number` - The column the talent is from.
- **10. known**: `boolean` - true if the talent is known, false otherwise.
- **11. grantedByAura**: `boolean` - true if the talent is granted by an aura (i.e., an effect on an item), false otherwise. The Conflict and Strife Azerite Essence uses this instead of selected.

**Patch changes**

Patch 8.0.1: PvP talents are no longer organized into a row/column table.

## GetPVPThisWeekStats

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Gets your PVP contribution statistics for the current week.

```lua
hk, contribution = GetPVPThisWeekStats()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/HonorFrame_Shared.lua:45`):

```lua
hk, contribution = GetPVPThisWeekStats();
```

**Returns**

- **hk**: `number` - The number of honorable kills.
- **contribution**: `number` - The estimated honor points made.

**Patch changes**

Patch 2.0.1: Removed.
Patch 1.6.0: Added.

## GetQuestBackgroundMaterial

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the background texture for the displayed quest.

```lua
material = GetQuestBackgroundMaterial()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestFrame.lua:674`):

```lua
local material = GetQuestBackgroundMaterial();
```

**Returns**

- **material**: `string?` - The material string for this quest, or nil if the default, "Parchment", is to be used.

**Details**

This texture is used to paint the background of the Blizzard Quest Frame. It does not appear in the Quest Log, but only when initially reading, accepting or handing in the quest.

## GetQuestCurrencyInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns information about a currency token rewarded from the quest currently being viewed in the quest info frame.

```lua
name, texture, numItems, quality = GetQuestCurrencyInfo(itemType, index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:795`):

```lua
name, texture, numItems, quality = GetQuestCurrencyInfo(questItem.type, i);
```

**Arguments**

- **itemType**: `string` - The category of the currency to query. Currently "reward" is the only category in use for currencies.
- **index**: `number` - The index of the currency to query, in the range [1,GetNumRewardCurrencies()].

**Returns**

- **name**: `string` - The localized name of the currency.
- **texture**: `string` - The path to the icon texture used for the currency.
- **numItems**: `number` - The amount of the currency that will be rewarded.
- **quality**: `number` - Indicates the rarity of the currency.

**Details**

This function does not work for quests being viewed from the player's quest log. Use `GetQuestLogRewardCurrencyInfo` instead. Check *QuestInfoFrame.questLog* to determine whether the quest info frame is currently displaying a quest log quest or not.

## GetQuestFactionGroup

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

```lua
factionGroup = GetQuestFactionGroup(questID)
```

Blizzard UI call (Forever, `Blizzard_FrameXMLUtil/Mainline/QuestUtils.lua:552`):

```lua
local factionGroup = GetQuestFactionGroup(questID);
```

**Arguments**

- **questID**: `number` - Unique QuestID.

**Returns**

- **factionGroup**: `number`

|  |  |  |  |
|---|---|---|---|
| + |  |  |  |
| Key |  |  |  |
| Value |  |  |  |
| Description |  |  |  |
|  | 0 | Neutral |  |
| LE_QUEST_FACTION_ALLIANCE | 1 | Alliance |  |
| LE_QUEST_FACTION_HORDE | 2 | Horde |  |

**Patch changes**

Patch 6.0.2: Added.

## GetQuestGreenRange

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-03

Return for how many levels below you quests and mobs remain "green" (i.e. yield xp)

```lua
range = GetQuestGreenRange()
```

Blizzard UI call (Era, `Blizzard_UIParent/Cata/UIParent.lua:1621`):

```lua
elseif ( -levelDiff <= GetQuestGreenRange() ) then
```

**Returns**

- **range**: `number` - an integer value, currently up to 12 (at level 60)

## GetQuestID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the ID of the displayed quest at a quest giver.

```lua
questID = GetQuestID()
```

Blizzard UI call (Forever, `Blizzard_PTRFeedback/Blizzard_PTRFeedback_Events.lua:96`):

```lua
PTR_IssueReporter.TriggerEvent(PTR_IssueReporter.ReportEventTypes.QuestRewardFrameShown, questID, {ID = GetQuestID()})
```

**Returns**

- **questID**: `number` - quest ID of the offered/discussed quest.

**Details**

- Only returns proper (non-zero) values:
 after `QUEST_DETAIL` for offered quests and `QUEST_PROGRESS` / `QUEST_COMPLETE` for accepted quests.
 before `QUEST_FINISHED`.
- This function is not related to your quest log.

## GetQuestIndexForTimer

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Gets the quest log index of a quest being timed.

```lua
questIndex = GetQuestIndexForTimer(timerId)
```

Blizzard UI call (Forever, `Blizzard_QuestTimer/Classic/Blizzard_QuestTimerOverrides.lua:7`):

```lua
QuestLog_SetSelection(GetQuestIndexForTimer(self:GetID()));
```

**Arguments**

- **timerId**: `number` - The ID of a quest timer.

**Returns**

- **questIndex**: `number` - The quest log's index of the timed quest.

## GetQuestIndexForWatch

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Gets the quest log index of a watched quest.

```lua
questIndex = GetQuestIndexForWatch(watchIndex)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1091`):

```lua
linkButton.index = i; -- We want the Watch index, we'll get the quest index later with GetQuestIndexForWatch(i);
```

**Arguments**

- **watchIndex**: `number` - The index of a quest watch; an integer between `1` and `GetNumQuestWatches()`.

**Returns**

- **questIndex**: `number` - The quest log's index of the watched quest.

## GetQuestItemInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-11

Returns info for a required/reward/choice quest item.

```lua
name, texture, count, quality, isUsable, itemID = GetQuestItemInfo(type, index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestInfo.lua:525`):

```lua
name, texture, numItems, quality, isUsable, itemID, questRewardContextFlags = GetQuestItemInfo(questItem.type, index);
```

**Arguments**

- **type**: `string` - type of the item to query. One of the following values:
* "required": Items the quest requires the player to gather.
* "reward": Unconditional quest rewards.
* "choice": One of the possible quest rewards.
- **index**: `number` - index of the item of the specified type to return information about, ascending from 1.

**Returns**

- **name**: `string` - The item's name.
- **texture**: `number` : FileID - The item's icon texture.
- **count**: `number` - Amount of the item required or awarded by the quest.
- **quality**: `Enum.ItemQuality`
- **isUsable**: `boolean` - True if the quest item is usable by the current player.
- **itemID**: `number` - The item's ID.

**Details**

- This function returns information about the *current quest*: the one for which the `QUEST_*` family of events has fired most recently. Quests in the quest log use `GetQuestLogRewardInfo` and `GetQuestLogChoiceInfo`.

**Patch changes**

Patch 9.0.2: Added `itemID` return.[https://github.com/Gethe/wow-ui-source/commit/fce908e8e7072e64c2c22ac948a5198f415249e2#diff-e6a4dd44b4fb67440f3d93d90433693e22fb4930c6c0a17afdca6857a0b94b1eL446]

## GetQuestItemLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the item link for a required/reward/choice quest item.

```lua
itemLink = GetQuestItemLink(type, index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestInfo.lua:1326`):

```lua
link = GetQuestItemLink(self.type, self:GetID());
```

**Arguments**

(String "type", Integer index)

- **type**: `string` - "required", "reward" or "choice"
- **index**: `number` - Quest reward item index.

**Returns**

- **itemLink**: `string` - The link to the quest item specified.

## GetQuestLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns a QuestLink for a quest.

```lua
questLink = GetQuestLink(questID)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:461`):

```lua
local questLink = GetQuestLink(GetQuestIDFromLogIndex(questIndex));
```

**Arguments**

- **questID**: `number` - Unique identifier for a quest.

**Returns**

- **QuestLink**: `string` - The link to the quest specified
or nil, if the QuestID is invalid.  Nil is also returned if the specified QuestID is not currently in the player's quest log.

## GetQuestLogChoiceInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns a bunch of data about a quest reward choice from the quest log.
----
- ***Arguments***
- **itemNum**: `number` : The item number to get info on
----
- ***Returns***
- **name**: `string` : The name of the quest item
- **texture**: `string` : The texture of the quest item
- **numItems**: `number` : How many of the quest item
- **quality**: `number` : Quality of the quest item
- **isUsable**: `boolean` : If the quest item is usable by the current player
----
- ***Example***
- ***Result***
----
- ***Description***
 Returns a bunch of data about a quest reward choice from the quest log.

```lua
name, texture, numItems, quality, isUsable = GetQuestLogChoiceInfo(itemNum)
local name, texture, numItems, quality, isUsable = GetQuestLogChoiceInfo(requiredItem.type, i);
```

Blizzard UI call (Forever, `Blizzard_FrameXMLUtil/Mainline/QuestUtils.lua:1028`):

```lua
local itemName, itemTexture, quantity, quality, isUsable, itemID = GetQuestLogChoiceInfo(i, questID);
```

## GetQuestLogGroupNum

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-10

Returns the suggested number of players for a quest.

```lua
suggestedGroup = GetQuestLogGroupNum(questID)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/TBC/QuestLogFrame.lua:451`):

```lua
local suggestedGroupString = format(QUEST_SUGGESTED_GROUP_NUM, GetQuestLogGroupNum());
```

**Returns**

- **suggestedGroup**: `number`

## GetQuestLogIndexByID

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns the current quest log index of a quest by its ID.

```lua
questLogIndex = GetQuestLogIndexByID(questID)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:102`):

```lua
local questIndex = GetQuestLogIndexByID(arg1);
```

**Arguments**

- **questID**: `number` - Unique identifier for each quest. Used as each quest's URL on database sites such as Wowhead.

**Returns**

- **questLogIndex**: `number` - The index of the queried quest in the quest log. Returns "0" if a quest with this questID does not exist in the quest log.

## GetQuestLogIsAutoComplete

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-05-09

Returns information about a quest in the player's quest log.

```lua
info = C_QuestLog.GetInfo(questLogIndex)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:182`):

```lua
if (self.isComplete and GetQuestLogIsAutoComplete(questIndex)) then
```

**Arguments**

- **questLogIndex**: `number`

**Returns**

- **info**: `QuestInfo?`

| Field | Type | Description |
|---|---|---|
| title | `string` | The title of the quest |
| questLogIndex | `number` |  |
| questID | `number` |  |
| campaignID | `number?` |  |
| level | `number` | The level of the quest |
| difficultyLevel | `number` |  |
| suggestedGroup | `number` | If designed for more than one player, the number of players suggested to complete the quest. Otherwise, it is 0 |
| frequency | `Enum.QuestFrequency?` |  |
| isHeader | `boolean` | Whether the entry is a header |
| useMinimalHeader | `boolean` | Added in 10.0.2 |
| isCollapsed | `boolean` | Whether the entry is a collapsed header |
| startEvent | `boolean` |  |
| isTask | `boolean` |  |
| isBounty | `boolean` |  |
| isStory | `boolean` |  |
| isScaling | `boolean` |  |
| isOnMap | `boolean` |  |
| hasLocalPOI | `boolean` |  |
| isHidden | `boolean` | Whether the quest is not visible inside the player's quest log |
| isAutoComplete | `boolean` |  |
| overridesSortOrder | `boolean` |  |
| readyForTranslation | `boolean? default=true` |  |
| isLegendarySort | `boolean` | Added in 10.1.0 |

|  |  |  |
|---|---|---|
| + Enum.QuestFrequency |  |  |
| Value | Field | Description |
| 0 | Default |  |
| 1 | Daily |  |
| 2 | Weekly |  |

**Patch changes**

Patch 9.0.1: Moved to `C_QuestLog.GetInfo()`
Patch 1.0.0: Added as `GetQuestLogTitle()`

## GetQuestLogItemLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns item link for selected quest reward/choice/required item from quest log.

```lua
itemLink = GetQuestLogItemLink(type, index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:552`):

```lua
link = GetQuestLogItemLink(self.type, self:GetID());
```

**Arguments**

- **type**: `string` - "required", "reward" or "choice"
- **index**: `table` - Integer - Quest reward item index (starts with 1).

**Returns**

- **itemLink**: `string` - The link to the quest item specified
or nil, if the type and/or index is invalid, there is no active quest at the moment or if the server did not transmit the item information until the timeout (which can happen, if the item is not in the local item cache yet)

**Details**

The active quest is being set when browsing the quest log. The quest log must not be open for this function to work, but a quest must be active.

The different types refer to the different item lists, a quest can contain.
"reward" is the list of items which will be granted upon finishing the quest.
"choice" is the list of items the player can choose from, once the quest is finished.
"required" should be the list of items which have to be handed in for the quest to be finished (this has not been verified)

## GetQuestLogLeaderBoard

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns info for a quest objective in the quest log.

```lua
description, objectiveType, isCompleted = GetQuestLogLeaderBoard(i, [questIndex])
```

Blizzard UI call (Forever, `Blizzard_ObjectiveTracker/Blizzard_QuestObjectiveTracker.lua:216`):

```lua
local text, objectiveType, finished = GetQuestLogLeaderBoard(objectiveIndex, questLogIndex, suppressProgressPercentageInObjectiveText);
```

**Arguments**

- **i**: `number` - Index of the quest objective to query, ascending from 1 to `GetNumQuestLeaderBoards`(questIndex).
- **questIndex**: Optional Number - Index of the quest log entry to query, ascending from 1 to `GetNumQuestLogEntries`. If not provided or invalid, defaults to the currently selected quest (via `SelectQuestLogEntry`)

**Returns**

- **description**: `string` - Text description of the objective, e.g. "0/3 Monsters slain"
- **objectiveType**: `string` - A token describing objective type, one of "item", "object", "monster", "reputation", "log", "event", "player", or "progressbar".
- **isCompleted**: `boolean` - true if sub-objective is completed, false otherwise

**Details**

- The type "player" was added in WotLK, which is used by No Mercy! and probably other quests.
- The type "log" was added sometime around patch 3.3.0, and seems to have replaced many instances of "event".
- Only ever found one quest, The Thandol Span (3) that had an "object" objective.
- The `description` return value can be incomplete under some circumstances, with localized item or NPC names missing from the text.

## GetQuestLogPushable

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-03

Returns true if the currently loaded quest in the quest window is able to be shared with other players.

```lua
isPushable = GetQuestLogPushable()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:104`):

```lua
if ( GetQuestLogPushable(GetQuestIndexForWatch(self.index)) and ( IsInGroup() ) ) then
```

**Returns**

- **isPushable**: `boolean` - 1 if the quest can be shared, nil otherwise.

**Details**

Use SelectQuestLogEntry(questID) to set the currently active quest before calling GetQuestLogPushable(). To initiate pushing (sharing) of a quest, useQuestLogPushQuest().

## GetQuestLogQuestText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-31

Returns the description and objective text in the quest log.

```lua
questDescription, questObjectives = GetQuestLogQuestText([questLogIndex])
```

Blizzard UI call (Forever, `Blizzard_GameTooltip/Mainline/GameTooltip.lua:709`):

```lua
questDescription = select(2, GetQuestLogQuestText(questLogIndex));
```

**Arguments**

- **questLogIndex**: `number?`

**Returns**

- **questDescription**: `string` - The quest description
- **questObjectives**: `string` - The quest objective

## GetQuestLogRequiredMoney

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the amount of money required for quest completion.

```lua
requiredMoney = C_QuestLog.GetRequiredMoney([questID])
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:283`):

```lua
local requiredMoney = GetQuestLogRequiredMoney();
```

**Arguments**

- **questID**: `number?` - Uses the selected quest if no questID is provided.

**Returns**

- **requiredMoney**: `number`

**Patch changes**

Patch 9.0.1: Added.

## GetQuestLogRewardCurrencyInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Provides information about a currency reward for the quest currently being viewed in the quest log, or of the provided questId.

```lua
name, texture, numItems, currencyId, quality = GetQuestLogRewardCurrencyInfo(index [, questId])
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:793`):

```lua
name, texture, numItems, currencyID, quality = GetQuestLogRewardCurrencyInfo(i);
```

**Arguments**

- **index**: `number` - The index of the currency to query, in the range of [1,GetNumRewardCurrencies()]
- **index**: questId - The id of a quest

**Returns**

- **name**: `string` - The localized name of the currency
- **texture**: `string` - The path to the icon texture used for the currency
- **numItems**: `number` - The amount of the currency that will be rewarded
- **currencyId**: `number` - The id of the curreny
- **quality**: `number` - The quality of the curreny

**Details**

When no questId is provided, this function only works for the quest currently viewed in the quest log.
When a questId is provided, the function will provide information only if the quest reward data is loaded (`QUEST_LOG_UPDATE`).
For quests being viewed from NPCs, use `GetQuestCurrencyInfo` instead. Check *QuestInfoFrame.questLog* to determine whether the quest info frame is currently displaying a quest log quest or not.

**Patch changes**

Patch 4.0.1: Added, effectively replacing functions such as `GetQuestLogRewardHonor()` and `GetQuestLogRewardArenaPoints()`.

## GetQuestLogRewardInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns info for an unconditional quest reward item in the quest log.

```lua
itemName, itemTexture, numItems, quality, isUsable, itemID, itemLevel = GetQuestLogRewardInfo(itemIndex[, questID])
```

Blizzard UI call (Forever, `Blizzard_FrameXMLUtil/Mainline/QuestUtils.lua:1019`):

```lua
local itemName, itemTexture, quantity, quality, isUsable, itemID = GetQuestLogRewardInfo(i, questID);
```

**Arguments**

- **itemIndex**: `number` - Index of the item reward to query, up to GetNumQuestLogRewards
- **questID**: `number?` - Unique identifier for a quest.

**Returns**

- **itemName**: `string` - The name of the quest item
- **itemTexture**: `string`  - The texture of the quest item
- **numItems**: `number`  - How many of the quest item
- **quality**: `number` - Quality of the quest item
- **isUsable**: `boolean` - If the quest item is usable by the current player
- **itemID**: `number` - Unique identifier for the item
- **itemLevel**: `number` - Scaled item level of the reward, based on the character's item level

## GetQuestLogRewardMoney

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the amount of money rewarded for a quest.

```lua
money = GetQuestLogRewardMoney([questID])
```

Blizzard UI call (Forever, `Blizzard_AdventureMap/AM_QuestDialog.lua:131`):

```lua
local money = GetQuestLogRewardMoney(self.questID);
```

**Arguments**

- **QuestID**: `number?` - Unique identifier for a quest.

**Returns**

- **rewardMoney**: `number?` - The amount of copper this quest gives as a reward

**Details**

- The questID argument is optional. When called without an questID, returns for the most recently viewed quest in the quest log window.
- Returns 0 if the questID is not currently in the quest log.

## GetQuestLogSelection

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns a number associated with the QuestLogSelection index.
----
- ***Arguments***
*none*
----
- ***Returns***
Number questSelected
- **questSelected**: The number for the currently selected quest.
----
- ***Example***
- ***Result***
----
- ***Description***
 Returns a number associated with the QuestLogSelection index.

```lua
questSelected = GetQuestLogSelection()
local questSelected = GetQuestLogSelection()
print(questSelected)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:198`):

```lua
local questLogSelection = GetQuestLogSelection();
```

## GetQuestLogSpecialItemCooldown

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-09-25

Returns cooldown information about a special quest item based on a given index

```lua
start, duration, enable = GetQuestLogSpecialItemCooldown(questLogIndex)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1275`):

```lua
local start, duration, enable = GetQuestLogSpecialItemCooldown(self:GetID());
```

**Arguments**

- **questLogIndex**: `number` - The index of the quest to query. The number of quests can be retrieved with `GetNumQuestLogEntries()`

**Returns**

- **start**: `number` - The value of GetTime() when the quest items's cooldown began (or `0` if the item is off cooldown).
- **duration**: `number` - The duration of the items's cooldown (is `0` if the item is ready).
- **enable**: `number` - `1` if the item is enabled, otherwise `0` (needs verification)

## GetQuestLogSpecialItemInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-09-25

Returns information about a special quest item based on a given index

```lua
link, item, charges, showItemWhenComplete = GetQuestLogSpecialItemInfo(questLogIndex)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:1304`):

```lua
local link, item, charges, showItemWhenComplete = GetQuestLogSpecialItemInfo(self:GetID());
```

**Arguments**

- **questLogIndex**: `number` - The index of the quest to query. The number of quests can be retrieved with `GetNumQuestLogEntries()`

**Returns**

- **link**: `string?` : ItemLink
- **item**: `number` - The icon ID
- **charges**: `number` - The number of charges, or `0` if unlimited. If the item is consumed on use this seems to be `-1` (e.g., Mana Remnants)
- **showItemWhenComplete**: `boolean` - Whether the item remains visible when complete

## GetQuestLogTimeLeft

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the time left in seconds for the current quest.

```lua
timeLeft = GetQuestLogTimeLeft()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestInfo.lua:328`):

```lua
local timeLeft = GetQuestLogTimeLeft();
```

**Returns**

- **questTimer**: `number` - The seconds remaining to finish the timed quest.

## GetQuestLogTitle

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns information about a quest in your quest log.

```lua
title, level, suggestedGroup, isHeader, isCollapsed, isComplete, frequency, questID, startEvent, displayQuestID, isOnMap, hasLocalPOI, isTask, isBounty, isStory, isHidden, isScaling = GetQuestLogTitle(questLogIndex)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:231`):

```lua
questLogTitleText, level, questTag, isHeader, isCollapsed, isComplete, frequency, questID, startEvent, displayQuestID, isOnMap, hasLocalPOI, isTask, isBounty, isStory, isHidden, isScaling = GetQuestLogTitle(questIndex);
```

**Arguments**

- **questLogIndex**: `number` - The index of the quest you wish to get information about, between 1 and GetNumQuestLogEntries()'s first return value.

**Returns**

- **title**: `string` - The title of the quest, or nil if the index is out of range.
- **level**: `number` - The level of the quest.
- **suggestedGroup**: `number` - If the quest is designed for more than one player, it is the number of players suggested to complete the quest. Otherwise, it is 0.
- **isHeader**: `boolean` - true if the entry is a header, false otherwise.
- **isCollapsed**: `boolean` - true if the entry is a collapsed header, false otherwise.
- **isComplete**: `number` - 1 if the quest is completed, -1 if the quest is failed, nil otherwise.
- **frequency**: `number` - 1 if the quest is a normal quest, `LE_QUEST_FREQUENCY_DAILY` (2) for daily quests, `LE_QUEST_FREQUENCY_WEEKLY` (3) for weekly quests.
- **questID**: `number` - The quest identification number. This is the number found in GetQuestsCompleted() after it has been completed. It is also the number used to identify quests on sites such as Wowhead.com (Example: [Rest and Relaxation](http://www.wowhead.com/?quest=2158))
- **startEvent**: `boolean` - ?
- **displayQuestID**: `boolean` - true if the `questID` is displayed before the title, false otherwise.
- **isOnMap**: `boolean` - ?
- **hasLocalPOI**: `boolean` - ?
- **isTask**: `boolean` - ?
- **isBounty**: `boolean` - ? (true for Legion World Quests; is it true for other WQs?)
- **isStory**: `boolean` - ?
- **isHidden**: `boolean` - true if the quest is not visible inside the player's quest log.
- **isScaling**: `boolean` - ?

**Patch changes**

Patch 7.0.3: Added the 'isBounty' return.
Patch 6.0.2: Removed returns 'questTag' and 'isDaily'. Added returns 'frequency', 'isOnMap', 'hasLocalPOI', 'isTask', and 'isStory'.
Patch 3.3.0: Added the 'questID' return.
Patch 2.1.0: Added the 'isDaily' return.
Patch 2.0.3: Added the 'suggestedGroup' return.

## GetQuestObjectiveInfo

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2023-09-29

Returns information about a quest objective.

```lua
text, objectiveType, finished, fulfilled, required = GetQuestObjectiveInfo(questID, objectiveIndex, displayComplete)
```

Blizzard UI call (Forever, `Blizzard_CovenantCallings/CovenantCallings.lua:100`):

```lua
local objectiveText, objectiveType, finished, numFulfilled, numRequired = GetQuestObjectiveInfo(questID, objectiveIndex, false);
```

**Arguments**

- **questID**: `number` - Unique identifier of the quest.
- **objectiveIndex**: `number` - Index of the quest objective to query, ascending from 1 to `GetNumQuestLeaderBoards`(questIndex) or to numObjectives from `GetTaskInfo`(questID).
- **displayComplete**: `boolean` - Pass 'true' to return as if the objective were complete. You want false generally

**Returns**

- **text**: `string` - Text description of the objective, e.g. "0/3 Monsters slain"
- **objectiveType**: `string` - A token describing objective type, one of "item", "object", "monster", "reputation", "log", "event", "player" or "progressbar".
- **finished**: `boolean` - true if sub-objective is completed, false if incomplete.
- **fulfilled**: `number` - quantity of the objectives completed
- **required**: `number` - quantity of objectives needed to finish the quest.

**Details**

This function's usage is identical to `GetQuestLogLeaderBoard`, except it takes a QuestID instead of QuestLogIndex as an argument and returns amount of fulfilled and required items without need to parse objective text manually. Using the quest ID allows for getting information about a quest's objectives even if it's not currently in the player's log.

**Patch changes**

Patch 6.0.2: Added.

## GetQuestProgressBarPercent

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-07-22

Returns a quest's objective completion percentage.

```lua
percent = GetQuestProgressBarPercent(questID)
```

Blizzard UI call (Forever, `Blizzard_ObjectiveTracker/Blizzard_BonusObjectiveTracker.lua:503`):

```lua
local percent = finished and 100 or GetQuestProgressBarPercent(questID);
```

**Arguments**

- **questID**: `number` - Unique identifier of the quest.

**Returns**

- **percent**: `number` - Percentage of quest progress towards completion, from 0 to 100.

**Details**

Used for tasks (also known as bonus objectives) that can be progressed in a variety of ways.  These quests have a single objective, but killing monsters, interacting with objects, etc. can all advance the quest towards completion.

## GetQuestResetTime

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the number of seconds until daily quests reset.

```lua
nextReset = GetQuestResetTime()
```

**Returns**

- **nextReset**: `number` - Number of seconds until the next daily quest reset.

**Details**

- At the first UI load per login, this function returns the time since the Unix epoch instead. Appears to give the correct value as of the *second* `QUEST_LOG_UPDATE` event to occur after login.
- In 6.x returned incorrect answers for players inside instances hosted on servers that use a different reset time (eg Oceanic and Brazilian players in US continental instance servers). Fixed in 7.x
A simple test case:
 print("init", GetQuestResetTime())
 
 local frame = CreateFrame("Frame")
 frame:RegisterEvent("PLAYER_LOGIN")
 frame:RegisterEvent("QUEST_LOG_UPDATE")
 frame:SetScript("OnEvent", function(self, event)
     print(event, GetQuestResetTime())
 end)

## GetQuestReward

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Completes the quest and chooses a quest reward, if applicable.

```lua
GetQuestReward(itemChoice)
```

Blizzard UI call (Forever, `Blizzard_StaticPopup_Game/GameDialogDefs.lua:527`):

```lua
GetQuestReward(QuestInfoFrame.itemChoice);
```

**Arguments**

- **itemChoice**: `number` - The quest reward chosen

## GetQuestsCompleted

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns a list of quests the character has completed in its lifetime.

```lua
questsCompleted = GetQuestsCompleted([table])
```

**Arguments**

- **table**: `table` - If supplied, fills this table with quests. Any other keys will be unchanged.

**Returns**

- **questsCompleted**: `table` - The list of completed quests, keyed by quest IDs.

**Details**

- A quest appears in the list only after it has been completed and turned in, not while it is in your log.
- Completing certain quests can cause other quests (alternate versions, etc.) to appear completed also.
- Some quests are invisible.  These quests are not offered to players but suddenly become "completed" due to some other in-game occurrence.
- Daily quests appear completed only if they have been completed that day.
- Pet Battle quests are account-wide and will be returned from this API across all characters. They can be discerned with `GetQuestTagInfo()` tagID 102.

**Patch changes**

Patch 9.0.1: Changed to `C_QuestLog.GetAllCompletedQuestIDs()` and returns quest IDs in a sequentially ordered table instead of associative.
Patch 5.0.4: No longer requires `QueryQuestsCompleted()` to be called before.
Patch 3.3.0: Added as `GetQuestsCompleted()`

## GetQuestSortIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-09-25

Returns the index of the collapsible category the queried quest belongs to

```lua
sortIndex = GetQuestSortIndex(questLogIndex)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Wrath/WatchFrame.lua:179`):

```lua
ExpandQuestHeader( GetQuestSortIndex( GetQuestIndexForWatch(self.index) ) );
```

**Arguments**

- **questLogIndex**: `number` - The index of the quest to query. The number of quests can be retrieved with `GetNumQuestLogEntries()`

**Returns**

- **sortIndex**: `number` - The index of the category starting from `1`

**Details**

- Quests are usually split per zone, so if for example there are quests from 5 zones present, **sortIndex** will range between `1-5`
- Querying the category header itself will return the same **sortIndex** as the quests it lists

## GetQuestTagInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Retrieves tag information about the quest.

```lua
tagID, tagName, worldQuestType, rarity, isElite, tradeskillLineIndex, displayTimeLeft = GetQuestTagInfo(questID)
```

Blizzard UI call (Era, `Blizzard_FrameXML/Classic/AlertFrameSystems.lua:954`):

```lua
local tagID, tagName, worldQuestType, rarity, isElite, tradeskillLineIndex, displayTimeLeft = GetQuestTagInfo(questID);
```

**Arguments**

- **questID**: `number` - The ID of the quest to retrieve the tag info for.

**Returns**

- **tagID**: `number` - the tagID, nil if quest is not tagged
- **tagName**: `string` - human readable representation of the tagID, nil if quest is not tagged
- **worldQuestType**: `number` - type of world quest, or nil if not world quest
- **rarity**: `number` - the rarity of the quest (used for world quests)
- **isElite**: `boolean` - is this an elite quest?  (used for world quests)
- **tradeskillLineIndex**: tradeskillID if this is a profession quest  (used to determine which profession icon to display for world quests)
- **displayTimeLeft**: ?

**Details**

| tagID | tagName |
|---|---|
| 1 | Group |
| 41 | PvP |
| 62 | Raid |
| 81 | Dungeon |
| 83 | Legendary |
| 85 | Heroic |
| 98 | Scenario |
| 102 | Account |
| 117 | Leatherworking World Quest |

- **worldQuestTypes**: LE_QUEST_TAG_TYPE_PVP, LE_QUEST_TAG_TYPE_PET_BATTLE, LE_QUEST_TAG_TYPE_PROFESSION, LE_QUEST_TAG_TYPE_DUNGEON
- **rarity**: LE_WORLD_QUEST_QUALITY_COMMON, LE_WORLD_QUEST_QUALITY_RARE, LE_WORLD_QUEST_QUALITY_EPIC
(source: FrameXML/WorldMapFrame.lua)

**Patch changes**

Patch 7.0.3: New returns for handling World Quests
Patch 6.0.2: Added.

## GetQuestTimers

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns all of the quest timers currently in progress.

```lua
questTimers = GetQuestTimers()
```

Blizzard UI call (Era, `Blizzard_QuestTimer/Blizzard_QuestTimer.lua:20`):

```lua
self:UpdateQuestTimers(GetQuestTimers());
```

**Arguments**

*none*

**Returns**

- **questTimers**: Strings : Values in seconds of all quest timers currently in progress

## GetRaidRosterInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for a member of your raid.

```lua
name, rank, subgroup, level, class, fileName, zone, online, isDead, role, isML, combatRole = GetRaidRosterInfo(raidIndex)
```

Blizzard UI call (Forever, `Blizzard_CompactRaidFrames/Classic/Blizzard_CompactRaidFrameManager.lua:630`):

```lua
local name, rank, subgroup, level, class, fileName, zone, online, isDead, role, isML, assignedRole = GetRaidRosterInfo(i);	--Weird that we have 2 role return values, but... oh well
```

**Arguments**

- **raidIndex**: `number` - The index of a raid member between 1 and `MAX_RAID_MEMBERS` (40). It's discouraged to use `GetNumGroupMembers()` since there can be "holes" between raid1 to raid40.

**Returns**

- **name**: `string` - raid member's name. Returns "Name-Server" for cross-realm players.
- **rank**: `number` - Returns 2 if the raid member is the leader of the raid, 1 if the raid member is promoted to assistant, and 0 otherwise.
- **subgroup**: `number` - The raid party this character is currently a member of.  Raid subgroups are numbered as on the standard raid window.
- **level**: `number` - The level of the character.  If this character is offline, the level will show as 0 (not nil).
- **class**: `string` - The character's class (localized), with the first letter capitalized (e.g. "Priest"). This function works as normal for offline characters.
- **fileName**: `string` - The system representation of the character's class; always in english, always fully capitalized.
- **zone**: `string?` - The name of the zone this character is currently in.  This is the value returned by GetRealZoneText.  It is the same value you see if you mouseover their portrait (if in group).  If the character is offline, this value will be the string "Offline".
- **online**: `boolean` - Returns 1 if raid member is online, nil otherwise.
- **isDead**: `boolean` - Returns 1 if raid member is dead (hunters Feigning Death are considered alive), nil otherwise.
- **role**: `string` - The player's role within the raid ("maintank" or "mainassist").
- **isML**: `boolean` - Returns 1 if the raid member is master looter, nil otherwise
- **combatRole**: `string` - Returns the combat role of the player if one is selected, i.e. "DAMAGER", "TANK" or "HEALER". Returns "NONE" otherwise.

**Details**

- Do not make any assumptions about raidid (raid1, raid2, etc) to name mappings remaining the same or not. When the raid changes, people MAY retain it or not, depending on raid size and WoW patch. Yes, this behavior has changed with patches in the past and may do it again.
- *zone* can return nil for oneself (unitId == "player") if one has not changed locations since last reloading the UI.  After changing locations, this returns.  Use `PlayerLocation CreateFromUnit("player")` as a workaround.
- When an out of bounds index is used (more than the players in a raid, or beyond MAX_RAID_MEMBERS), some non-nil return values are possible: 
```lua
[2]=0, [3]=1, [4]=1, [11]=false, [12]="NONE"
```
.

## GetRepairAllCost

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

```lua
repairAllCost, canRepair = GetRepairAllCost()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/MerchantFrame.lua:961`):

```lua
local repairAllCost, canRepair = GetRepairAllCost();
```

**Arguments**

<big>**Arguments**</big>
none

<big>**Returns**</big>
repairAllCost, canRepair 

- **repairAllCost**: `number` - repair cost
- **canRepair**: `boolean` - repairs needed?

**Details**

Used by MerchantFrame when the MerchantRepairAllButton button is clicked
 Does NOT work without the proper type of merchant window open

## GetRewardText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns quest reward text, displayed by the NPC before the player hits "Complete Quest".
----
- ***Returns***
- **reward**: `string` : The progress text
----
- ***Example***
- ***Result***
----
- ***Description***
 Quest Reward texts are displayed by NPCs ready to accept the quest completion. The player can optionally choose a reward and hit the Complete Quest button to complete the quest.

```lua
reward = GetRewardText()
local progress = GetRewardText();
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestInfo.lua:414`):

```lua
QuestInfoRewardText:SetText(GetRewardText());
```

## GetRewardXP

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the experience reward for the quest in the gossip window.

```lua
xp = GetRewardXP()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestInfo.lua:650`):

```lua
xp = GetRewardXP();
```

**Arguments**

None

**Returns**

- **xp**: `number` - Amount of experience points to be received upon completing the quest, including any bonuses to experience gain such as Rest and Enlightenment (spell).

**Details**

- This function is not related to your quest log.
- The return values update when the `QUEST_DETAIL`, `QUEST_COMPLETE` events fire.

## GetRFDungeonInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info about a Raid Finder dungeon by index. Limited by player level and other factors, so only Raid Finder dungeons listed in the LFG tool can be looked up.

```lua
ID, name, typeID, subtypeID, minLevel, maxLevel, recLevel, minRecLevel, maxRecLevel, expansionLevel, groupID, textureFilename, difficulty, maxPlayers, description, isHoliday, bonusRepAmount, minPlayers = GetRFDungeonInfo(index)
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Shared/RaidFinder.lua:54`):

```lua
local id, name, typeID, subtype, minLevel, maxLevel = GetRFDungeonInfo(i);
```

**Arguments**

- **index**: `number` - index of a Raid Finder dungeon, from 1 to `GetNumRFDungeons()`

**Returns**

- **ID**: `number` - Dungeon ID
- **name**: `string` - The name of the dungeon/event
- **typeID**: `number` - 1=TYPEID_DUNGEON or LFR, 2=raid instance, 4=outdoor area, 6=TYPEID_RANDOM_DUNGEON
- **subtypeID**: `number` - 0=Unknown, 1=LFG_SUBTYPEID_DUNGEON, 2=LFG_SUBTYPEID_HEROIC, 3=LFG_SUBTYPEID_RAID, 4=LFG_SUBTYPEID_SCENARIO, 5=LFG_SUBTYPEID_FLEXRAID
- **minLevel**: `number` - Earliest level you can enter this dungeon (using the portal, not LFD)
- **maxLevel**: `number` - Highest level you can enter this dungeon (using the portal, not LFD)
- **recLevel**: `number` - Recommended level to queue up for this dungeon
- **minRecLevel**: `number` - Earliest level you can queue up for the dungeon
- **maxRecLevel**: `number` - Highest level you can queue up for the dungeon
- **expansionLevel**: `number` - Referring to GetAccountExpansionLevel() values
- **groupID**: `number` - Unknown
- **textureFilename**: `string` - For example "Interface\LFDFRAME\LFGIcon-%s.blp" where %s is the textureFilename value
- **difficulty**: `number` - 0 for Normal and 1 for Heroic
- **maxPlayers**: `number` - Maximum players allowed
- **description**: `string` - Usually empty for most dungeons but events contain descriptions of the event, like Love is in the Air daily or Brewfest, e.g. (string)
- **isHoliday**: `boolean` - If true then this is a holiday event
- **bonusRepAmount**: `number` - Unknown
- **minPlayers**: `number` - Minimum number of players (before the group disbands?); usually nil

**Patch changes**

Patch 5.4.0: Now returns subtypeID, bonusRepAmount and minPlayers.
Patch 4.3.0: Added.

## GetRuneType

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-11

Gets the type of rune for a given rune ID.

```lua
runeType = GetRuneType(id)
```

Blizzard UI call (Era, `Blizzard_CombatText/Classic/CombatTextUtilOverrides.lua:25`):

```lua
local runeType = GetRuneType(runeIndex);
```

**Arguments**

<big>**Arguments**</big>

- **id**: The rune's id. A number between 1 and 6 denoting which rune to be queried.

<big>**Returns**</big>

- **runeType - The type of rune that it is.**
*1 : RUNETYPE_BLOOD
*2 : RUNETYPE_CHROMATIC
*3 : RUNETYPE_FROST
*4 : RUNETYPE_DEATH

("CHROMATIC" refers to Unholy runes)

## GetSavedInstanceChatLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Retrieves the SavedInstanceChatLink to a specific instance.

```lua
link = GetSavedInstanceChatLink(index)
```

Blizzard UI call (Forever, `Blizzard_RaidFrame/Mainline/RaidFrame.lua:208`):

```lua
ChatFrameUtil.InsertLink(GetSavedInstanceChatLink(self:GetElementData().index));
```

**Arguments**

- **index**: The index of the instance you want to query.

**Returns**

- **link**: If instance at index is linkable.
- **nil**: If instance is not linkable (none at index).

**Details**

- Added in 4.0.1
- See also GetSpellLink(),  SavedInstanceChatLink

## GetSavedInstanceEncounterInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info about a specific encounter from a saved instance lockout.

```lua
bossName, fileDataID, isKilled, unknown4 = GetSavedInstanceEncounterInfo(instanceIndex, encounterIndex)
```

Blizzard UI call (Era, `Blizzard_RaidFrame/Classic/RaidFrame.lua:119`):

```lua
local bossName, _, isKilled = GetSavedInstanceEncounterInfo(raidIndex, i);
```

**Arguments**

- **instanceIndex**: `number` - Index from 1 to `GetNumSavedInstances()`
- **encounterIndex**: `number` - Index from 1 to the number of encounters in the instance. For multi-part raids, this includes bosses that are not in that raid section, so the first boss in the second wing of a Raid Finder raid could actually have an encounterIndex of '4'.

**Returns**

- **bossName**: `string` - The localized name of the encounter in question
- **fileDataID**: `number` - The `Texture_SetTexture` for a texture associated with the encounter, usually an achievement icon. If Blizzard hasn't designated one for the encounter, expect this return to be nil.
- **isKilled**: `boolean` - True if you have killed/looted the boss since the last reset period
- **unknown4**: `boolean` - Unused by Blizzard, has an unknown purpose, and seems to always be false

**Patch changes**

Patch 4.0.1: Added.

## GetSavedInstanceInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Returns instance lock info.

```lua
name, lockoutId, reset, difficultyId, locked, extended, instanceIDMostSig, isRaid, maxPlayers, difficultyName, numEncounters, encounterProgress, extendDisabled, instanceId = GetSavedInstanceInfo(index)
```

Blizzard UI call (Forever, `Blizzard_GroupFinder_VanillaStyle/Blizzard_LFGVanilla_Listing.lua:219`):

```lua
local instanceName, instanceID, _, difficultyID, _, _, _, _, _, _, encountersTotal, encountersCompleted, _, mapID = GetSavedInstanceInfo(i);
```

**Arguments**

- **index**: `number` - index of the saved instance, from 1 to `GetNumSavedInstances()`

**Returns**

- **1. name**: `string` - the name of the instance
- **2. lockoutId**: `number` - the ID of the instance lockout
- **3. reset**: `number` - the number of seconds remaining until the instance resets
- **4. difficultyId**: `number` : DifficultyID
- **5. locked**: `boolean` - true if the instance is currently locked, false for a historic entry
- **6. extended**: `boolean` - shows true if the ID has been extended
- **7. instanceIDMostSig**: `number` - unknown
- **8. isRaid**: `boolean` - shows true if it is a raid
- **9. maxPlayers**: `number` - shows the max players
- **10. difficultyName**: `string` - shows a localized string i.e. 10 Player (Heroic)
- **11. numEncounters**: `number` - number of boss encounters in this instance
- **12. encounterProgress**: `number` - farthest boss encounter in this instance for player
- **13. extendDisabled**: `boolean` - returns whether this instance cannot be disabled
- **14. instanceId**: `number` : InstanceID

**Patch changes**

Patch 10.0.5: Added `instanceId`
Patch 4.0.1: Added numEncounters and encounterProgress
Patch 3.2.0: Added locked, extended, instanceIDMostSig, isRaid, maxPlayers and difficultyName
Patch 3.0.2: Added instance difficulty.  Difficulty > 1 indicates a heroic raid (25-man version)
Patch 1.11.0: Added.

## GetSavedWorldBossInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns information about the player's world boss loot lockout.

```lua
name, worldBossID, reset = GetSavedWorldBossInfo(index)
```

Blizzard UI call (Forever, `Blizzard_RaidFrame/Mainline/RaidFrame.lua:240`):

```lua
local instanceName, instanceID, instanceReset = GetSavedWorldBossInfo(self:GetElementData().index);
```

**Arguments**

- **index**: `number` - Index of the world boss lockout to query, ascending from 1 to `GetNumSavedWorldBosses()`.

**Returns**

- **name**: `string` - world boss lockout name, e.g. "The Four Celestials"
- **worldBossID**: `number` - unique world boss ID, e.g. 5 for *The Four Celestials*.
- **reset**: `number` - time in seconds until the loot lockout expires.

**Patch changes**

Patch 5.4.0: Added.

## GetScenariosChoiceOrder

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns an ordered list of all available scenario IDs.

```lua
allScenarios = GetScenariosChoiceOrder ( [ allScenarios ] )
```

Blizzard UI call (Forever, `Blizzard_GroupFinder/Mainline/ScenarioFinder.lua:14`):

```lua
ScenariosList = GetScenariosChoiceOrder(ScenariosList);
```

**Arguments**

- **allScenarios**: `table` - If provided, this table will be wiped and populated with return values; otherwise, a new table will be created for the return value.

**Returns**

- **allScenarios**: `table` - an array containing LFG dungeon IDs of specific scenarios. Not all of these may be level-appropriate.

**Patch changes**

Patch 5.0.4: Added.

## GetSchoolString

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the name of the specified damage school mask.

```lua
school = GetSchoolString(schoolMask)
```

**Arguments**

- **schoolMask**: `number` - bitfield mask of damage types.

**Returns**

- **school**: `string` - localized school name (e.g. "Frostfire"), or "Unknown" if the school combination isn't named.

**Patch changes**

Patch 5.2.0: Added; replaces the FrameXML global `SchoolStringTable`[https://github.com/Gethe/wow-ui-source/commit/a45d7cfba2ec69944e9428b77f5d9a1b993ace0c#diff-a14fcf2d9781ea09ae9037e4c19df43f].

## GetSelectedArtifactInfo

**Versions:** Forever, Retail, MoP `[FR--M]` · Wowpedia page edited 2023-01-28

Returns info for the selected race's Archaeology artifact.

```lua
artifactName, artifactDescription, artifactRarity, artifactIcon, hoverDescription, keystoneCount, bgTexture, spellID = GetSelectedArtifactInfo()
```

Blizzard UI call (Forever, `Blizzard_ArchaeologyUI/Blizzard_ArchaeologyUI.lua:323`):

```lua
local name, description, rarity, icon, spellDescription, numSockets, bgTexture, spellID =  GetSelectedArtifactInfo();
```

**Returns**

- **1. artifactName**: `string` - The name of the archaeology artifact being reconstructed.
- **2. artifactDescription**: `string` - The description displayed on the artifact detail page. Only visible after completion for rare artifacts.
- **3. artifactRarity**: `number` - The rarity of the artifact, 0 for Common and 1 for Rare.
- **4. artifactIcon**: `number` (fileID) - The artifact's icon texture.
- **5. hoverDescription**: `string` - The description shown in the tooltip when hovering over the completed artifact. Not visible before the artifact is completed. Not readily available on function call, see SpellMixin:ContinueOnSpellLoad.
- **6. keystoneCount**: `number` - The number of Keystone slots this artifact has.
- **7. bgTexture**: `number` (fileID) - The artifact's background texture.
- **8. spellID**: `number` - The ID of the spell cast when solving the artifact.

**Patch changes**

Patch 8.0.1: Removed `firstCompletionTime, completionCount` return values (still available through `GetArtifactInfoByRace`).
Patch 7.3.0: artifactIcon and bgTexture return values changed from a string texture paths to fileIDs.
Patch 4.0.1: Added.

## GetSelectedSkill

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the currently selected skill line.

```lua
skillIndex = GetSelectedSkill()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/SkillFrame.lua:86`):

```lua
if (skillIndex == GetSelectedSkill()) then
```

**Returns**

- **skillIndex**: `number`

**Patch changes**

Patch 4.0.1: Removed.

## GetSelectedStablePet

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Gets the index of the currently selected pet in the stable.

```lua
selectedPet = GetSelectedStablePet()
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/PetStable.lua:54`):

```lua
local selectedPet = GetSelectedStablePet() - 1;
```

**Returns**

- **selectedPet**: `number` - The index of the currently selected pet slot, 0 being the current pet, 1 and 2 being the left and right slots, and -1 for when no pet is selected.

**Patch changes**

Patch 4.0.1: Removed.

## GetSendMailCOD

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the Cash-On-Delivery cost of the outgoing message.

```lua
amount = GetSendMailCOD()
```

Blizzard UI call (Forever, `Blizzard_MoneyFrame/Shared/MoneyFrame.lua:144`):

```lua
return GetSendMailCOD();
```

**Returns**

- **amount**: `number` - COD cost in copper.

## GetSendMailItem

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns info for an item attached in the outgoing message.

```lua
name, itemID, texture, count, quality = GetSendMailItem(index)
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:1297`):

```lua
local itemName, itemID, itemTexture, stackCount, quality = GetSendMailItem(i);
```

**Arguments**

- **index**: `number` - The index of the attachment to query, in the range of [1,ATTACHMENTS_MAX_SEND]

**Returns**

- **name**: `string` - The localized name of the item
- **itemID**: `number` - Numeric ID of the item.
- **texture**: `string` - The icon texture for the item
- **count**: `number` - The number of items in the stack
- **quality**: `number` - The quality index of the item (0-6)

**Details**

- Requires that the mailbox window is open.
- ATTACHMENTS_MAX_SEND is defined in Constants.lua, and currently (Jan 2014) has a value of 12. Using this variable instead of a hardcoded 12 is recommended in case Blizzard changes the maximum number of items that may be attached to a single message.
- As of 2.3.3 this function is bugged and the quality is always returned as -1. If you need to know the item's quality, get a link for the item using `GetSendMailItemLink`, and pass the link to `GetItemInfo`.

**Patch changes**

Patch 7.0.3: itemID return added between name and texture.

## GetSendMailItemLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns the item link of an item attached in the outgoing message.

```lua
itemLink = GetSendMailItemLink(attachment)
```

**Arguments**

- **attachment**: `number` - The index of the attachment to query, in the range of [1,ATTACHMENTS_MAX_SEND]

**Returns**

- **itemLink**: itemLink - The item link for the specified item

**Details**

- ATTACHMENTS_MAX_SEND is defined in Constants.lua, and currently (Jan 2014) has a value of 12. Using this variable instead of a hardcoded 12 is recommended in case Blizzard changes the maximum number of items that may be attached to a sent message.
- There is no API function to get the total number of items attached to a sent message. If your addon needs to know how many attachment slots are filled, you must loop over all the slots and count them yourself:

 local total = 0
 for i = 1, ATTACHMENTS_MAX_SEND do
    if GetSendMailItemLink(i) then
       total = total + 1
    end
 end
 print("Attachment slots used:", total, "of", ATTACHMENTS_MAX_SEND)

## GetSendMailPrice

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Gets the cost for sending mail.

```lua
sendPrice = GetSendMailPrice()
```

Blizzard UI call (Forever, `Blizzard_MailFrame/MailFrame.lua:1346`):

```lua
MoneyFrame_Update("SendMailCostMoneyFrame", GetSendMailPrice());
```

**Returns**

- **sendPrice**: `number` - The price in copper.

## GetShapeshiftForm

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the zero-based index of current form/stance.

```lua
index = GetShapeshiftForm([flag])
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Camelot/PaperDollFrameStats.lua:683`):

```lua
if GetShapeshiftForm() ~= 0 and select(2, UnitClass("player")) == "DRUID" then
```

**Arguments**

- **flag**: `boolean?` - True if return value is to be compared to a macro's conditional statement. This makes it always return zero for Presences and Auras. False or nil returns an index based on which button to highlight on the shapeshift/stance bar left to right starting at 1.

**Returns**

- **index**: `number` - one of the following:
- **All**: 
 &nbsp; 0. humanoid form

- **:**
# Bear Form
# Cat Form
# Travel Form / Aquatic Form / Flight Form (all 3 location-dependent versions of Travel Form count as Form 3)
# The first known of: Moonkin Form, Treant Form, Stag Form (in order)
# The second known of: Moonkin Form, Treant Form, Stag Form (in order)
# The third known of: Moonkin Form, Treant Form, Stag Form (in order)
Note: The last 3 are ordered.  For example, if you know Stag Form only, it is form 4.  If you know both Treant and Stag, Treant is 4 and Stag is 5.  If you know all 3, Moonkin is 4, Treant 5, and Stag 6.

- **:**
# Shadowform

- **:**
# Stealth
# Vanish / Shadow Dance (for Subtlety rogues, both Vanish and Shadow Dance return as Form 1)

- **:**
# Ghost Wolf

- **{{text|warrior|Warrior }}**: 
# Battle Stance
# Defensive Stance
# Beserker Stance

**Details**

- For some classes the return value is nil during the loading process. You need to wait until UPDATE_SHAPESHIFT_FORMS fires to get correct return values.

## GetShapeshiftFormCooldown

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

__NOTOC__
Returns cooldown information for a specified form.

```lua
startTime, duration, isActive = GetShapeshiftFormCooldown(index)
```

Blizzard UI call (Forever, `Blizzard_ActionBar/Shared/StanceBar.lua:80`):

```lua
start, duration, enable = GetShapeshiftFormCooldown(i);
```

**Arguments**

- **index**: `number` - Index of the desired form

**Returns**

- **startTime**: `number` - Cooldown start time (per `GetTime`) in seconds.
- **duration**: `number` - Cooldown duration in seconds.
- **isActive**: `boolean` - Returns 1 if the cooldown is running, nil if it isn't

## GetShapeshiftFormID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-07-10

Returns the ID of the form or stance the player is currently in.

```lua
index = GetShapeshiftFormID()
```

Blizzard UI call (Forever, `Blizzard_NewPlayerExperience/Blizzard_TutorialLogic.lua:26`):

```lua
local form = GetShapeshiftFormID();
```

**Returns**

- **index**: `number` - one of following:
  - **All**: 
* nil = humanoid form

- **:**
* Aquatic Form - 4
* Bear Form - 5 (BEAR_FORM constant)
* Cat Form - 1 (CAT_FORM constant)
* Flight Form - 29
* Moonkin Form - 31 - 35 (MOONKIN_FORM constant) (different races seem to have different numbers)
* Swift Flight Form - 27
* Travel Form - 3
* Tree of Life - 2
* Treant Form - 36

  - ****: 
* Stance of the Fierce Tiger - 24
* Stance of the Sturdy Ox - 23
* Stance of the Wise Serpent - 20

- **:**
* Stealth - 30

- **:**
* Ghost Wolf - 16

- **:**
* Metamorphosis - 22

- **:**
* Battle Stance - 17
* Berserker Stance - 19
* Defensive Stance - 18

**Details**

Similar to the function GetShapeshiftForm(flag), except the values returned are constant and not dependent on forms available to the unit or current class.

## GetShapeshiftFormInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns info for an available form or stance.

```lua
icon, active, castable, spellID = GetShapeshiftFormInfo(index)
```

Blizzard UI call (Forever, `Blizzard_BoostTutorial/Blizzard_TutorialLogic.lua:157`):

```lua
local icon, isActive, isCastable, sID = GetShapeshiftFormInfo(btn:GetID());
```

**Arguments**

- **index**: `number` - index, ascending from 1 to `GetNumShapeshiftForms()`

**Returns**

- **icon**: `string` - Path to icon texture
- **active**: `boolean` - 1 if this shapeshift is currently active, nil otherwise
- **castable**: `boolean` - 1 if this shapeshift form may be entered, nil otherwise
- **spellID**: `number` - ID of the spell that activates this ability

**Details**

- As well as druid shapeshifting, warrior stances, paladin auras, hunter aspects, death knight presences, and shadowform use this API.

## GetSkillLineInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns information on a skill line/header.

```lua
skillDescription = GetSkillLineInfo(index)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/SkillFrame.lua:183`):

```lua
local skillName, header, isExpanded, skillRank, numTempPoints, skillModifier, skillMaxRank, isAbandonable, stepCost, rankCost, minLevel, skillCostType, skillDescription = GetSkillLineInfo(skillIndex);
```

**Arguments**

- **index**: `number` - The index of a line in the skills window, can be a header or skill line. Indices can change depending on collapsed/expanded headers.

**Returns**

- **1. skillName**: `string` - Name of the skill line.
- **2. header**: `number` - Returns 1 if the line is a header, nil otherwise.
- **3. isExpanded**: `number` - Returns 1 if the line is a header and expanded, nil otherwise.
- **4. skillRank**: `number` - The current rank for the skill, 0 if not applicable.
- **5. numTempPoints**: `number` - Temporary points for the current skill.
- **6. skillModifier**: `number` - Skill modifier value for the current skill.
- **7. skillMaxRank**: `number` - The maximum rank for the current skill. If this is 1 the skill is a proficiency.
- **8. isAbandonable**: `number` - Returns 1 if this skill can be unlearned, nil otherwise.
- **9. stepCost**: `number` - Returns 1 if skill can be learned, nil otherwise.
- **10. rankCost**: `number` - Returns 1 if skill can be trained, nil otherwise.
- **11. minLevel**: `number` - Minimum level required to learn this skill.
- **12. skillCostType**: `number`
- **13. skillDescription**: `string` - Localized skill description text

**Patch changes**

Patch 4.0.1: Removed.

## GetSocketItemBoundTradeable

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Returns true if the item currently being socketed can be traded to other eligible players (BoP boss loot).

```lua
isBoundTradeable = GetSocketItemBoundTradeable()
```

**Returns**

- **isBoundTradeable**: `boolean` - 1 if the item selected for socketing is BoP but can currently be traded to other eligible players, nil otherwise.

**Details**

- Bind-on-pickup items looted in dungeon and raid instances can be traded with other players present during the encounter the items dropped from within a limited timeframe.
- If you socket gems into a BoP item within its tradable period, the item will cease being tradable.

## GetSocketItemInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Returns info for the item currently being socketed.

```lua
itemName, iconPathName, itemQuality = GetSocketItemInfo()
```

**Returns**

- **itemName**: `string` - Localized name of the item currently being socketed, or nil if the socketing UI is not open.
- **iconPathName**: `string` - Virtual path name (i.e. Interface\Icons\inv_belt_52) for the icon displayed in the character window (PaperDollFrame) for this item, or nil if the socketing UI is not open.
- **itemQuality**: `number` - 0) Socketing UI not currently open, 1) Common [white], 2) Uncommon [green], 3) Rare [blue], 4) Epic [purple], etc. (the colors correlate to the color of the font used by the game when it draws the item's name.

## GetSocketItemRefundable

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns whether the item currently being socketed is refundable.

```lua
isRefundable = GetSocketItemRefundable()
```

**Returns**

- **isRefundable**: `boolean` - 1 if the item selected for socketing can be returned to a merchant for a refund.

**Details**

- Items purchased with non-gold currencies can sometimes be sold back to a merchant for a full refund within a limited time frame.
- The item remains refundable if you socket gems into it; however, any socketed gems will not be refunded upon selling the item back to a vendor.

## GetSocketTypes

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-06-09

__NOTOC__
Returns the type (color) of a socket in the item.

**Arguments**

Index
Number - The 1-based index of the socket for which to get information.

**Returns**

SocketType
String - The type of the socket at position Index.  The value could be any of these (apparently unlocalized) strings:
"Red" - Red socket
"Yellow" - Yellow socket
"Blue" - Blue socket
"Meta" - Meta socket
"Socket" - Prismatic socket

**Details**

This function is only useful if the item socketing window is currently visible.

## GetSoundEntryCount

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-02

Returns the number of sound entries a sound kit contains.

```lua
entryCount = GetSoundEntryCount(soundKit)
```

Blizzard UI call (Forever, `Blizzard_CustomizationUI/Blizzard_CustomizationAudioInterface.lua:50`):

```lua
self.remainingCount = GetSoundEntryCount(soundKit);
```

**Arguments**

- **soundKit**: `number` - A sound kit ID.

**Returns**

- **entryCount**: `number?` - The number of sound entries this sound kit contains.

**Details**

- A sound entry typically refers to a distinct sound file that will be sampled when the sound kit is played.

**Patch changes**

- Patch 10.1.0: Added.

## GetSpecialization

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-09-09

Returns the index of the player's current specialization.

```lua
currentSpec = GetSpecialization([isInspect, isPet, specGroup])
```

**Arguments**

- **isInspect**: `boolean?` - if true, return information for the inspected player
- **isPet**: `boolean?` - if true, return information for the player's pet.
- **specGroup**: `number?` - The index of a given specialization/talent/glyph group (1 for primary / 2 for secondary).

**Returns**

- **currentSpec**: `number` - index of the current specialization (ascending from 1), or nil if no specialization is currently learned.

**Details**

- For inspecting another player's spec, see `GetInspectSpecialization()`
- Returns a value of 5 as of 9.0.1 for newly created characters.

**Patch changes**

Patch 5.0.4: Replaced `GetPrimaryTalentTree`.

## GetSpecializationInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-03-10

__NOTOC__
Returns info for a specialization.

```lua
id, name, description, icon, role, primaryStat              = GetSpecializationInfo(specIndex [, isInspect, isPet, inspectTarget, sex])
id, name, description, icon, role, classFile, className     = GetSpecializationInfoByID(specID)
id, name, description, icon, role, isRecommended, isAllowed = GetSpecializationInfoForClassID(classID, specIndex)
id, name, description, icon, role, isRecommended, isAllowed = GetSpecializationInfoForSpecID(specID [, sex])
```

**Returns**

- **id**: `number` : SpecializationID
- **name**: `string` - Specialization name, e.g. "Balance".
- **description**: `string` - Description of the specialization, e.g. "Can take on the form of a powerful Moonkin, balancing the power of Arcane and Nature magic to destroy enemies at a distance."
- **icon**: `number` : FileID
- **role**: `string` - The intended role in a party: `"DAMAGER", "TANK", "HEALER"`

**Values**

*Linked from: SpecializationID*

**Patch changes**

Patch 7.1.5: Removed background[†]**background** <font color="#ecbc2a">string</font> - Background texture name; prepend "Interface\TALENTFRAME\" for a valid path return value.
Patch 6.2.0: Added `GetSpecializationInfoForSpecID()`
Patch 5.0.4: Added `GetSpecializationInfo()`, `GetSpecializationInfoByID()` and `GetSpecializationInfoForClassID()`. Replaces `GetTalentTabInfo()`

## GetSpecializationInfoByID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-03-10

__NOTOC__
Returns info for a specialization.

```lua
id, name, description, icon, role, primaryStat              = GetSpecializationInfo(specIndex [, isInspect, isPet, inspectTarget, sex])
id, name, description, icon, role, classFile, className     = GetSpecializationInfoByID(specID)
id, name, description, icon, role, isRecommended, isAllowed = GetSpecializationInfoForClassID(classID, specIndex)
id, name, description, icon, role, isRecommended, isAllowed = GetSpecializationInfoForSpecID(specID [, sex])
```

Blizzard UI call (Forever, `Blizzard_Communities/ClubFinder.lua:597`):

```lua
local id, name, description, texture, role, class, classDisplayName = GetSpecializationInfoByID(specId);
```

**Returns**

- **id**: `number` : SpecializationID
- **name**: `string` - Specialization name, e.g. "Balance".
- **description**: `string` - Description of the specialization, e.g. "Can take on the form of a powerful Moonkin, balancing the power of Arcane and Nature magic to destroy enemies at a distance."
- **icon**: `number` : FileID
- **role**: `string` - The intended role in a party: `"DAMAGER", "TANK", "HEALER"`

**Values**

*Linked from: SpecializationID*

**Patch changes**

Patch 7.1.5: Removed background[†]**background** <font color="#ecbc2a">string</font> - Background texture name; prepend "Interface\TALENTFRAME\" for a valid path return value.
Patch 6.2.0: Added `GetSpecializationInfoForSpecID()`
Patch 5.0.4: Added `GetSpecializationInfo()`, `GetSpecializationInfoByID()` and `GetSpecializationInfoForClassID()`. Replaces `GetTalentTabInfo()`

## GetSpecializationMasterySpells

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the mastery spell ID of the specified specialization.

```lua
spellID = GetSpecializationMasterySpells(specIndex [, isInspect, isPet])
```

**Arguments**

- **specIndex**: `number` - The index of the specialization to query (1, 2, 3, 4) (Druids have four specializations)
- **isInspect**: `boolean?` - Reserved. Must be nil
- **isPet**: `boolean?` - Reserved. Must be nil

**Returns**

- **masterySpell**: `number` - The Mastery spellID corresponding to one of the current player's specializations
- **masterySpell2**: `number` - The Mastery spellID corresponding to one of the current player's specializations

Example return values for different classes:

| class | specIndex 1 | specIndex 2 | specIndex 3 | specIndex 4 |
|---|---|---|---|---|
| Warrior | 76838 | 76856 | 76857 |  |
| Paladin | 76669 | 76671 | 76672 |  |
| Hunter | 76657 | 76659 | 76658 |  |
| Rogue | 76803 | 76806 | 76808 |  |
| Priest | 77484 | 77485 | 77486 |  |
| Death Knight | 77513 | 77514 | 77515 |  |
| Shaman | 77222 | 77223 | 77226 |  |
| Mage | 76547 | 76595 | 76613 |  |
| Warlock | 77215 | 77219 | 77220 |  |
| Monk | 117906 | 117907 | 115636 |  |
| Druid | 77492 | 77493 | 77494 | 77495 |

**Details**

For any type of data tracking, use the second parameter, since it is guaranteed to stay the same in different-language clients. This is especially important in Europe, where it is not uncommon for people with e.g. german or french client software to play on english servers. You can keep track of mappings for display by remembering the output pairs in a table, e.g.:

 local mySpecializationIndex = GetSpecialization(); --e.g.  1: Brewmaster
 local myMasterySpellID;
 if (mySpecializationIndex) then 
    myMasterySpellID = GetSpecializationMasterySpells(mySpecializationIndex);
 else
    myMasterySpellID = nil;
 end;

or we can store all the current player's mastery spells:

 local playerMasterySpells = {
     GetSpecializationMasterySpells(1), --e.g. Brewmaster
     GetSpecializationMasterySpells(2), --e.g. Mistweaver 
     GetSpecializationMasterySpells(3), --e.g. Windwalker
 )

**Patch changes**

Patch 5.0.4: Added. Replaces GetTalentTreeMasterySpells

## GetSpecializationRole

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns the role a specialization is intended to perform.

```lua
roleToken = GetSpecializationRole(specIndex [, isInspect, isPet])
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/PaperDollFrameStats.lua:65`):

```lua
role = GetSpecializationRole(spec);
```

**Arguments**

- **specIndex**: `number` - Specialization index, ascending from 1.

**Returns**

- **roleToken**: `string` - One of "DAMAGER", "TANK", "HEALER"; 0 if the query is invalid.

**Details**

- While the inspection/pet arguments are suggested by the syntax error message, the function only returns 0 when those arguments are used. FrameXML uses `GetInspectSpecialization`("unit") in conjunction with `GetSpecializationRoleByID`(id) instead.

**Patch changes**

Patch 5.0.4: Added.

## GetSpecializationRoleByID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the role a specialization is intended to perform.

```lua
roleToken = GetSpecializationRoleByID(specID)
```

Blizzard UI call (Era, `Blizzard_InspectUI/Mists/InspectTalentFrame.lua:164`):

```lua
local role1 = GetSpecializationRoleByID(spec);
```

**Arguments**

- **specID**: `number` - Specialization ID, as returned by `GetSpecializationInfo` or `GetInspectSpecialization`.

**Returns**

- **roleToken**: `string` - One of "DAMAGER", "TANK", "HEALER"; nil if specID is invalid.

**Patch changes**

Patch 5.0.4: Added.

## GetSpecializationSpells

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the spells learned as part of the specified specialization.

```lua
spellID1, level1,  spellID2, level2, ... = GetSpecializationSpells(specIndex [, isInspect, isPet])
```

Blizzard UI call (Era, `Blizzard_TalentUI/Mists/Blizzard_TalentUI.lua:1281`):

```lua
bonuses = {GetSpecializationSpells(shownSpec, nil, self.isPet)};
```

**Arguments**

- **specIndex**: `number` - index of the specialization to query, integer ascending from 1.
- **isInspect**: `boolean` - a truthy value to query information about the inspected unit; player information is returned otherwise.
- **isPet**: `boolean` - a truthy value to query information about a pet specialization; player information is returned otherwise.

**Returns**

An unsorted list of (spellID, level) pairs:
- **spellID**: `number` - spell learned as part of the specialization.
- **level**: `number` - level at which the spell is learned by the specialization.

**Patch changes**

Patch 5.0.4: Added.

## GetSpellAutocast

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Returns true if a (pet) spell is autocastable.

```lua
autocastable, autostate = GetSpellAutocast("spellName" or spellId, bookType)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:298`):

```lua
local autoCastAllowed, autoCastEnabled = GetSpellAutocast(slot, SpellBookFrame.bookType);
```

**Arguments**

- **spellName**: `string` - the name of the spell.
- **spellId**: `number` - the offset (position) of spell in spellbook. SpellId can change when you learn new spells.
- **bookType**: `string` - Either BOOKTYPE_SPELL ("spell") or BOOKTYPE_PET ("pet").

**Returns**

- **autocastable**: `number` - whether a spell is autocastable.
Returns 1 if the spell is autocastable, nil otherwise.
- **autostate**: `number` - whether a spell is currently set to autocast.
Returns 1 if the spell is currently set for autocast, nil otherwise.

**Details**

- As of patch 3.0.3, the only auto-castable spells exist in the pet spellbook (BOOKTYPE_PET).
- Both return values will be nil in the following conditions:
  - The spell is not autocastable
  - The spell does not exist (or you don't know it)

## GetSpellBaseCooldown

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Gives the (unmodified) cooldown and global cooldown of an ability in milliseconds.

```lua
cooldownMS, gcdMS = GetSpellBaseCooldown(spellid)
```

**Arguments**

- **spellid**: `number` - The spellid of your ability.

**Returns**

- **cooldownMS**: `number` - Millisecond duration of the spell's cooldown (if any other than the global cooldown)
- **gcdMS**: `number` - Millisecond duration of the spell's global cooldown (if any)

**Details**

Polling the second return value will discover if a particular spell is subject to GCD.

**Patch changes**

Patch 4.3.0: Added.

## GetSpellBookItemInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-21

Returns info for a spellbook item.

```lua
spellType, id = GetSpellBookItemInfo(spellName)
= GetSpellBookItemInfo(index, bookType)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:206`):

```lua
local _, id = GetSpellBookItemInfo(slot, SpellBookFrame.bookType);
```

**Returns**

- **spellType**: `string` - The type of the spell: `["SPELL", "FUTURESPELL", "PETACTION", "FLYOUT"]`
- **id**: `number`
* For SPELL and FUTURESPELL, the SpellID used in `GetSpellInfo()`
* For PETACTION, the ActionID used in `C_ActionBar.HasPetActionButtons()`; furthermore, the *SpellID* can be obtained by applying the bitmask 0xFFFFFF.
* For FLYOUT, the FlyoutID used in `GetFlyoutInfo()`

## GetSpellBookItemName

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Returns the name of a spellbook item.

```lua
spellName, spellSubName, spellID = GetSpellBookItemName(spellName)
= GetSpellBookItemName(index, bookType)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:302`):

```lua
local spellName, _, spellID = GetSpellBookItemName(slot, SpellBookFrame.bookType);
```

**Returns**

- **spellName**: `string` - Name of the spell as it appears in the spell book, e.g. *"Lesser Heal"*
- **spellSubName**: `string` - The spell rank or sub type, e.g. *"Grand Master"*, *"Racial Passive"*. This can be an empty string. **Note:** for the *Enchanting* trade skill at rank *Apprentice*, the returned string contains a trailing space, i.e. *"Apprentice "*. This might be the case for other trade skills and ranks also. Not readily available on function call, see SpellMixin:ContinueOnSpellLoad()
- **spellID**: `number`

**Details**

- This function will return nested flyout spells, but the names returned may not be functional (a hunter will see "Call <petname>" instead of "Call Pet 1" but "/cast Call <petname>" will not function in a macro or from the command line). Use care with the results returned.
- Spell book information is first available after the `SPELLS_CHANGED` event fires.

**Patch changes**

Patch 4.0.1: Added. Replaces `GetSpellName()`

## GetSpellBookItemTexture

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-26

Returns the icon texture of a spellbook item.

```lua
icon = GetSpellBookItemTexture(spell)
= GetSpellBookItemTexture(index, bookType)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:262`):

```lua
texture = GetSpellBookItemTexture(slot, SpellBookFrame.bookType);
```

**Returns**

- **icon**: `number` : FileID - Icon fileId for the queried entry, or nil if the queried item does not exist.

**Patch changes**

Patch 7.0.3: The icon is now returned as a fileID rather than a texture path.
Patch 4.0.1: Added.

## GetSpellCharges

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns information about the charges of a charge-accumulating player ability.

```lua
= GetSpellCharges(spell)
= GetSpellCharges(index, bookType)
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:60`):

```lua
GetSpellCharges(spellID/name) = C_Spell.GetSpellCharges(spellIdentifier)
```

**Returns**

- **currentCharges**: `number` - The number of charges of the ability currently available.
- **maxCharges**: `number` - The maximum number of charges the ability may have available.
- **cooldownStart**: `number` - Time (per `GetTime`) at which the last charge cooldown began, or `2^32 / 1000` - cooldownDuration if the spell is not currently recharging.
- **cooldownDuration**: `number` - Time (in seconds) required to gain a charge.
- **chargeModRate**: `number` - The rate at which the charge cooldown widget's animation should be updated.

**Details**

- Abilities like Roll (monk ability) can be used by the player rapidly, and then slowly accumulate charges over time. The `cooldownStart` and `cooldownDuration` return values indicate the cooldown timer for the acquiring next charge (when `currentCharges` is less than `maxCharges`).
- If the queried spell does not accumulate charges over time (e.g. Arcane Missiles or Jab), this function does not return any values.
- Targeted dispels like Purify or Cleanse Spirit hold one hidden charge which may be queried with GetSpellCharges. The spells will immediately—or after a few in-game ticks—regain their charge if cast on a friendly unit that could not be dispelled. This may cause sporadic behavior when tracking cooldowns, because upon raising SPELL_UPDATE_COOLDOWN, the function API GetSpellCooldown will momentarily return that the spell is on it's full cooldown duration.

**Patch changes**

Patch 7.1.0: The `chargeModRate` return value was added.

## GetSpellCooldown

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-09

Returns the cooldown info of a spell.

```lua
start, duration, enabled, modRate = GetSpellCooldown(spell)
= GetSpellCooldown(index, bookType)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/SpellBookFrame.lua:324`):

```lua
local start, duration, enable, modRate = GetSpellCooldown(slot, SpellBookFrame.bookType);
```

**Returns**

- **startTime**: `number` - The time when the cooldown started (as returned by GetTime()); zero if no cooldown; current time if (enabled == 0).
- **duration**: `number` - Cooldown duration in seconds, 0 if spell is ready to be cast.
- **enabled**: `number` - 0 if the spell is active (Stealth, Shadowmeld, Presence of Mind, etc) and the cooldown will begin as soon as the spell is used/cancelled; 1 otherwise.
- **modRate**: `number` - The rate at which the cooldown widget's animation should be updated.

**Details**

- To check the Global Cooldown, you can use the spell ID `61304`. This is a dummy spell specifically for the GCD.
- The enabled return value allows addons to easily check if the player has used a buff-providing spell (such as Presence of Mind or Nature's Swiftness) without searching through the player's buffs.
- Values returned by this function are not updated immediately when `UNIT_SPELLCAST_SUCCEEDED` event is raised.

**Patch changes**

Patch 7.1.0: The `modRate` return value was added.
Patch 6.2.0: The `charges` and `maxCharges` return values were removed. They were moved to GetSpellCharges.

## GetSpellCount

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-26

Returns the number of times a spell can be cast. Generally used for spells limited by the number of available item reagents.

```lua
numCasts = GetSpellCount(spell)
= GetSpellCount(index, bookType)
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:63`):

```lua
GetSpellCount(spellID/name) = C_Spell.GetSpellCastCount(spellIdentifier)
```

**Returns**

- **numCasts**: `number`

## GetSpellDescription

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-01-28

Returns the spell description.

```lua
desc = GetSpellDescription(spellID)
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:103`):

```lua
GetSpellDescription(spellID) = C_Spell.GetSpellDescription(spellIdentifier);
```

**Arguments**

- **spellID**: `number` - Not readily available on function call, see SpellMixin:ContinueOnSpellLoad.

**Returns**

- **desc**: `string`

**Patch changes**

Patch 4.0.1: Added.

## GetSpellInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-10-03

Returns spell info.

```lua
= GetSpellInfo(spell)
= GetSpellInfo(index, bookType)
```

Blizzard UI call (Forever, `Blizzard_Collections/Classic/Blizzard_MountCollection.lua:624`):

```lua
local spellName, _, spellIcon = GetSpellInfo(self.spellID);
```

**Returns**

- **name**: `string` - The localized name of the spell.
- **rank**: `string` - Always returns `nil`. Refer to `GetSpellSubtext()` for retrieving the rank of spells on Classic.
- **icon**: `number` : FileID - The spell icon texture.
- **castTime**: `number` - Cast time in milliseconds, or 0 for instant spells.
- **minRange**: `number` - Minimum range of the spell, or 0 if not applicable.
- **maxRange**: `number` - Maximum range of the spell, or 0 if not applicable.
- **spellID**: `number` - The ID of the spell.
- **originalIcon**: `number` : FileID - The original icon texture for this spell.

**Details**

- The player's form or stance may affect return values on relevant spells, such as a warlock's Corruption spell transforming to Doom while Metamorphosis is active.
- When dealing with base spells that have been overridden by another spell, the `icon` return will represent the icon of the overriding spell, and `originalIcon` the icon of the base spell.
  - For example, if a Rogue has learned Gloomblade then any queries for Backstab will yield Gloomblades' icon as the `icon` return, and the original icon for Backstab would be exposed through the `originalIcon` return value.

**Patch changes**

Patch 10.0.0: Added `originalIcon` return value.
Patch 8.0.1: The `rank` return value is now always `nil`.
Patch 6.0.2: Removed `cost, isFunnel, powerType` return values.

## GetSpellLevelLearned

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-31

Returns the respective level a spell is learned.

```lua
level = GetSpellLevelLearned(spell)
= GetSpellLevelLearned(index, bookType)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Mists/SpellBookFrame.lua:409`):

```lua
local level = GetSpellLevelLearned(slotID);
```

**Returns**

- **level**: `number` - Returns `0` if there is no level requirement.

## GetSpellLink

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the hyperlink for a spell.

```lua
link, spellId = GetSpellLink(spell
= GetSpellLink(index, bookType)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/QuestLogFrame.lua:554`):

```lua
link = GetSpellLink(self:GetID());
```

**Returns**

- **link**: `string` : spellLink
- **spellID**: `number`

**Patch changes**

Patch 2.4.0: Added.

## GetSpellLossOfControlCooldown

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns information about a loss-of-control cooldown affecting a spell.

```lua
start, duration = GetSpellLossOfControlCooldown(spellSlot[, bookType] or spellName or spellID)
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:56`):

```lua
GetSpellLossOfControlCooldown(spellID/name) = C_Spell.GetSpellLossOfControlCooldown(spellIdentifier)
```

**Arguments**

- **spellSlot**: `number` - spell book slot index, ascending from 1.
- **bookType**: `string` - spell book type token, e.g. "spell" from player's spell book.
or
- **spellName**: `string` - name of a spell in the player's spell book.
or
- **spellID**: `number` - spell ID of a spell accessible to the player.

**Returns**

- **start**: `number` - time at which the loss-of-control cooldown began, per `GetTime`.
- **duration**: `number` - duration of the loss-of-control cooldown in seconds; 0 if the spell is not currently affected by a loss-of-control cooldown.

**Details**

- If the spell is not affected by a loss-of-control cooldown, this function returns `0, 0`

**Patch changes**

Patch 5.2.0: Added.

## GetSpellPowerCost

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-12-10

Returns resource cost info for a spell.

```lua
costs = GetSpellPowerCost(spell)
= GetSpellPowerCost(index, bookType)
```

Blizzard UI call (Forever, `Blizzard_Deprecated/11_0_0_SpellBookAPITransitionGuide.lua:67`):

```lua
GetSpellPowerCost(spellID/name) = C_Spell.GetSpellPowerCost(spellIdentifier)
```

**Returns**

- **costs**: `table[]`

| Field | Type | Description |
|---|---|---|
| minCost | `number` | minimum cost |
| cost | `number` | maximum cost |
| costPercent | `number` | percentual cost |
| costPerSec | `number` | The cost per second for channeled spells. |
| type | `Enum.PowerType` | Enum.PowerType |
| name | `string` | powerToken: "MANA", "RAGE", "FOCUS", "ENERGY", "HAPPINESS", "RUNES", "RUNIC_POWER", "SOUL_SHARDS", "HOLY_POWER", "STAGGER", "CHI", "FURY", "PAIN", "LUNAR_POWER", "INSANITY" |
| hasRequiredAura | `boolean` |  |
| requiredAuraID | `number` |  |

**Details**

- Returns an empty table if the spell has no resource cost.
- Reflects resource discounts provided by auras.
- requiredAuraID has a return value different than zero for 36 spells. Most are spellIDs associated with a hidden healing/damage modifier spec aura, one refers to Bear Form, two seem to be connected to Helya; some are honor talents, and some don't refer to a valid aura spellID. This return value mostly exists for spells that change their cost depending on which spec the player is in.
- Some spells may have costs composed of multiple resource types. In this case, the `costs` array contains multiple tables. For example, ` GetSpellPowerCost("Rip")` returns

 {
   {type=3, name="ENERGY", cost=30, minCost=30, costPercent=0, costPerSec=0, hasRequiredAura=false, requiredAuraID=0},
   {type=4, name="COMBO_POINTS", cost=5, minCost=1, costPercent=0, costPerSec=0, hasRequiredAura=false, requiredAuraID=0}
 }

## GetSpellTabInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-29

Returns info for the specified spellbook tab.

```lua
name, texture, offset, numSlots, isGuild, offspecID = GetSpellTabInfo(tabIndex)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/SpellBookFrame.lua:242`):

```lua
local _, _, offset, numSlots, _, offSpecID, shouldHide, specID = GetSpellTabInfo(SpellBookFrame.selectedSkillLine);
```

**Arguments**

- **tabIndex**: `number` - The index of the tab, ascending from 1.

**Returns**

- **name**: `string` - The name of the spell line (General, Shadow, Fury, etc.)
- **texture**: `string` - The texture path for the spell line's icon
- **offset**: `number` - Number of spell book entries before this tab (one less than index of the first spell book item in this tab)
- **numSlots**: `number` - The number of spell entries in this tab.
- **isGuild**: `boolean` - true for Guild Perks, false otherwise
- **offspecID**: `number` - 0 if the tab contains spells you can cast (general/specialization/trade skill/etc); or specialization ID of the specialization this tab is showing the spells of.

**Details**

- `GetNumSpellTabs` returns the number of class-skill tabs available to your character.
- Due to flyouts, more spellbook item indices may be used by a tab than suggested by the offset/numEntries values.
- Professions are tabs, too: `GetProfessions` returns tab indices that contain profession spells, beyond the range specified by `GetNumSpellTabs`.

**Patch changes**

Patch 5.0.4: Added `offspecID` return value.

## GetSpellTexture

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-26

Returns the icon texture of a spell.

```lua
icon = GetSpellTexture(spell)
= GetSpellTexture(index, bookType)
```

Blizzard UI call (Era, `Blizzard_ArenaUI/Blizzard_ArenaUI.lua:273`):

```lua
local spellTexture, spellTextureNoOverride = GetSpellTexture(spellID);
```

**Returns**

- **icon**: `number` (fileID) - icon texture used by the spell.

## GetStablePetFoodTypes

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Returns the food types the specified stabled pet can eat.

```lua
local PetFoodList = { GetStablePetFoodTypes(index) }
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Cata/PetStable.lua:253`):

```lua
PetStableDiet.tooltip = format(PET_DIET_TEMPLATE, BuildListString(GetStablePetFoodTypes(PetStableFrame.selectedPet)));
```

**Arguments**

- **index**: `number` - The stable slot index of the pet: 0 for the current pet, 1 for the pet in the left slot, and 2 for the pet in the right slot.

**Returns**

A list of the pet food type names, see GetPetFoodTypes().

## GetStablePetInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-08-13

Returns info for a specific stabled pet.

```lua
petIcon, petName, petLevel, petType, petTalents = GetStablePetInfo(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Cata/PetStable.lua:114`):

```lua
local icon, name, level, family, talent = GetStablePetInfo(petSlot);
```

**Arguments**

- **index**: `number` - The index of the pet slot, 1 through 5 are the hunter's active pets, 6 through 25 are the hunter's stabled pets.

**Returns**

- **petIcon**: `string` - The path to texture to use as the icon for the pet, see GetPetIcon().
- **petName**: `string` - The pet name, see UnitName().
- **petLevel**: `number` - The pet level, see UnitLevel().
- **petType**: `string` - The *localized* pet family, see UnitCreatureFamily().
- **petTalents**: `string` - The pet's talent group.

## GetStatistic

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns a character statistic.

```lua
value, skip, id = GetStatistic(category [, index])
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Mainline/Blizzard_AchievementUI.lua:2440`):

```lua
local quantity, skip, id = GetStatistic(category, i);
```

**Arguments**

- **category**: `number` - AchievementID of a statistic or statistic category.
- **index**: `number` - Entry within a statistic category, if applicable.

**Returns**

- **value**: `string` - Value of the statistic as displayed in-game.
- **skip**: `boolean` - Prevents a statistic from being shown in the default UI.
- **id**: `string` - Unknown.

**Details**

- Using the achievementID's of actual Achievements, as opposed to statistics, generates strange results.  More testing is needed.
- Wrapping the returned value with `tonumber()` is necessary to do comparisons using math operators.

**Patch changes**

Patch 5.4.0: Added multiple return values and optional argument.
Patch 3.0.2: Added.

## GetStatisticsCategoryList

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the list of statistic categories.

```lua
categories = GetStatisticsCategoryList()
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Mainline/Blizzard_AchievementUI.lua:156`):

```lua
categories = AchievementFrameCategories_MakeCategoryList(GetStatisticsCategoryList()),
```

**Returns**

- **categories**: `table` - list of all the categories

**Patch changes**

Patch 3.0.2: Added.

## GetSuggestedGroupNum

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the suggested number of players for a quest.

```lua
suggestedGroupSize = C_QuestLog.GetSuggestedGroupSize(questID)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Vanilla/QuestInfo.lua:307`):

```lua
groupNum = GetSuggestedGroupNum();
```

**Arguments**

- **questID**: `number`

**Returns**

- **suggestedGroupSize**: `number`

**Patch changes**

Patch 9.0.1: Added.

## GetSuperTrackedQuestID

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the quest ID currently being tracked, if set. Replaces `GetSuperTrackedQuestID`.

```lua
questID = C_SuperTrack.GetSuperTrackedQuestID()
```

Blizzard UI call (Era, `Blizzard_WorldMap/WM_WorldQuestDataProvider.lua:51`):

```lua
local effectivelyTracked = IsWorldQuestHardWatched(self.questID) or (IsWorldQuestWatched(self.questID) and GetSuperTrackedQuestID() == self.questID);
```

**Returns**

- **questID**: `number?`

**Patch changes**

Patch 9.0.1: Added.

## GetTalentClearInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2021-12-02

Returns information about the current cost of unlearning a talent.

```lua
name, count, icon, spellId, cost = GetTalentClearInfo()
```

Blizzard UI call (Era, `Blizzard_TalentUI/Mists/Blizzard_TalentUI.lua:14`):

```lua
local resourceName, count, _, _, cost = GetTalentClearInfo();
```

**Returns**

- **name**: String - Reagent item name.
- **count**: Number - Amount of the reagent the player currently has available.
- **icon**: String - Reagent texture path.
- **spellId**: Number - Spell ID of the spell removing a talent.
- **cost**: Number - Amount of the reagent required to clear a talent.

**Patch changes**

- Patch 5.0.4: Added.

## GetTalentGroupRole

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-25

Returns the currently select role for a player talent group (primary or secondary).

```lua
role = GetTalentGroupRole(groupIndex)
```

**Arguments**

- **groupIndex**: `number` - Ranging from `1` to `2` (primary/secondary talent group). To get the current one use `GetActiveTalentGroup()`

**Returns**

- **role**: `string` - Can be `DAMAGER`, `TANK`, or `HEALER`

## GetTalentInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-30

{{for|the  Dragonflight version|Dragonflight Talent System}} {{for|the  Wrath version|API GetTalentInfo/Wrath}} {{for|the  WoW Classic version|API GetTalentInfo/Classic}}
Returns info for the specified talent.

```lua
= GetTalentInfo(tier, column, specGroupIndex [, isInspect, inspectUnit])
= GetTalentInfoByID(talentID, specGroupIndex [, isInspect, inspectUnit])
= GetTalentInfoBySpecialization(specIndex, tier, column)
```

**Returns**

- **1. talentID**: `number` - Talent ID.
- **2. name**: `string` - Talent name.
- **3. texture**: `number` : FileID
- **4. selected**: `boolean` - true if the talent is chosen, false otherwise.
- **5. available**: `boolean` - true if the talent tier is chosen, or if it is level-appropriate for the player and the player has no talents selected in that tier, false otherwise.
- **6. spellID**: `number` - Spell ID that is added to the spellbook.
- **7. unknown**: `any`
- **8. row**: `number` - The row the talent is from.  This will be the same as the tier argument given.
- **9. column**: `number` - The column the talent is from.  This will be the same as the column argument given.
- **10. known**: `boolean` - true if the talent is active, false otherwise.
- **11. grantedByAura**: `boolean` - true if the talent is granted by an aura (i.e., an effect on an item), false otherwise. Legion's Class Soul rings used this rather than selected.

**Patch changes**

Patch 6.0.2: Changed params.
Patch 5.0.4: Changed params.

## GetTalentInfoByID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-30

{{for|the  Dragonflight version|Dragonflight Talent System}} {{for|the  Wrath version|API GetTalentInfo/Wrath}} {{for|the  WoW Classic version|API GetTalentInfo/Classic}}
Returns info for the specified talent.

```lua
= GetTalentInfo(tier, column, specGroupIndex [, isInspect, inspectUnit])
= GetTalentInfoByID(talentID, specGroupIndex [, isInspect, inspectUnit])
= GetTalentInfoBySpecialization(specIndex, tier, column)
```

Blizzard UI call (Era, `Blizzard_TalentUI/Mists/Blizzard_TalentUI.lua:687`):

```lua
local id, name, icon, selected, available, spellID, pvpTalentID, tier, column, isKnown, grantedByAura = GetTalentInfoByID(self:GetID(), talentGroup);
```

**Returns**

- **1. talentID**: `number` - Talent ID.
- **2. name**: `string` - Talent name.
- **3. texture**: `number` : FileID
- **4. selected**: `boolean` - true if the talent is chosen, false otherwise.
- **5. available**: `boolean` - true if the talent tier is chosen, or if it is level-appropriate for the player and the player has no talents selected in that tier, false otherwise.
- **6. spellID**: `number` - Spell ID that is added to the spellbook.
- **7. unknown**: `any`
- **8. row**: `number` - The row the talent is from.  This will be the same as the tier argument given.
- **9. column**: `number` - The column the talent is from.  This will be the same as the column argument given.
- **10. known**: `boolean` - true if the talent is active, false otherwise.
- **11. grantedByAura**: `boolean` - true if the talent is granted by an aura (i.e., an effect on an item), false otherwise. Legion's Class Soul rings used this rather than selected.

**Patch changes**

Patch 6.0.2: Changed params.
Patch 5.0.4: Changed params.

## GetTalentInfoBySpecialization

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2023-01-30

{{for|the  Dragonflight version|Dragonflight Talent System}} {{for|the  Wrath version|API GetTalentInfo/Wrath}} {{for|the  WoW Classic version|API GetTalentInfo/Classic}}
Returns info for the specified talent.

```lua
= GetTalentInfo(tier, column, specGroupIndex [, isInspect, inspectUnit])
= GetTalentInfoByID(talentID, specGroupIndex [, isInspect, inspectUnit])
= GetTalentInfoBySpecialization(specIndex, tier, column)
```

**Returns**

- **1. talentID**: `number` - Talent ID.
- **2. name**: `string` - Talent name.
- **3. texture**: `number` : FileID
- **4. selected**: `boolean` - true if the talent is chosen, false otherwise.
- **5. available**: `boolean` - true if the talent tier is chosen, or if it is level-appropriate for the player and the player has no talents selected in that tier, false otherwise.
- **6. spellID**: `number` - Spell ID that is added to the spellbook.
- **7. unknown**: `any`
- **8. row**: `number` - The row the talent is from.  This will be the same as the tier argument given.
- **9. column**: `number` - The column the talent is from.  This will be the same as the column argument given.
- **10. known**: `boolean` - true if the talent is active, false otherwise.
- **11. grantedByAura**: `boolean` - true if the talent is granted by an aura (i.e., an effect on an item), false otherwise. Legion's Class Soul rings used this rather than selected.

**Patch changes**

Patch 6.0.2: Changed params.
Patch 5.0.4: Changed params.

## GetTalentPrereqs

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2023-09-28

Returns the tier and column of a talent's prerequisite, and if the talent is learnable.

```lua
tier, column, isLearnable = GetTalentPrereqs(tabIndex, talentIndex [, isInspect, isPet, talentGroup)
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Cata/TalentFrameBase.lua:144`):

```lua
GetTalentPrereqs(selectedTab, i, TalentFrame.inspect, TalentFrame.pet, TalentFrame.talentGroup));
```

**Arguments**

- **tabIndex**: `number` - Ranging from 1 to `GetNumTalentTabs()`
- **talentIndex**: `number` - Ranging from 1 to `GetNumTalents`(tabIndex)
- **isInspect**: `boolean?` - Whether the talent is for the currently inspected player.
- **isPet**: `boolean?`
- **talentGroup**: `number?` - Probably the dual spec group index.

**Returns**

- **tier**: `number` - The row/tier that the prerequisite talent sits on.
- **column**: `number` - The column that the prerequisite talent sits on.
- **isLearnable**: `number` - Returns 1 if you have learned the prerequisite talents, nil otherwise.

**Details**

- The `talentIndex` is counted as if it where a tree, meaning that the left most talent in the top most row is number 1 followed by the one immediate to the right is number 2, if there are no more talents to the right then it continues from the left most talent on the next row.
- If you check a talent with no prerequisites, the function returns nil.

**Patch changes**

Patch 5.0.4: Removed.

## GetTalentTabInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-09-05

Returns information for a talent tab (tree).

```lua
name, texture, pointsSpent, fileName = GetTalentTabInfo(index[, isInspect, isPet, talentGroup])
```

**Arguments**

- **index**: `number` - Ranging from 1 to `GetNumTalentTabs()`
- **isInspect**: `boolean?` - Optional, will return talent tab info for the current inspect target if true (see `NotifyInspect`).
- **isPet**: `boolean?` - Optional, will return talent tab info for the players' pet if true.
- **talentGroup**: `number?` - Optional talent group to query for Dual Talent Specialization. Defaults to `1` for the primary specialization.

**Returns**

- **name**: `string`
- **texture**: `string` - This is always nil on Classic.
- **pointsSpent**: `number` - Number of points put into the tab.
- **fileName**: `string` - File name of the background image.

**Patch changes**

====<font color="#4ec9b0">Retail</font>====
Patch 5.0.4: Removed.
Patch 3.1.0: Added `talentGroup` parameter.
Patch 3.0.2: Added `isPet` parameter.
Patch 2.3.0: Added `isInspect` parameter.

====<font color="#4ec9b0">Classic</font>====
Patch 3.4.0: Added `isPet` and `talentGroup` parameters.
Patch 2.5.1: Added `isInspect` parameter.
Patch 1.13.2: Added.

## GetTalentTierInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Returns the column of the selected talent for a given tier.

```lua
tierAvailable, selectedTalent, tierUnlockLevel = GetTalentTierInfo(tier, specGroupIndex [, isInspect, inspectedUnit])
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Mainline/TalentFrameBase.lua:52`):

```lua
local tierAvailable, selectedTalent, tierUnlockLevel = GetTalentTierInfo(tier, TalentFrame.talentGroup, TalentFrame.inspect, talentUnit);
```

**Arguments**

- **tier**: `number` - Talent tier from 1 to `MAX_TALENT_TIERS`
- **specGroupIndex**: `number` - Index of active specialization group (`GetActiveSpecGroup`)
- **isInspect**: `boolean?` - If non-nil, returns information based on inspectedUnit.
- **inspectedUnit**: `string?` - Inspected unitId.

**Returns**

- **tierAvailable**: `boolean` - true if the player can select a talent for the tier.
- **selectedTalent**: `number` - The column number of the selected talent. This is always 0 for inspected units.
- **tierUnlockLevel**: `number` - The level the tier becomes available to the player.

**Patch changes**

Patch 9.0.1: Added `tierUnlockLevel` return, which replaced `CLASS_TALENT_LEVELS` usage.

## GetTalentTreeRoles

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2020-01-08

Returns the role(s) which a particular talent tree is designed for.

```lua
tabRole1, tabRole2 = GetTalentTreeRoles(talentTreeId, [isInspect[, isPet]])
```

Blizzard UI call (Era, `Blizzard_TalentUI/Cata/Blizzard_TalentUI.lua:701`):

```lua
local role1, role2 = GetTalentTreeRoles(self.talentTree, self.inspect, self.pet);
```

**Arguments**

- **talentTreeId**: Number - The ID of the talent tree, 1-3 as returned by GetPrimaryTalentTree and similar functions.
- **isInspect**: Boolean (Optional) - If true returns the information for the inspected unit instead of the player.
- **isPet**: Boolean (Optional) - If true returns the information for the inspected pet.

**Returns**

- **tabRole1, tabRole2**: String - Returns the name of the role(s) this tree is designed for, DAMAGER, HEALER, TANK. Will return only one value if the tree only serves one role.

**Patch changes**

- Patch 5.0.4: Removed.

## GetTargetTradeMoney

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the amount of money in the trade window for the other player.
----
- ***Returns***
- **targetTradeMoney**: `string` : A string in the format of ggggsscc where g is gold, s is silver, and c is copper.
----
- ***Example***
- ***Result***
This function will return a string "692214", for 69g 22s 14c.
----
- ***Description***
 Retreives the amount of money the target user is giving to the current user (you) for a trade session.

```lua
targetTradeMoney = GetTargetTradeMoney()
x = GetTargetTradeMoney();
```

Blizzard UI call (Forever, `Blizzard_MoneyFrame/Shared/MoneyFrame.lua:120`):

```lua
return GetTargetTradeMoney();
```

## GetTaskInfo

**Versions:** Forever, Retail `[FR---]` · Wowpedia page edited 2022-07-21

Returns information about a bonus objective.

```lua
isInArea, isOnMap, numObjectives = GetTaskInfo(questID)
```

Blizzard UI call (Forever, `Blizzard_ObjectiveTracker/Blizzard_BonusObjectiveTracker.lua:428`):

```lua
local isInArea, isOnMap, numObjectives, taskName, displayAsObjective = GetTaskInfo(questID);
```

**Arguments**

- **questID**: `number` - Unique identifier for the quest.

**Returns**

- All returns are nil if IsQuestTask() returns false for the quest.*
- **isInArea**: `boolean` - True if player is in the location where the task activates.
- **isOnMap**: `boolean` - True if task is active and visible on the player's map.
- **numObjectives**: `number` - Number of objectives for the task.

**Details**

The bonus objectives system allows players to progress quests that are activated based on location, rather than a quest-giving NPC.  While these player is in the appropriate area and these quests are active, they are invisible entries the quest log. After the player leaves the area, the quest is removed from the quest log and thus has no longer has a usable quest index.  Bonus objectives (known in the API as "tasks") have a quest ID and information about them can be queried by all functions that accept a quest ID.

Until the player enters the task area for the first time per session, all tasks return false with `IsQuestTask()` (and thus return nil values with `GetTaskInfo()`).  Quest IDs for tasks will become unusable again if the player logs out.

**Patch changes**

Patch 6.0.2: Added.

## GetTaxiMapID

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-24

Returns the UIMapID for the current taxi map while the flight path window is open.

```lua
local taxiMapID = GetTaxiMapID()
```

Blizzard UI call (Forever, `Blizzard_FlightMap/Blizzard_FlightMap.lua:87`):

```lua
local mapID = GetTaxiMapID();
```

**Returns**

- **taxiMapID**: `number` - UiMapID for current taxi map.

## GetText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns localized text depending on the specified gender.

```lua
text = GetText(token [, gender, ordinal])
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:1329`):

```lua
local factionStandingtext = GetText("FACTION_STANDING_LABEL"..repLevel, gender);
```

**Arguments**

- **token**: `string` - Reputation index
- **gender**: `number` - Gender ID
- **ordinal**: unknown

**Returns**

- **text**: `string` - The localized text

**Patch changes**

Patch 3.1.0: Added. Replaced the `FrameXML/LocaleProperties.lua` implementation.

## GetTitleText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the name of the quest at the quest giver.

```lua
title = GetTitleText()
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/QuestInfo.lua:143`):

```lua
local title = GetTitleText();
```

**Returns**

- **title**: `string` - name of the offered quest, e.g. "Inside the Frozen Citadel".

**Details**

- Quest title is updated when the `QUEST_DETAIL` event fires.

## GetTotalAchievementPoints

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the total number of achievement points earned.

```lua
points = GetTotalAchievementPoints()
```

Blizzard UI call (Forever, `Blizzard_Communities/GuildRewards.lua:256`):

```lua
local ap = GetTotalAchievementPoints(true);
```

**Returns**

- **points**: `number` - Total points earned

**Patch changes**

Patch 3.0.2: Added.

## GetTrackedAchievements

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the currently tracked achievements.

```lua
id1, id2, ..., idn = GetTrackedAchievements()
```

Blizzard UI call (Forever, `Blizzard_AchievementUI/Cata/Blizzard_AchievementUI.lua:532`):

```lua
AchievementFrame_UpdateTrackedAchievements(GetTrackedAchievements());
```

**Returns**

- **id1, id2, ..., idn**: `number` - achievementId(s) of achievements you are currently tracking.

**Details**

- Returns up to 10 tracked achievements.

**Patch changes**

Patch 3.1.0: Renamed from GetTrackedAchievement to GetTrackedAchievements.
Patch 3.0.2: Added.

## GetTrackingTexture

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Returns the texture of the active tracking buff.

```lua
icon = GetTrackingTexture()
```

Blizzard UI call (Era, `Blizzard_Minimap/Classic/MinimapTracking_Simple.lua:31`):

```lua
local icon = GetTrackingTexture();
```

**Returns**

- **icon**: `number` : FileID - The texture of the active tracking buff, or `nil` if noone.

**Patch changes**

Patch 4.0.1: Removed. `GetTrackingInfo()` can be used to find icons for specific tracking types; multiple tracking types can be enabled at the same time.

## GetTradePlayerItemInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-12-13

Returns information about a trade item.

```lua
name, texture, numItems, quality, enchantment, canLoseTransmog = GetTradePlayerItemInfo(id)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/TradeFrame.lua:102`):

```lua
local name, texture, numItems, quality, enchantment, canLoseTransmog, isBound, itemID = GetTradePlayerItemInfo(id);
```

**Arguments**

- **id**: `number` - The trade slot index to query.

**Returns**

- **name**: `string` - The name of the item.
- **texture**: `number` : FileDataID - The icon associated with the item.
- **numItems**: `number` - For stackable items, the number of items in the stack.
- **quality**: `Enum.ItemQuality` - The quality of the item.
- **enchantment**: `string` - The name of any applied enchantment.
- **canLoseTransmog**: `boolean` - `true` if trading this item will cause the player to lose the ability to transmogrify its appearance.

## GetTradePlayerItemLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the item link for an item in the trade window.
chatItemLink = GetTradePlayerItemLink(ID);

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/TradeFrame.lua:132`):

```lua
SetItemButtonQuality(tradeItemButton, quality, GetTradePlayerItemLink(id), suppressOverlays, isBound, ignoreColorOverrides);
```

**Arguments**

- **ID**: numeric - index value of the "player's" (your character) trade slots (starts at 1 and proceeds to 6.  7 may be used for the will-not-be-traded-slot.)

**Returns**

- **chatItemLink**: `string` - a string that can be used to link items in the chat log

**Details**

Remember, chatItemLink(s) are different than itemLink parameters needed by many APIs.  To properly extract an itemLink from a chatItemLink, here is a neat function:
 -- Function: extractItemLinkFromChatItemLink
      Purpose: gets an item link string from a chat item link string
      Note: don't ask questions, it works
   
 function extractItemLinkFromChatItemLink(message)
   local _, _, _, _itemLink = string.find(message, "(|H(.+)|h)");
   _, _, _itemLink = string.find(_itemLink, "(.-|h)");
   return _itemLink;
 end

 Here is a chatItemLink Example:

 |cffffffff|Hitem:3771:0:0:0|h[Wild Hog Shank]|h|r

 Here is an itemLink Example:

 item:3771:0:0:0

----
__NOTOC__

## GetTradeSkillDescription

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-10

Returns the description for a recipe.

```lua
description = GetTradeSkillDescription(index)
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:562`):

```lua
if ( GetTradeSkillDescription(id) ) then
```

**Arguments**

- **recipeID**: `number`

**Returns**

- **description**: `string`

## GetTradeSkillInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Retrieves information about a specific trade skill.

```lua
skillName, skillType, numAvailable, isExpanded, altVerb, numSkillUps, indentLevel, showProgressBar, currentRank, maxRank, startingRank = GetTradeSkillInfo(skillIndex)
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:253`):

```lua
skillName, skillType, numAvailable, isExpanded, altVerb, numSkillUps, indentLevel, showProgressBar, currentRank, maxRank, startingRank = GetTradeSkillInfo(skillIndex);
```

**Arguments**

(skillIndex)

- **skillIndex**: `number` - The id of the skill you want to query.

**Returns**

skillName, skillType, numAvailable, isExpanded, altVerb, numSkillUps

- **skillName**: `string` - The name of the skill, e.g. "Copper Breastplate" or "Daggers", if the skillIndex references to a heading.
- **skillType**: `string` - "header", if the skillIndex references to a heading; "subheader", if the skillINdex references a subheader for things like the cooking specialties;  or a string indicating the difficulty to craft the item ("trivial", "easy", "medium", "optimal", "difficult").
- **numAvailable**: `number` - The number of items the player can craft with his available trade goods.
- **isExpanded**: `boolean` - Returns if the header of the skillIndex is expanded in the crafting window or not
- **altVerb**: `string` - If not nil, a verb other than "Create" which describes the trade skill action (i.e., for Enchanting, this returns "Enchant"). If nil the expected verb is "Create."
- **numSkillUps**: `number` - The number of skill ups that the player can receive by crafting this item.
- **indentLevel**: `number` - 0 or 1, indicates whether this skill should be indented beneath its header.  Used for specialty subheaders and their recipes.
- **showProgressBar**: `boolean` - indicates if a sub-progressbar must be displayed with the specialty current and max ranks. In the normal UI, those values are only shown when the mouse is over the sub-header.
- **currentRank**: `number` - is a the current rank for the specialty if showProgressBar is true.
- **maxRank**: `number` - is a the maximum rank for the specialty if showProgressBar is true.
- **startingRank**: `number` - is the starting rank where the specialty is available. It is used as the starting value of the progress bar.

**Patch changes**

Patch 5.0.4: Added "subheader" skillType and return values indentLevel, showProgressBar, currentRank, maxRank, and startingRank.

## GetTradeSkillInvSlotFilter

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-05-19

Returnvalues
  - isVisible**

```lua
isVisible GetTradeSkillInvSlotFilter(slotIndex)
Whether the slot for slotIndex is visible (1) or not (nil).
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:106`):

```lua
return GetTradeSkillInvSlotFilter(filterIndex) == 1;
```

## GetTradeSkillInvSlots

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns a list of the available inventory slot types
----
- ***Arguments***
 none
----
- ***Returns***
- **invSlots**: ListString : The available inventory slot types
----
- ***Example***
Prints the available inventory slot types to the chatwindow
----
- ***Example***
Gets available inventory slots as a table of strings

```lua
invSlots = GetTradeSkillInvSlots()
ChatFrame1:AddMessage(GetTradeSkillInvSlots());
local t = {GetTradeSkillInvSlots()};
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:95`):

```lua
for filterIndex, name in ipairs({GetTradeSkillInvSlots()}) do
```

## GetTradeSkillItemLink

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Gets the link string for a trade skill item.

```lua
link = GetTradeSkillItemLink(skillId)
```

**Arguments**

- **skillId**: `number` - The Id specifying which trade skill's link to get.  Trade Skill window must be open for this to work.  Indexes start at 1 which is the general category of the tradeskill, if you have selected a sub-group of trade skills then 1 will be the name of that sub-group.

Example:
Trade Blacksmithing: (window is open, all catagories shown)

|  |  |
|---|---|
| Index | Name |
| 1 | Daggers |
| 2 | Heatseeker |
| 3 | One-handed Swords |
| 4 | Frostguard |

Trade Blacksmithing: (window is open, only trade items are shown)

|  |  |
|---|---|
| Index | Name |
| 1 | Trade Items |
| 2 | Elemental Sharpening Stone |
| 3 | Thorium Shield Spike |

**Returns**

- **link**: `string` - An item link string (color coded with href) which can be included in chat messages to represent the item which the trade skill creates.

## GetTradeSkillItemStats

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Gets the link string for a trade skill item.

```lua
itemStats = GetTradeSkillItemStats(skillId)
```

**Arguments**

(index)

- **index**: `number` - The row of the tradeskill listbox containing the item. The indices include the category headers. The tradeskill window doesn't have to be open, but the tradeskill and indices reflect the last state of the tradeskill window. The indices change if you expand or collapse headings (i.e. they exactly reflect the line number of the item as it is currently displayed in the tradeskill window).

Example:
Trade Blacksmithing: (window is open, all catagories shown)

|  |  |
|---|---|
| Index | Name |
| 1 | - Daggers |
| 2 | Deadly Bronze Poniard |
| 3 | Pearl-handled Dagger |
| 4 | Big Bronze Knife |
| 5 | - One-Handed AxesCategory head |

Trade Blacksmithing: (window is open, only trade items are shown)

|  |  |
|---|---|
| Index | Name |
| 1 | - Trade Items |
| 2 | Elemental Sharpening Stone |
| 3 | Thorium Shield Spike |

**Returns**

itemStats

- **itemStats**: table of string

**Details**

The curly braces around the functions call are critical, if you forget those your result will be:

 itemStats = "Uncommon"

## GetTradeSkillLine

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns information about the current tradeskill.

```lua
tradeskillName, currentLevel, maxLevel, skillLineModifier = GetTradeSkillLine()
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:204`):

```lua
local name, rank, maxRank = GetTradeSkillLine();
```

**Returns**

- **tradeskillName**: `string` - Name of the current tradeskill

- **currentLevel**: `number` - Current skill level in the current tradeskill

- **maxLevel**: `number` - Current maximum skill level for the current tradeskill (based on Journeyman, Expert etc.)

- **skillLineModifier**: `number` - Skill modifier from racial abilities etc.

**Details**

This function returns information about the current tradeskill, which is the one currently visible in the Trade Skill frame. If the Trade Skill frame isn't open then 'UNKNOWN' is returned for 'tradeSkillName' and zero for all other values.

Based on use of the function in Blizzard's code, 'tradeSkillName' appears to be a localized name for the tradeskill.

## GetTradeSkillListLink

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-06

Returns the hyperlink for the currently opened tradeskill.

```lua
link = GetTradeSkillListLink()
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:604`):

```lua
if ( GetTradeSkillListLink() ) then
```

**Returns**

- **link**: `string?` : tradeLink

## GetTradeSkillNumMade

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Get the number of items made in each use of a tradeskill.

```lua
minMade, maxMade = GetTradeSkillNumMade(skillId)
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:486`):

```lua
local minMade,maxMade = GetTradeSkillNumMade(id);
```

**Arguments**

(skillId)

- **skillId**: `number` - Which tradeskill to query.

**Returns**

minMade, maxMade

- **minMade**: `number` - The minimum number of items that will be made.
- **maxMade**: `number` - The maximum number of items that will be made.

## GetTradeSkillNumReagents

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-03

Returns the number of distinct reagents required by the specified recipe.

```lua
numReagents = GetTradeSkillNumReagents(tradeSkillRecipeId)
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:501`):

```lua
local numReagents = GetTradeSkillNumReagents(id);
```

**Arguments**

- **tradeSkillRecipeId**: `number` - The id of the trade skill recipe.

**Returns**

- **reagentCount**: `number` - The number of distinct reagents required to create the item.

**Details**

If a recipe calls for 2 copper tubes, 1 malachite and 2 blasting powders, GetTradeSkillNumReagents would return 3. If it required 5 linen cloths, the result would be 1.

Once you know how many distinct reagents you need, you can use GetTradeSkillReagentInfo to find out how many of each one are required.

## GetTradeSkillReagentInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Returns information on reagents for the specified trade skill.

```lua
reagentName, reagentTexture, reagentCount, playerReagentCount = GetTradeSkillReagentInfo(tradeSkillRecipeId, reagentId)
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:510`):

```lua
local reagentName, reagentTexture, reagentCount, playerReagentCount = GetTradeSkillReagentInfo(id, i);
```

**Arguments**

- **tradeSkillRecipeId**: The Id of the tradeskill recipe
- **reagentId**: The Id of the reagent (from 1 to x, where x is the result of calling GetTradeSkillNumReagents)

**Returns**

- **reagentName**: `string` - The name of the reagent.
- **reagentTexture**: `string` - The texture for the reagent's icon.
- **reagentCount**: `number` - The quantity of this reagent required to make one of these items.
- **playerReagentCount**: `number` - The quantity of this reagent in the player's inventory.

## GetTradeSkillReagentItemLink

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-03

Gets the link string for a trade skill reagent.

```lua
link = GetTradeSkillReagentItemLink(skillId, reagentId)
```

**Arguments**

- **skillId**: `number` - The Id specifying which trade skill's reagent to link.
- **reagentId**: `number` - The Id specifying which of the skill's reagents to link.

**Returns**

- **link**: `string` - An item link string (color coded with href) which can be included in chat messages to represent the reagent required for the trade skill.

**Details**

- This function is broken on 5.2.0 build 16650 and always returns nil.**

## GetTradeSkillRecipeLink

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns the EnchantLink for a trade skill.

```lua
link = GetTradeSkillRecipeLink(index)
```

**Arguments**

- **index**: `number` - The row of the tradeskill listbox containing the item. The indices include the category headers. The tradeskill window doesn't have to be open, but the tradeskill and indices reflect the last state of the tradeskill window. The indices change if you expand or collapse headings (i.e. they exactly reflect the line number of the item as it is currently displayed in the tradeskill window).

**Returns**

- **link**: `string` - An EnchantLink (color coded with href) which can be included in chat messages to show the reagents and the items the trade skill creates.

## GetTradeskillRepeatCount

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Returns the number of times the current item is being crafted.

```lua
local repeatCount = GetTradeskillRepeatCount()
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:197`):

```lua
TradeSkillInputBox:SetNumber(GetTradeskillRepeatCount());
```

**Returns**

- **repeatCount**: `number` - The number of times the current tradeskill item is being crafted.

**Details**

The repeat count is initially set by the optional repeat parameter of DoTradeSkill.

## GetTradeSkillSelectionIndex

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-22

Returns the index of the currently selected trade skill.

```lua
local tradeSkillIndex = GetTradeSkillSelectionIndex()
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:40`):

```lua
if ( GetTradeSkillSelectionIndex() == 0 ) then
```

**Returns**

- **tradeSkillIndex**: `number` -  The index of the currently selected trade skill, or 0 if none selected.

## GetTradeSkillSubClasses

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns a list of the valid subclasses.
----
- ***Arguments***
 none
----
- ***Returns***
- **subClasses**: ListString : The valid subclasses
----
- ***Example***
Prints the valid subclasses to the chatwindow

```lua
subClasses = GetTradeSkillSubClasses()
ChatFrame1:AddMessage(BuildListString(GetTradeSkillSubClasses()));
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:152`):

```lua
for index, name in ipairs({GetTradeSkillSubClasses()}) do
```

## GetTradeSkillSubClassFilter

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

```lua
isVisible = GetTradeSkillSubClassFilter(filterIndex)
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:119`):

```lua
return (GetTradeSkillSubClassFilter(filterIndex) == 1);
```

**Returns**

- **isVisible**: `boolean` - Whether items corresponding to filterIndex are visible (1) or not (nil).

**Patch changes**

Patch 5.0.4: Removed.

## GetTradeSkillTools

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns the required tools for a specific trade skill.
----
- ***Arguments***
 none
----
- ***Returns***
 ListString tools
- **tools**: The tools required for the tradeskill
----
- ***Example***
Prints the tools required for the tradeskill to the chatwindow.

```lua
GetTradeSkillTools(skillIndex)
ChatFrame1:AddMessage(BuildColoredListString(GetTradeSkillTools(skillIndex)));
```

Blizzard UI call (Era, `Blizzard_TradeSkillUI/Mists/Blizzard_TradeSkillUI.lua:545`):

```lua
local spellFocus = BuildColoredListString(GetTradeSkillTools(id));
```

## GetTradeTargetItemInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

Returns item info for the other player in the trade window.

```lua
name, texture, quantity, quality, isUsable, enchant = GetTradeTargetItemInfo(index)
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/TradeFrame.lua:151`):

```lua
local name, texture, numItems, quality, isUsable, enchantment, itemID = GetTradeTargetItemInfo(id);
```

**Arguments**

- **index**: `number` - the slot (1-7) to retrieve info from

**Returns**

- **name**: `string` - Name of the item
- **texture**: `string` - Name of the item's texture
- **quantity**: `number` - Returns how many is in the stack
- **quality**: `number` - The item's quality (0-6)
- **isUsable**: `number` - True if the player can use this item
- **enchant**: `string` - enchant being applied (no trade slot)

## GetTradeTargetItemLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Returns the item link for an item from the other player in the trade window.
API GetTradePlayerItemLink

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/TradeFrame.lua:192`):

```lua
SetItemButtonQuality(tradeItemButton, quality, GetTradeTargetItemLink(id), suppressOverlays, isBound, ignoreColorOverrides);
```

## GetTrainerGreetingText

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the trainer's greeting text.
----
- ***Returns***
- **greetingText**: `string` : The trainers greeting text
----
- ***Example***
Prints the trainers greeting text in the chatwindow

```lua
greetingText = GetTrainerGreetingText()
ChatFrame1:AddMessage(GetTrainerGreetingText());
```

Blizzard UI call (Era, `Blizzard_TrainerUI/Blizzard_TrainerUI.lua:164`):

```lua
ClassTrainerGreetingText:SetText(GetTrainerGreetingText());
```

## GetTrainerSelectionIndex

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the index of the selected trainer service.
----
- ***Returns***
- **selectionIndex**: `number` : The index of the selected trainer service (the index changes when a subclass header is collapsed or expanded. And the subclass headers are included in the index).
----
- ***Example***
Prints the index of the selected trainer service to the chatwindow.

```lua
selectionIndex = GetTrainerSelectionIndex()
ChatFrame1:AddMessage(GetTrainerSelectionIndex());
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Mainline/Blizzard_TrainerUI.lua:35`):

```lua
ClassTrainer_SetSelection(ClassTrainer_GetDisplayIndexForSkillIndex(GetTrainerSelectionIndex()));
```

## GetTrainerServiceAbilityReq

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Returns the name of a requirement for training a skill and if the player meets the requirement.

```lua
ability, hasReq = GetTrainerServiceAbilityReq(trainerIndex, reqIndex)
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Mainline/Blizzard_TrainerUI.lua:653`):

```lua
ability, hasAbilReq = GetTrainerServiceAbilityReq(skillIndex, i);
```

**Arguments**

- **trainerIndex**: `number` - Index of the trainer service to retrieve information about. Note that indices are affected by the trainer filter. (See `GetTrainerServiceTypeFilter` and `SetTrainerServiceTypeFilter`.)
- **reqIndex**: `number` - Index of the requirement to retrieve information about.

**Returns**

- **ability**: `string` - The name of the required ability. Not readily available on function call, see SpellMixin:ContinueOnSpellLoad.
- **hasReq**: `boolean` - Flag for if the player meets the requirement.

## GetTrainerServiceCost

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the cost of the specified trainer service.
----
- ***Arguments***
- **index**: The index number of a specific trainer service.
----
- ***Returns***
- **serviceCost**: The cost of a specific service in copper.
- **talentCost**: The cost of the service in talent points.
- **professionCost**: The cost of the service in available professions.
----
- ***Example***
Prints the cost of the service with index 3, in the chatwindow.

```lua
moneyCost, talentCost, professionCost = GetTrainerServiceCost(index)
ChatFrame1:AddMessage(GetTrainerServiceCost(3));
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Mainline/Blizzard_TrainerUI.lua:692`):

```lua
local moneyCost, isProfession = GetTrainerServiceCost(skillIndex);
```

## GetTrainerServiceDescription

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Returns the description of a specific trainer service.

```lua
serviceDescription = GetTrainerServiceDescription(index)
```

Blizzard UI call (Era, `Blizzard_TrainerUI/Blizzard_TrainerUI.lua:457`):

```lua
ClassTrainerSkillDescription:SetText( GetTrainerServiceDescription(id) );
```

**Arguments**

- **index**: `number` - The index of the specific trainer service.

**Returns**

- **serviceDescription**: `string` - The description of a specific trainer service. Not readily available on function call, see SpellMixin:ContinueOnSpellLoad.

## GetTrainerServiceIcon

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the icon texture for a specific trainer service.
----
- ***Arguments***
- **id**: Index of the trainer service to retrieve information about. Note that indices are affected by the trainer filter. (See GetTrainerServiceTypeFilter and SetTrainerServiceTypeFilter.)
----
- ***Returns***
- **icon**: (String) Name of the icon texture for a particular trainer service. nil if id is a header rather than a spell line.
----
- ***Example***
Prints skill names and icon textures when interacting with a trainer.

```lua
icon = GetTrainerServiceIcon(id)
for i=1,GetNumTrainerServices() do
name, _, category = GetTrainerServiceInfo(i);
if (name == nil) then
break; -- GetNumTrainerServices() does not check if you're talking to a trainer or not.
if (category ~= "header") then
icon = GetTrainerServiceIcon(i);
DEFAULT_CHAT_FRAME:AddMessage(name .. ": " .. icon);
```

Blizzard UI call (Era, `Blizzard_TrainerUI/Blizzard_TrainerUI.lua:374`):

```lua
ClassTrainerSkillIcon:SetNormalTexture(GetTrainerServiceIcon(id));
```

## GetTrainerServiceInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns information about a trainer service.
----
- ***Arguments***
- **id**: Index of the trainer service to retrieve information about. Note that indices are affected by the trainer filter. (See GetTrainerServiceTypeFilter and SetTrainerServiceTypeFilter.)
----
- ***Returns***
- **name**: (String) Name of the spell or the header (i.e. "Arcane Explosion" or "Fire").
- **rank**: (String) Rank of the spell, if applicable. Headers return empty strings.
- **category**: (String) "used" (already have the spell), "unavailable" (can not train this skill), "available" (can train this skill) and "header".
- **expanded**: (Number) nil if this is a collapsed header (category == "header"), 1 otherwise. (See CollapseTrainerSkillLine and ExpandTrainerSkillLine.)
----
- ***Example***
Prints the list of trainable spells when interacting with a trainer.

```lua
name, rank, category, expanded = GetTrainerServiceInfo(id)
for i=1,GetNumTrainerServices() do
name, rank, category = GetTrainerServiceInfo(i);
if (name == nil) then
break; -- GetNumTrainerServices() does not check if you're talking to a trainer or not.
if (category == "available") then
DEFAULT_CHAT_FRAME:AddMessage(name .. " (" .. rank .. ")");
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Mainline/Blizzard_TrainerUI.lua:469`):

```lua
local _serviceName, _serviceType, _texture, _reqLevel, _serviceSubText, category = GetTrainerServiceInfo(index);
```

**Patch changes**

Patch 4.0.1: New return values: name (String), subType (String), category (String), texture (String), requiredLevel (Number), topServiceLine (Number).

## GetTrainerServiceItemLink

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Returns an item link for a trainer service.

```lua
link = GetTrainerServiceItemLink(index)
```

**Arguments**

- **index**: `number` - Index of the trainer service to a link for.

**Returns**

- **link**: `string` : ItemLink - The item link for the given trainer service.

**Details**

- Indices are affected by the trainer filter. (See GetTrainerServiceTypeFilter and SetTrainerServiceTypeFilter.)

## GetTrainerServiceLevelReq

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns the required level to learn a skill from the trainer.

```lua
reqLevel = GetTrainerServiceLevelReq(id)
```

Blizzard UI call (Era, `Blizzard_TrainerUI/Blizzard_TrainerUI.lua:378`):

```lua
local reqLevel = GetTrainerServiceLevelReq(id);
```

**Arguments**

- **id**: `number` - Index of the trainer service to retrieve information about. Note that indices are affected by the trainer filter. (See GetTrainerServiceTypeFilter and SetTrainerServiceTypeFilter.)

**Returns**

- **reqLevel**: `number` - The required level (for pet or player) to learn the skill.

## GetTrainerServiceSkillLine

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Gets the name of the skill at the specified line from the current trainer.

```lua
local skillLine = GetTrainerServiceSkillLine(index)
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Mainline/Blizzard_TrainerUI.lua:43`):

```lua
dialog:SetFormattedText(PROFESSION_CONFIRMATION2, GetTrainerServiceSkillLine(skillIndex));
```

**Arguments**

- **index**: `number` - Index of the trainer service to get the name of. Note that indices are affected by the trainer filter. (See GetTrainerServiceTypeFilter and SetTrainerServiceTypeFilter.)

**Returns**

- **skillLine**: `string` - The name of the skill on the specified line.

## GetTrainerServiceSkillReq

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Returns the name of the required skill and the amount needed in that skill.

```lua
skillName, skillLevel, hasReq = GetTrainerServiceSkillReq(index)
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Mainline/Blizzard_TrainerUI.lua:637`):

```lua
local skill, rank, hasSkillReq = GetTrainerServiceSkillReq(skillIndex);
```

**Arguments**

index
the number of the selection in the trainer window

**Returns**

- **skillName**: The name of the skill.
- **skillLevel**: The required level needed for the skill.
- **hasReq**: 1 or nil.  Seems to be 1 for skills that you cannot learn, nil for skills you have learned already.

## GetTrainerServiceTypeFilter

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

__NOTOC__
Returns the status of a skill filter in the trainer window.

```lua
status = GetTrainerServiceTypeFilter(type)
```

Blizzard UI call (Forever, `Blizzard_TrainerUI/Mainline/Blizzard_TrainerUI.lua:230`):

```lua
return GetTrainerServiceTypeFilter(filter);
```

**Arguments**

- **type**: `string` - Possible values:
*"available"
*"unavailable"
*"used" (already known)

**Returns**

- **status**: `boolean` - true if currently displaying trainer services of the specified type, false otherwise.

**Patch changes**

Patch 6.0.2: Returns a boolean value instead of 0/1.

## GetUnspentTalentPoints

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-09-11

Returns the number of unspent talent points the player, the player's pet or an inspected unit.

```lua
talentPoints = GetUnspentTalentPoints(isInspected, isPet, talentGroup)
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Cata/TalentFrameBase.lua:378`):

```lua
local talentPoints = GetUnspentTalentPoints(TalentFrame.inspect, TalentFrame.pet, TalentFrame.talentGroup);
```

**Arguments**

- **isInspected**: Boolean - If true, returns the information for the inspected unit instead of the player.
- **isPet**: Boolean - If true, returns the information for the pet instead of the player (only valid for hunter with a pet active)
- **talentGroup**: Number - The index of the talent group (1 for primary / 2 for secondary)

**Returns**

- **talentPoints**: Number - number of unspent talent points

**Details**

This function returns 0 if an invalid combination of parameters is used (asking for pet talent for a non-hunter, asking for isInspect when no unit was inspected).

**Patch changes**

- Patch 5.0.4: Replaced by `GetNumUnspentTalents`.

## GetWeaponEnchantInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns info for temporary weapon enchantments (e.g. sharpening stones).

```lua
hasMainHandEnchant, mainHandExpiration, mainHandCharges, mainHandEnchantID, hasOffHandEnchant, offHandExpiration, offHandCharges, offHandEnchantID = GetWeaponEnchantInfo()
```

Blizzard UI call (Era, `Blizzard_RestrictedAddOnEnvironment/SecureGroupHeaders.lua:824`):

```lua
local hasMainHandEnchant, _, _, _, hasOffHandEnchant, _, _, _, hasRangedEnchant = GetWeaponEnchantInfo();
```

**Returns**

- **hasMainHandEnchant**: `boolean` - *true* if the weapon in the main hand slot has a temporary enchant, *false* otherwise
- **mainHandExpiration**: `number` - time remaining for the main hand enchant, as thousandths of seconds
- **mainHandCharges**: `number` - the number of charges remaining on the main hand enchant
- **mainHandEnchantID**: `number` - ID of the main hand enchant (new in 6.0)
- **hasOffHandEnchant**: `boolean` - *true* if the weapon in the secondary (off) hand slot has a temporary enchant, *false* otherwise
- **offHandExpiration**: `number` - time remaining for the off hand enchant, as thousandths of seconds
- **offHandCharges**: `number` - the number of charges remaining on the off hand enchant
- **offHandEnchantID**: `number` - ID of the off hand enchant (new in 6.0)

## GetWebTicket

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

Requests updated GM ticket status information.

```lua
GetWebTicket()
```

Blizzard UI call (Forever, `Blizzard_HelpFrame/HelpFrame.lua:186`):

```lua
GetWebTicket();
```

**Triggers events**

- `UPDATE_WEB_TICKET` if a ticket exists; event arguments supply ticket information.

**Patch changes**

Patch 5.3.0: Added.

## GetWorldElapsedTime

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-01

```lua
unknown, elapsedTime, type = GetWorldElapsedTime(timerID)
```

Blizzard UI call (Forever, `Blizzard_FrameXML/Mists/WorldStateFrame.lua:50`):

```lua
local _, elapsedTime, type = GetWorldElapsedTime(timerID);
```

**Arguments**

- **timerID**: Use by blizzard as self.timerID by WorldStateChallangeModeFrame

**Returns**

unknown, elapsedTime, type
- **unknown**: `number`
- **elapsedTime**: `number`
- **type**: `number`

**Details**

- 'type' returns one of
  - LE_WORLD_ELAPSED_TIMER_TYPE_PROVING_GROUND
  - LE_WORLD_ELAPSED_TIMER_TYPE_CHALLENGE_MODE
  - LE_WORLD_ELAPSED_TIMER_TYPE_NONE

**Patch changes**

Patch 5.4.0: type changed from bolean isChallangeMode to event listed in details

## GetZonePVPInfo

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-07-21

Returns PVP info for the current zone.

```lua
pvpType, isFFA, faction = GetZonePVPInfo()
```

**Returns**

- **pvpType**: `string` - One of the following values:
*"arena" if you are in an arena
*"friendly" if the zone is controlled by the faction the player belongs to.
*"contested" if the zone is contested (PvP server only)
*"hostile" if the zone is controlled by the opposing faction.
*"sanctuary" if the zone is a sanctuary and does not allow pvp combat (2.0.x).
*"combat" if it is a combat zone where players are automatically flagged for PvP combat (3.0.x). Currently applies only to the Wintergrasp zone.
*nil, if the zone is none of the above. Happens inside instances, *including battlegrounds*, and on PvE servers when the zone would otherwise be "contested".
- **isFFA**: `boolean` - true if in a free-for-all arena.
- **faction**: `string` - the name of the faction controlling the zone if pvpType is "friendly" or "hostile".

## GiveMasterLoot

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Assigns an item from the current loot window to a group member, when in Master Looter mode.
GiveMasterLoot(lootIndex, candidateIndex);
----
- ***Arguments***
- **lootIndex**: The index of the item you wish to assign. Should be between 1 and GetNumLootItems()
- **candidateIndex**: The index of the player you wish to receive the item. You can retreive candidate names with GetMasterLootCandidate(index)
----
- ***Returns***
- **nil**
----
- ***Example***
- ***Result***
Gives all the loot to yourself. Naughty.
----
- ***See Also***
* GetNumLootItems()
* GetMasterLootCandidate(index)

```lua
for ci = 1, GetNumRaidMembers() do
if (GetMasterLootCandidate(ci) == UnitName("player")) then
for li = 1, GetNumLootItems() do
GiveMasterLoot(li, ci);
```

Blizzard UI call (Forever, `Blizzard_UIPanels_Game/Mainline/GroupLootFrame.lua:1029`):

```lua
GiveMasterLoot(MasterLooterFrame.slot, MasterLooterFrame.candidateId);
```

## GMRequestPlayerInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-08-03

__NOTOC__

```lua
GMRequestPlayerInfo()
```

**Returns**

Nothing

**Details**

Always yields an 'Access Denied' error.

## GMSubmitBug

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-10-23

Replaces `GMSubmitBug`.

```lua
success = C_UserFeedback.SubmitBug(bugInfo [, suppressNotification])
```

Blizzard UI call (Era, `Blizzard_PTRFeedback/Blizzard_PTRFeedback_Frames.lua:465`):

```lua
GMSubmitBug(surveyString)
```

**Arguments**

- **bugInfo**: `string`
- **suppressNotification**: `boolean? default=false`

**Returns**

- **success**: `boolean`

**Patch changes**

Patch 9.0.1: Added.

## GMSubmitSuggestion

**Versions:** Era, TBC, MoP `[--ETM]` · Wowpedia page edited 2022-08-01

Replaces `GMSubmitSuggestion`.

```lua
success = C_UserFeedback.SubmitSuggestion(suggestion)
```

**Arguments**

- **suggestion**: `string`

**Returns**

- **success**: `boolean`

**Patch changes**

Patch 9.0.1: Added.

## GMSurveyQuestion

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-05-18

Usage: GMSurveyGetQuestion(index)
1) Did the GM provide an appropriate answer or solution to your question/problem?
2) How easy was it to understand and/or follow the information provided?
3) Was the GM knowledgeable, respectful, and empathetic during your interactions?
4) How would you rate the response time to address your petition?
5) How would you rate the overall experience with the GM that assisted you with your petition?

## GuildControlDelRank

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Deletes a guild rank.

```lua
GuildControlDelRank(index)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:2748`):

```lua
GuildControlDelRank(GuildControlGetRank());
```

**Arguments**

- **index**: `number` - must be between 1 and the value returned by GuildControlGetNumRanks().

**Returns**

- **nil**

If the rank cannot be deleted, a message written be sent to the default chat window.

**Details**

The index rank must be unused - no guildmembers may currently have that rank or any lower rank (having a higher index value).

## GuildControlGetRankName

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

Returns a guild rank name by index.

```lua
GuildControlGetRankName(index)
```

Blizzard UI call (Forever, `Blizzard_Calendar/Mainline/Blizzard_Calendar.lua:4146`):

```lua
local text = GuildControlGetRankName(index);
```

**Arguments**

- **index**: `number` - the rank index

**Returns**

- **rankName**: `string` - the name of the rank at index.

**Details**

index must be between 1 and GuildControlGetNumRanks().

## GuildControlSaveRank

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-22

__NOTOC__
Saves the current rank name.

```lua
GuildControlSaveRank(name)
```

Blizzard UI call (Era, `Blizzard_UIPanels_Game/Classic/FriendsFrame.lua:2701`):

```lua
GuildControlSaveRank(GuildControlPopupFrameEditBox:GetText());
```

**Arguments**

- **name**: `string` - the name of this rank

**Details**

- Saves the current flags, set using GuildControlSetRankFlag() to the current rank.
- Entering a name different to that of the rank set with GuildControlSetRank() will change the name of the current rank to the entered name.

## GuildControlSetRank

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Selects a guild rank.

```lua
GuildControlSetRank(rankOrder)
```

Blizzard UI call (Forever, `Blizzard_GuildControlUI/Blizzard_GuildControlUI.lua:109`):

```lua
GuildControlSetRank(2);
```

**Arguments**

- **rankOrder**: `number` - index of the rank to select, between 1 and `GuildControlGetNumRanks()`.

**Details**

- Calling this API sets the rank to return/edit flags for using `GuildControlGetRankFlags()` and `GuildControlSetRankFlag()`.

**Patch changes**

Patch 7.3.0: This function can now only be called from a secure execution path.

## GuildControlSetRankFlag

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Sets guild rank permissions.

```lua
GuildControlSetRankFlag(index, enabled)
```

Blizzard UI call (Forever, `Blizzard_GuildControlUI/Blizzard_GuildControlUI.lua:632`):

```lua
GuildControlSetRankFlag(self:GetID(), self:GetChecked());
```

**Arguments**

- **index**: `number` - the flag index, between 1 and GuildControlGetNumRanks().
- **enabled**: `boolean` - whether the flag is enabled or disabled.

**Details**

- Calling this API changes the value of the current rank flags. This changes are not saved until a call to GuildControlSaveRank() is made.
- Flag indices:

**Patch changes**

Patch 7.3.0: This function can now only be called from a secure execution path.

## GuildDemote

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Demotes the specified player in the guild.

```lua
GuildDemote(playername)
```

**Arguments**

- **playername**: `string` - The name of the player to demote

## GuildDisband

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Disbands the guild; no warning is given.

```lua
GuildDisband()
```

**Details**

- Triggers `PLAYER_GUILD_UPDATE` if successful.
- Only available to the guild leader.

## GuildInfo

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Prints info for the guild the player belongs to.
<nowiki>
Guild: <name>  </nowiki> <nowiki>
Guild created <M-D-YYYY>, <#> players, <#> accounts  </nowiki>

Blizzard UI call (Forever, `Blizzard_ChatFrameBase/Shared/SlashCommands.lua:1099`):

```lua
GuildInfo();
```

## GuildInvite

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Invites a player to the guild.

```lua
GuildInvite(playername)
```

**Arguments**

- **playername**: `string` - The name of the player to invite

## GuildLeave

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-08-13

Removes you from your current guild.

```lua
GuildLeave()
```

## GuildPromote

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Promotes the specified player in the guild.

```lua
GuildPromote(playername)
```

**Arguments**

- **playername**: `string` - The name of the player to promote.

## GuildSetLeader

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-07-21

Transfers guild leadership to another player.

```lua
GuildSetLeader(name)
```

**Arguments**

- **name**: `string` - name of the character you wish to promote to Guild Leader.

**Details**

- Some restrictions apply: you must be the current guild leader, character being promoted must be in your guild, and, possibly, online.

## GuildSetMOTD

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2022-06-09

Sets the guild message of the day.

```lua
GuildSetMOTD(message)
```

**Arguments**

"message" : String - The message to set - the message is limited to 127 characters (English client - I did not test this on other clients).

## GuildUninvite

**Versions:** all flavors `[FRETM]` · Wowpedia page edited 2023-01-28

Removes a player from the guild.

```lua
GuildUninvite(name)
```

**Arguments**

- **name**: `string` - The name of the guild member

