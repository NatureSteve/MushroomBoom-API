# EditModeManagerConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** EditModeManagerConstants
- **Source file(s):** `EditModeManagerConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### ActionBarOrientation

Lua: `Enum.ActionBarOrientation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Horizontal` | 0 |
| `Vertical` | 1 |

### ActionBarVisibleSetting

Lua: `Enum.ActionBarVisibleSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Always` | 0 |
| `InCombat` | 1 |
| `OutOfCombat` | 2 |
| `Hidden` | 3 |

### AuraFrameIconDirection

Lua: `Enum.AuraFrameIconDirection`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Down` | 0 |
| `Up` | 1 |
| `Left` | 0 |
| `Right` | 1 |

### AuraFrameIconWrap

Lua: `Enum.AuraFrameIconWrap`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Down` | 0 |
| `Up` | 1 |
| `Left` | 0 |
| `Right` | 1 |

### AuraFrameOrientation

Lua: `Enum.AuraFrameOrientation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Horizontal` | 0 |
| `Vertical` | 1 |

### AuraFrameVisibleSetting

Lua: `Enum.AuraFrameVisibleSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Always` | 0 |
| `InCombat` | 1 |
| `Hidden` | 2 |

### BagsDirection

Lua: `Enum.BagsDirection`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Left` | 0 |
| `Right` | 1 |
| `Up` | 0 |
| `Down` | 1 |

### BagsOrientation

Lua: `Enum.BagsOrientation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Horizontal` | 0 |
| `Vertical` | 1 |

### BossFrameGrowDirection

Lua: `Enum.BossFrameGrowDirection`

*Enumeration* · **Versions:** Retail `[-R---]`

| Name | Value |
|---|---|
| `Left` | 0 |
| `Center` | 1 |
| `Right` | 2 |

### CooldownViewerBarContent

Lua: `Enum.CooldownViewerBarContent`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `IconAndName` | 0 |
| `IconOnly` | 1 |
| `NameOnly` | 2 |

### CooldownViewerIconDirection

Lua: `Enum.CooldownViewerIconDirection`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Left` | 0 |
| `Right` | 1 |

### CooldownViewerOrientation

Lua: `Enum.CooldownViewerOrientation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Horizontal` | 0 |
| `Vertical` | 1 |

### CooldownViewerVisibleSetting

Lua: `Enum.CooldownViewerVisibleSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Always` | 0 |
| `InCombat` | 1 |
| `Hidden` | 2 |

### DamageMeterNumbers

Lua: `Enum.DamageMeterNumbers`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Minimal` | 0 |
| `Compact` | 1 |
| `Complete` | 2 |

### DamageMeterStyle

Lua: `Enum.DamageMeterStyle`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `Thin` | 1 |
| `Bordered` | 2 |
| `FullBackground` | 3 |

### DamageMeterVisibility

