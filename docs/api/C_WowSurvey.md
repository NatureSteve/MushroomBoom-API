# C_WowSurvey

- **Present in:** all flavors
- **Namespace:** `C_WowSurvey` (functions are called as `C_WowSurvey.Name(...)`)
- **Blizzard system name(s):** WowSurvey
- **Source file(s):** `WowSurveyDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [OpenSurvey](#c_wowsurveyopensurvey) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TriggerSurveyServe](#c_wowsurveytriggersurveyserve) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_WowSurvey.OpenSurvey

**Versions:** all flavors `[FRETM]`

```lua
C_WowSurvey.OpenSurvey()
```

Flags: `HasRestrictions`

### C_WowSurvey.TriggerSurveyServe

**Versions:** all flavors `[FRETM]`

```lua
C_WowSurvey.TriggerSurveyServe(deliveryMoment)
```

| Argument | Type | Notes |
|---|---|---|
| `deliveryMoment` | [`SurveyDeliveryMoment`](WowSurveyConstants.md#surveydeliverymoment) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SURVEY_DELIVERED](#survey_delivered) | ✓ | ✓ | ✓ | ✓ | ✓ |

### SURVEY_DELIVERED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
