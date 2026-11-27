# ValidateNameConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ValidateNameConstants
- **Source file(s):** `ValidateNameConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### ScrubStringFlags

Lua: `Enum.ScrubStringFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `TruncateNewLines` | 1 |
| `AllowBarCodes` | 2 |
| `StripControlCodes` | 4 |

### ValidateNameResult

Lua: `Enum.ValidateNameResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `Failure` | 1 |
| `NoName` | 2 |
| `TooShort` | 3 |
| `TooLong` | 4 |
| `InvalidCharacter` | 5 |
| `MixedLanguages` | 6 |
| `Profane` | 7 |
| `Reserved` | 8 |
| `InvalidApostrophe` | 9 |
| `MultipleApostrophes` | 10 |
| `ThreeConsecutive` | 11 |
| `InvalidSpace` | 12 |
| `ConsecutiveSpaces` | 13 |
| `RussianConsecutiveSilentCharacters` | 14 |
| `RussianSilentCharacterAtBeginningOrEnd` | 15 |
| `DeclensionDoesntMatchBaseName` | 16 |
| `SpacesDisallowed` | 17 |