Lua: `Enum.DamageMeterVisibility`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Always` | 0 |
| `InCombat` | 1 |
| `Hidden` | 2 |
| `InGroup` | 3 |

### EditModeAccountSetting

Lua: `Enum.EditModeAccountSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `ShowGrid` | 0 |
| `GridSpacing` | 1 |
| `SettingsExpanded` | 2 |
| `ShowTargetAndFocus` | 3 |
| `ShowStanceBar` | 4 |
| `ShowPetActionBar` | 5 |
| `ShowPossessActionBar` | 6 |
| `ShowCastBar` | 7 |
| `ShowEncounterBar` | 8 |
| `ShowExtraAbilities` | 9 |
| `ShowBuffsAndDebuffs` | 10 |
| `DeprecatedShowDebuffFrame` | 11 |
| `ShowPartyFrames` | 12 |
| `ShowRaidFrames` | 13 |
| `ShowTalkingHeadFrame` | 14 |
| `ShowVehicleLeaveButton` | 15 |
| `ShowBossFrames` | 16 |
| `ShowArenaFrames` | 17 |
| `ShowLootFrame` | 18 |
| `ShowHudTooltip` | 19 |
| `ShowStatusTrackingBar2` | 20 |
| `ShowDurabilityFrame` | 21 |
| `EnableSnap` | 22 |
| `EnableAdvancedOptions` | 23 |
| `ShowPetFrame` | 24 |
| `ShowTimerBars` | 25 |
| `ShowVehicleSeatIndicator` | 26 |
| `ShowArchaeologyBar` | 27 |
| `ShowCooldownViewer` | 28 |
| `ShowPersonalResourceDisplay` | 29 |
| `ShowEncounterEvents` | 30 |
| `ShowDamageMeter` | 31 |
| `ShowExternalDefensives` | 32 |
| `ShowRaidWarning` | 33 |
| `ShowTotemActionBar` | 34 |
| `ShowGroupFinder` | 35 |
| `ShowLossOfControl` | 36 |
| `ShowSwingTimer` | 37 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `ShowGrid` | 0 |
| `GridSpacing` | 1 |
| `SettingsExpanded` | 2 |
| `ShowTargetAndFocus` | 3 |
| `ShowStanceBar` | 4 |
| `ShowPetActionBar` | 5 |
| `ShowPossessActionBar` | 6 |
| `ShowCastBar` | 7 |
| `ShowEncounterBar` | 8 |
| `ShowExtraAbilities` | 9 |
| `ShowBuffsAndDebuffs` | 10 |
| `DeprecatedShowDebuffFrame` | 11 |
| `ShowPartyFrames` | 12 |
| `ShowRaidFrames` | 13 |
| `ShowTalkingHeadFrame` | 14 |
| `ShowVehicleLeaveButton` | 15 |
| `ShowBossFrames` | 16 |
| `ShowArenaFrames` | 17 |
| `ShowLootFrame` | 18 |
| `ShowHudTooltip` | 19 |
| `ShowStatusTrackingBar2` | 20 |
| `ShowDurabilityFrame` | 21 |
| `EnableSnap` | 22 |
| `EnableAdvancedOptions` | 23 |
| `ShowPetFrame` | 24 |
| `ShowTimerBars` | 25 |
| `ShowVehicleSeatIndicator` | 26 |
| `ShowArchaeologyBar` | 27 |
| `ShowCooldownViewer` | 28 |
| `ShowPersonalResourceDisplay` | 29 |
| `ShowEncounterEvents` | 30 |
| `ShowDamageMeter` | 31 |
| `ShowExternalDefensives` | 32 |
| `ShowTotemActionBar` | 33 |

### EditModeActionBarSetting

Lua: `Enum.EditModeActionBarSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Orientation` | 0 |
| `NumRows` | 1 |
| `NumIcons` | 2 |
| `IconSize` | 3 |
| `IconPadding` | 4 |
| `VisibleSetting` | 5 |
| `HideBarArt` | 6 |
| `DeprecatedSnapToSide` | 7 |
| `HideBarScrolling` | 8 |
| `AlwaysShowButtons` | 9 |

### EditModeActionBarSystemIndices

Lua: `Enum.EditModeActionBarSystemIndices`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `MainBar` | 1 |
| `Bar2` | 2 |
| `Bar3` | 3 |
| `RightBar1` | 4 |
| `RightBar2` | 5 |
| `ExtraBar1` | 6 |
| `ExtraBar2` | 7 |
| `ExtraBar3` | 8 |
| `StanceBar` | 11 |
| `PetActionBar` | 12 |
| `PossessActionBar` | 13 |

### EditModeArchaeologyBarSetting

Lua: `Enum.EditModeArchaeologyBarSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Size` | 0 |

### EditModeAuraFrameSetting

