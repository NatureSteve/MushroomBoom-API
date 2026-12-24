# SecretPredicates

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SecretPredicates
- **Source file(s):** `SecretPredicatesDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Predicates

Conditions the client checks before running functions flagged with them (the flag appears in each function's *Flags* line).

| Predicate | Kind | Failure mode | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|---|---|
| `RequiresComparableUnitTokens` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ | ✓ |
| `RequiresDeclassifiedUnitIdentity` | Precondition | ReturnWithError | ✓ | ✓ | ✓ | ✓ | ✓ |
| `RequiresFontStringTextAccess` | Precondition | ReturnNothing | ✓ | ✓ | ✓ | ✓ | ✓ |
| `RequiresNonSecretAura` | Precondition |  | ✓ | ✓ | · | · | · |
| `RequiresScriptObjectAlphaAccess` | Precondition | ReturnWithError | ✓ | ✓ | ✓ | ✓ | ✓ |
| `RequiresScriptObjectDesaturationAccess` | Precondition | ReturnWithError | ✓ | ✓ | ✓ | ✓ | ✓ |
| `RequiresStatusBarDesaturationAccess` | Precondition | ReturnWithError | ✓ | ✓ | ✓ | ✓ | ✓ |
| `RequiresUnitAuraAccess` | Precondition | Error | ✓ | ✓ | · | · | · |
| `RequiresUnitIdentityAccess` | Precondition | ReturnWithError | ✓ | ✓ | ✓ | ✓ | ✓ |
| `SecretInActivePvPMatch` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretInChatMessagingLockdown` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretOnRestrictedMaps` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenAnchoringSecret` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenAurasRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenCooldownsRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenInCombat` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenLossOfControlInfoRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenLossOfControlRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenTotemSlotSecret` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenUnitAuraRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenUnitComparisonRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenUnitHealthMaxRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenUnitIdentityRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenUnitNameIdentityRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenUnitPossessionRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenUnitPowerMaxRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenUnitPowerRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenUnitSpellCastRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenUnitStatsRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenUnitThreatStateRestricted` | Secret |  | ✓ | ✓ | · | · | · |
| `SecretWhenUnitThreatValuesRestricted` | Secret |  | ✓ | ✓ | · | · | · |
