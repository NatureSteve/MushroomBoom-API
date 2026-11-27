# TransmogConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** TransmogConstants
- **Source file(s):** `TransmogConstantsDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### Transmog

*Constants* · **Versions:** all flavors `[RETM]`

| Name | Type | Value |
|---|---|---|
| `NoTransmogID` | `number` | `0` |
| `MainHandTransmogIsIndividualWeapon` | `number` | `-1` |
| `MainHandTransmogIsPairedWeapon` | `number` | `0` |

### TransmogSlot

Lua: `Enum.TransmogSlot`

*Enumeration* · **Versions:** all flavors `[RETM]`

**In Retail:**

| Name | Value |
|---|---|
| `Head` | 0 |
| `Shoulder` | 1 |
| `Back` | 2 |
| `Chest` | 3 |
| `Body` | 4 |
| `Tabard` | 5 |
| `Wrist` | 6 |
| `Hand` | 7 |
| `Waist` | 8 |
| `Legs` | 9 |
| `Feet` | 10 |
| `Mainhand` | 11 |
| `Offhand` | 12 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Head` | 0 |
| `Shoulder` | 1 |
| `Back` | 2 |
| `Chest` | 3 |
| `Body` | 4 |
| `Tabard` | 5 |
| `Wrist` | 6 |
| `Hand` | 7 |
| `Waist` | 8 |
| `Legs` | 9 |
| `Feet` | 10 |
| `Mainhand` | 11 |
| `Offhand` | 12 |
| `Ranged` | 13 |
