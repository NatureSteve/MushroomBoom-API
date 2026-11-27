# C_SkillInfo

- **Present in:** all flavors
- **Namespace:** `C_SkillInfo` (functions are called as `C_SkillInfo.Name(...)`)
- **Blizzard system name(s):** SkillInfo
- **Source file(s):** `SkillInfoDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [SKILL_LINES_CHANGED](#skill_lines_changed) | ✓ | ✓ | ✓ | ✓ |

### SKILL_LINES_CHANGED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`