Lua: `Enum.EditModeAuraFrameSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Orientation` | 0 |
| `IconWrap` | 1 |
| `IconDirection` | 2 |
| `IconLimitBuffFrame` | 3 |
| `IconLimitDebuffFrame` | 4 |
| `IconSize` | 5 |
| `IconPadding` | 6 |
| `DeprecatedShowFull` | 7 |
| `VisibleSetting` | 8 |
| `Opacity` | 9 |
| `ShowDispelType` | 10 |

### EditModeAuraFrameSystemIndices

Lua: `Enum.EditModeAuraFrameSystemIndices`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `BuffFrame` | 1 |
| `DebuffFrame` | 2 |
| `ExternalDefensivesFrame` | 3 |

### EditModeBagsSetting

Lua: `Enum.EditModeBagsSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Orientation` | 0 |
| `Direction` | 1 |
| `Size` | 2 |
| `BagSlotPadding` | 3 |

### EditModeCastBarSetting

Lua: `Enum.EditModeCastBarSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `BarSize` | 0 |
| `LockToPlayerFrame` | 1 |
| `ShowCastTime` | 2 |

### EditModeChatFrameSetting

Lua: `Enum.EditModeChatFrameSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `WidthHundreds` | 0 |
| `WidthTensAndOnes` | 1 |
| `HeightHundreds` | 2 |
| `HeightTensAndOnes` | 3 |

### EditModeConsts

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `EditModeDefaultGridSpacing` | `number` | `100` |
| `EditModeMinGridSpacing` | `number` | `20` |
| `EditModeMaxGridSpacing` | `number` | `300` |
| `EditModeMaxLayoutsPerType` | `number` | `5` |

### EditModeCooldownViewerSetting

Lua: `Enum.EditModeCooldownViewerSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Orientation` | 0 |
| `IconLimit` | 1 |
| `IconDirection` | 2 |
| `IconSize` | 3 |
| `IconPadding` | 4 |
| `Opacity` | 5 |
| `VisibleSetting` | 6 |
| `BarContent` | 7 |
| `HideWhenInactive` | 8 |
| `ShowTimer` | 9 |
| `ShowTooltips` | 10 |
| `BarWidthScale` | 11 |

### EditModeCooldownViewerSystemIndices

Lua: `Enum.EditModeCooldownViewerSystemIndices`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Essential` | 1 |
| `Utility` | 2 |
| `BuffIcon` | 3 |
| `BuffBar` | 4 |

### EditModeDamageMeterSetting

Lua: `Enum.EditModeDamageMeterSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Visibility` | 0 |
| `Style` | 1 |
| `Numbers` | 2 |
| `FrameWidth` | 3 |
| `FrameHeight` | 4 |
| `Padding` | 5 |
| `Transparency` | 6 |
| `ObsoleteReuse1` | 7 |
| `ShowSpecIcon` | 8 |
| `ShowClassColor` | 9 |
| `BarHeight` | 10 |
| `TextSize` | 11 |
| `BackgroundTransparency` | 12 |

### EditModeDurabilityFrameSetting

Lua: `Enum.EditModeDurabilityFrameSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Size` | 0 |

### EditModeEncounterEventsSetting

Lua: `Enum.EditModeEncounterEventsSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Orientation` | 0 |
| `IconDirection` | 1 |
| `ShowSpellName` | 2 |
| `IconSize` | 3 |
| `OverallSize` | 4 |
| `BackgroundTransparency` | 5 |
| `Transparency` | 6 |
| `Visibility` | 7 |
| `TooltipAnchor` | 8 |
| `ShowTimer` | 9 |
| `ViewType` | 10 |
| `FlipHorizontally` | 11 |
| `BarWidth` | 12 |
| `Padding` | 13 |

### EditModeEncounterEventsSystemIndices

Lua: `Enum.EditModeEncounterEventsSystemIndices`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Timeline` | 1 |
| `CriticalWarnings` | 2 |
| `MediumWarnings` | 3 |
| `NormalWarnings` | 4 |

### EditModeGamepadMainActionBarSetting

Lua: `Enum.EditModeGamepadMainActionBarSetting`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Compact` | 0 |
| `ShowEmptyBars` | 1 |
| `ShowButtonPrompts` | 2 |
| `ShowHighlight` | 3 |
| `ShouldExpand` | 4 |

### EditModeGroupFinderSetting

Lua: `Enum.EditModeGroupFinderSetting`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Size` | 0 |

### EditModeLayoutConsts_Mainline

*Constants* · **Versions:** Forever, Retail `[FR---]`

| Name | Type | Value |
|---|---|---|
| `EditModeDefaultLayout` | `EditModePresetLayouts` | `Enum.EditModePresetLayouts.Modern` |

### EditModeLayoutType

Lua: `Enum.EditModeLayoutType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Preset` | 0 |
| `Account` | 1 |
| `Character` | 2 |
| `Override` | 3 |

### EditModeLossOfControlSetting

Lua: `Enum.EditModeLossOfControlSetting`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Size` | 0 |

### EditModeMainActionBarEndCapSetting

Lua: `Enum.EditModeMainActionBarEndCapSetting`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Hidden` | 0 |

### EditModeMainActionBarEndCapSystemIndices

Lua: `Enum.EditModeMainActionBarEndCapSystemIndices`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `EndCapLeft` | 1 |
| `EndCapRight` | 2 |

### EditModeMicroMenuSetting

Lua: `Enum.EditModeMicroMenuSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `Orientation` | 0 |
| `Order` | 1 |
| `Size` | 2 |
| `DeprecatedEyeSize` | 3 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Orientation` | 0 |
| `Order` | 1 |
| `Size` | 2 |
| `EyeSize` | 3 |

### EditModeMinimapSetting

Lua: `Enum.EditModeMinimapSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `HeaderUnderneath` | 0 |
| `RotateMinimap` | 1 |
| `Size` | 2 |
| `IconScale` | 3 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `HeaderUnderneath` | 0 |
| `RotateMinimap` | 1 |
| `Size` | 2 |

### EditModeObjectiveTrackerSetting

Lua: `Enum.EditModeObjectiveTrackerSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Height` | 0 |
| `Opacity` | 1 |
| `TextSize` | 2 |

### EditModePersonalResourceDisplaySetting

Lua: `Enum.EditModePersonalResourceDisplaySetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Era, TBC, MoP:**

| Name | Value |
|---|---|
| `HideHealth` | 0 |
| `DeprecatedOnlyShowInCombat` | 1 |
| `HidePower` | 2 |
| `HideClassInfo` | 3 |
| `HealthBarHeight` | 4 |
| `PowerBarHeight` | 5 |
| `Padding` | 6 |
| `Opacity` | 7 |
| `VisibleSetting` | 8 |
| `Size` | 9 |
| `HideClassInfoOnPlayerFrame` | 10 |
| `ShowClassColor` | 11 |
| `BarWidth` | 12 |
| `ShowBarText` | 13 |
| `HideAltPower` | 14 |

**In Retail:**

| Name | Value |
|---|---|
| `HideHealth` | 0 |
| `DeprecatedOnlyShowInCombat` | 1 |
| `HidePower` | 2 |
| `HideClassInfo` | 3 |
| `HealthBarHeight` | 4 |
| `PowerBarHeight` | 5 |
| `Padding` | 6 |
| `Opacity` | 7 |
| `VisibleSetting` | 8 |
| `Size` | 9 |
| `HideClassInfoOnPlayerFrame` | 10 |
| `ShowClassColor` | 11 |
| `BarWidth` | 12 |
| `ShowBarText` | 13 |
| `HideAltPower` | 14 |
| `AllowMouseoverThrough` | 15 |

### EditModePresetLayouts

Lua: `Enum.EditModePresetLayouts`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `Modern` | 0 |
| `Classic` | 1 |
| `Gamepad` | 2 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Modern` | 0 |
| `Classic` | 1 |

### EditModeRaidWarningSetting

Lua: `Enum.EditModeRaidWarningSetting`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |

### EditModeSettingDisplayType

Lua: `Enum.EditModeSettingDisplayType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Dropdown` | 0 |
| `Checkbox` | 1 |
| `Slider` | 2 |

### EditModeStatusTrackingBarSetting

Lua: `Enum.EditModeStatusTrackingBarSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Height` | 0 |
| `Width` | 1 |
| `TextSize` | 2 |
| `Size` | 3 |

### EditModeStatusTrackingBarSystemIndices

Lua: `Enum.EditModeStatusTrackingBarSystemIndices`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `StatusTrackingBar1` | 1 |
| `StatusTrackingBar2` | 2 |

### EditModeSwingTimerSetting

Lua: `Enum.EditModeSwingTimerSetting`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Scale` | 0 |
| `Opacity` | 1 |
| `Visibility` | 2 |
| `Width` | 3 |
| `Height` | 4 |
| `ShowBarTitle` | 5 |
| `ShowTime` | 6 |

### EditModeSwingTimerSystemIndices

Lua: `Enum.EditModeSwingTimerSystemIndices`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `MainHand` | 1 |
| `OffHand` | 2 |
| `Ranged` | 3 |

### EditModeSwingTimerVisibility

Lua: `Enum.EditModeSwingTimerVisibility`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Always` | 0 |
| `InCombat` | 1 |
| `Hidden` | 2 |

### EditModeSystem

Lua: `Enum.EditModeSystem`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Name | Value |
|---|---|
| `ActionBar` | 0 |
| `CastBar` | 1 |
| `Minimap` | 2 |
| `UnitFrame` | 3 |
| `EncounterBar` | 4 |
| `ExtraAbilities` | 5 |
| `AuraFrame` | 6 |
| `TalkingHeadFrame` | 7 |
| `ChatFrame` | 8 |
| `VehicleLeaveButton` | 9 |
| `LootFrame` | 10 |
| `HudTooltip` | 11 |
| `ObjectiveTracker` | 12 |
| `MicroMenu` | 13 |
| `Bags` | 14 |
| `StatusTrackingBar` | 15 |
| `DurabilityFrame` | 16 |
| `TimerBars` | 17 |
| `VehicleSeatIndicator` | 18 |
| `ArchaeologyBar` | 19 |
| `CooldownViewer` | 20 |
| `PersonalResourceDisplay` | 21 |
| `EncounterEvents` | 22 |
| `DamageMeter` | 23 |
| `RaidWarning` | 24 |
| `TotemActionBar` | 25 |
| `MainActionBarEndCap` | 26 |
| `GroupFinder` | 27 |
| `LossOfControl` | 28 |
| `SwingTimer` | 29 |
| `GamepadMainActionBar` | 30 |

**In Retail:**

| Name | Value |
|---|---|
| `ActionBar` | 0 |
| `CastBar` | 1 |
| `Minimap` | 2 |
| `UnitFrame` | 3 |
| `EncounterBar` | 4 |
| `ExtraAbilities` | 5 |
| `AuraFrame` | 6 |
| `TalkingHeadFrame` | 7 |
| `ChatFrame` | 8 |
| `VehicleLeaveButton` | 9 |
| `LootFrame` | 10 |
| `HudTooltip` | 11 |
| `ObjectiveTracker` | 12 |
| `MicroMenu` | 13 |
| `Bags` | 14 |
| `StatusTrackingBar` | 15 |
| `DurabilityFrame` | 16 |
| `TimerBars` | 17 |
| `VehicleSeatIndicator` | 18 |
| `ArchaeologyBar` | 19 |
| `CooldownViewer` | 20 |
| `PersonalResourceDisplay` | 21 |
| `EncounterEvents` | 22 |
| `DamageMeter` | 23 |
| `RaidWarning` | 24 |
| `TotemActionBar` | 25 |
| `MainActionBarEndCap` | 26 |
| `GroupFinder` | 27 |
| `LossOfControl` | 28 |
| `SwingTimer` | 29 |
| `GamepadMainActionBar` | 30 |
| `GamepadInfoHud` | 31 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `ActionBar` | 0 |
| `CastBar` | 1 |
| `Minimap` | 2 |
| `UnitFrame` | 3 |
| `EncounterBar` | 4 |
| `ExtraAbilities` | 5 |
| `AuraFrame` | 6 |
| `TalkingHeadFrame` | 7 |
| `ChatFrame` | 8 |
| `VehicleLeaveButton` | 9 |
| `LootFrame` | 10 |
| `HudTooltip` | 11 |
| `ObjectiveTracker` | 12 |
| `MicroMenu` | 13 |
| `Bags` | 14 |
| `StatusTrackingBar` | 15 |
| `DurabilityFrame` | 16 |
| `TimerBars` | 17 |
| `VehicleSeatIndicator` | 18 |
| `ArchaeologyBar` | 19 |
| `CooldownViewer` | 20 |
| `PersonalResourceDisplay` | 21 |
| `EncounterEvents` | 22 |
| `DamageMeter` | 23 |
| `TotemActionBar` | 24 |

### EditModeTimerBarsSetting

Lua: `Enum.EditModeTimerBarsSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Size` | 0 |

### EditModeUnitFrameSetting

Lua: `Enum.EditModeUnitFrameSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Name | Value |
|---|---|
| `HidePortrait` | 0 |
| `CastBarUnderneath` | 1 |
| `BuffsOnTop` | 2 |
| `UseLargerFrame` | 3 |
| `UseRaidStylePartyFrames` | 4 |
| `ShowPartyFrameBackground` | 5 |
| `UseHorizontalGroups` | 6 |
| `CastBarOnSide` | 7 |
| `ShowCastTime` | 8 |
| `ViewRaidSize` | 9 |
| `FrameWidth` | 10 |
| `FrameHeight` | 11 |
| `DisplayBorder` | 12 |
| `RaidGroupDisplayType` | 13 |
| `SortPlayersBy` | 14 |
| `RowSize` | 15 |
| `FrameSize` | 16 |
| `ViewArenaSize` | 17 |
| `AuraOrganizationType` | 18 |
| `DebuffIconSize` | 19 |
| `Opacity` | 20 |
| `BigDefensiveIconSize` | 21 |
| `BuffIconSize` | 22 |

**In Retail:**

| Name | Value |
|---|---|
| `HidePortrait` | 0 |
| `CastBarUnderneath` | 1 |
| `BuffsOnTop` | 2 |
| `UseLargerFrame` | 3 |
| `UseRaidStylePartyFrames` | 4 |
| `ShowPartyFrameBackground` | 5 |
| `UseHorizontalGroups` | 6 |
| `CastBarOnSide` | 7 |
| `ShowCastTime` | 8 |
| `ViewRaidSize` | 9 |
| `FrameWidth` | 10 |
| `FrameHeight` | 11 |
| `DisplayBorder` | 12 |
| `RaidGroupDisplayType` | 13 |
| `SortPlayersBy` | 14 |
| `RowSize` | 15 |
| `FrameSize` | 16 |
| `ViewArenaSize` | 17 |
| `AuraOrganizationType` | 18 |
| `DebuffIconSize` | 19 |
| `Opacity` | 20 |
| `BigDefensiveIconSize` | 21 |
| `BuffIconSize` | 22 |
| `UseHorizontalLayout` | 23 |
| `GrowDirection` | 24 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `HidePortrait` | 0 |
| `CastBarUnderneath` | 1 |
| `BuffsOnTop` | 2 |
| `UseLargerFrame` | 3 |
| `UseRaidStylePartyFrames` | 4 |
| `ShowPartyFrameBackground` | 5 |
| `UseHorizontalGroups` | 6 |
| `CastBarOnSide` | 7 |
| `ShowCastTime` | 8 |
| `ViewRaidSize` | 9 |
| `FrameWidth` | 10 |
| `FrameHeight` | 11 |
| `DisplayBorder` | 12 |
| `RaidGroupDisplayType` | 13 |
| `SortPlayersBy` | 14 |
| `RowSize` | 15 |
| `FrameSize` | 16 |
| `ViewArenaSize` | 17 |
| `AuraOrganizationType` | 18 |
| `IconSize` | 19 |
| `Opacity` | 20 |
| `BigDefensiveIconSize` | 21 |

### EditModeUnitFrameSystemIndices

Lua: `Enum.EditModeUnitFrameSystemIndices`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Player` | 1 |
| `Target` | 2 |
| `Focus` | 3 |
| `Party` | 4 |
| `Raid` | 5 |
| `Boss` | 6 |
| `Arena` | 7 |
| `Pet` | 8 |

### EditModeVehicleSeatIndicatorSetting

Lua: `Enum.EditModeVehicleSeatIndicatorSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Size` | 0 |

### EncounterEventsIconDirection

Lua: `Enum.EncounterEventsIconDirection`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Left` | 0 |
| `Right` | 1 |
| `Top` | 0 |
| `Bottom` | 1 |

### EncounterEventsOrientation

Lua: `Enum.EncounterEventsOrientation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Horizontal` | 0 |
| `Vertical` | 1 |

### EncounterEventsTooltipAnchor

Lua: `Enum.EncounterEventsTooltipAnchor`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Hidden` | 0 |
| `Default` | 1 |
| `Cursor` | 2 |

### EncounterEventsViewType

Lua: `Enum.EncounterEventsViewType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Timeline` | 0 |
| `Bars` | 1 |

### EncounterEventsVisibility

Lua: `Enum.EncounterEventsVisibility`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Always` | 0 |
| `InEncounter` | 1 |
| `DeprecatedHidden` | 2 |

### MicroMenuOrder

Lua: `Enum.MicroMenuOrder`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `Reverse` | 1 |

### MicroMenuOrientation

Lua: `Enum.MicroMenuOrientation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Horizontal` | 0 |
| `Vertical` | 1 |

### PersonalResourceDisplayVisibleSetting

Lua: `Enum.PersonalResourceDisplayVisibleSetting`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Always` | 0 |
| `InCombat` | 1 |
| `Hidden` | 2 |

### RaidAuraOrganizationType

Lua: `Enum.RaidAuraOrganizationType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Legacy` | 0 |
| `BuffsTopDebuffsBottom` | 1 |
| `BuffsRightDebuffsLeft` | 2 |

### RaidDispelDisplayType

Lua: `Enum.RaidDispelDisplayType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Disabled` | 0 |
| `DispellableByMe` | 1 |
| `DisplayAll` | 2 |

### RaidDispelOverlayType

Lua: `Enum.RaidDispelOverlayType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Disabled` | 0 |
| `UseDebuffColor` | 1 |
| `UseBlack` | 2 |

### RaidGroupDisplayType

Lua: `Enum.RaidGroupDisplayType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `SeparateGroupsVertical` | 0 |
| `SeparateGroupsHorizontal` | 1 |
| `CombineGroupsVertical` | 2 |
| `CombineGroupsHorizontal` | 3 |

### SortPlayersBy

Lua: `Enum.SortPlayersBy`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Role` | 0 |
| `Group` | 1 |
| `Alphabetical` | 2 |

### ViewArenaSize

Lua: `Enum.ViewArenaSize`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Two` | 0 |
| `Three` | 1 |

### ViewRaidSize

Lua: `Enum.ViewRaidSize`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Name | Value |
|---|---|
| `Ten` | 0 |
| `TwentyFive` | 1 |
| `Forty` | 2 |
| `Twenty` | 3 |

**In Retail, Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Ten` | 0 |
| `TwentyFive` | 1 |
| `Forty` | 2 |
