# Global functions

Every global function that exists in each client, documented by Blizzard or not (from Ketho's BlizzardInterfaceResources dumps). Documented `C_` namespace functions are not repeated here: see [../api/INDEX.md](../api/INDEX.md). The `C` page lists only the `C_` functions that exist in a client but are missing from Blizzard's docs.

Each row says where the signature comes from:
- **Blizzard docs**: the full signature from Blizzard's own export, linked.
- **wiki**: signature from warcraft.wiki.gg via Ketho's annotations. It describes Retail; Classic clients usually match, but check the wiki page for Classic differences.
- **Wowpedia**: undocumented by Blizzard; signature from the Wowpedia dump, with a *Wowpedia notes* link to arguments, returns, details and patch history ([../wowpedia/INDEX.md](../wowpedia/INDEX.md)).
- **Forever client**: the usage line built into the WoW Forever client, for functions Blizzard's export leaves out. It comes from Blizzard, so **trust its arguments over the Signature column** when they differ; `[x]` means optional. It rarely names the return values, and a few lines have typos.
- **inferred from Blizzard UI**: undocumented, so the *Signature* column shows the most informative line where Blizzard's own UI code calls it (Classic code first). It shows real argument and return names, but it is a usage example, not a full signature.
- **none**: undocumented and never called by Blizzard's UI. Read the wiki page linked, or the FrameXML source in Gethe/wow-ui-source.

Lua-defined compatibility globals (such as `CombatLogGetCurrentEventInfo`) are not in these tables; see [deprecated-aliases.md](deprecated-aliases.md).

| Letter | Count |
|---|---|
| [A](A.md) | 48 |
| [B](B.md) | 55 |
| [C](C.md) | 822 |
| [D](D.md) | 35 |
| [E](E.md) | 52 |
| [F](F.md) | 13 |
| [G](G.md) | 973 |
| [H](H.md) | 30 |
| [I](I.md) | 205 |
| [J](J.md) | 11 |
| [K](K.md) | 1 |
| [L](L.md) | 24 |
| [M](M.md) | 26 |
| [N](N.md) | 6 |
| [O](O.md) | 4 |
| [P](P.md) | 69 |
| [Q](Q.md) | 26 |
| [R](R.md) | 71 |
| [S](S.md) | 265 |
| [T](T.md) | 55 |
| [U](U.md) | 208 |
| [V](V.md) | 15 |
| [W](W.md) | 4 |

## Lua standard library available to addons

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| `abs` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `acos` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `asin` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `assert` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `atan` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `atan2` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `bit.arshift` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `bit.band` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `bit.bnot` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `bit.bor` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `bit.bxor` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `bit.lshift` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `bit.mod` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `bit.rshift` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `ceil` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `Clamp` | ✓ | ✓ | · | · | · |
| `collectgarbage` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `coroutine.create` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `coroutine.resume` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `coroutine.running` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `coroutine.status` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `coroutine.wrap` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `coroutine.yield` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `cos` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `CountTable` | ✓ | ✓ | · | · | · |
| `date` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `deg` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `difftime` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `error` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `exp` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `fastrandom` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `floor` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `foreach` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `foreachi` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `format` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `frexp` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `gcinfo` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `getfenv` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `GetKeysArray` | ✓ | ✓ | · | · | · |
| `getmetatable` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `getn` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `GetValuesArray` | ✓ | ✓ | · | · | · |
| `gmatch` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `gsub` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `ipairs` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `ldexp` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `Lerp` | ✓ | ✓ | · | · | · |
| `loadstring` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `log` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `log10` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.abs` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.acos` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.asin` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.atan` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.atan2` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.ceil` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.clamp` | ✓ | ✓ | · | · | · |
| `math.cos` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.cosh` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.deg` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.exp` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.floor` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.fmod` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.frexp` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.isfinite` | ✓ | ✓ | · | · | · |
| `math.isinf` | ✓ | ✓ | · | · | · |
| `math.isnan` | ✓ | ✓ | · | · | · |
| `math.ldexp` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.lerp` | ✓ | ✓ | · | · | · |
| `math.log` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.log10` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.max` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.min` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.modf` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.normalize` | ✓ | ✓ | · | · | · |
| `math.pow` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.rad` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.random` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.remap` | ✓ | ✓ | · | · | · |
| `math.round` | ✓ | ✓ | · | · | · |
| `math.saturate` | ✓ | ✓ | · | · | · |
| `math.sign` | ✓ | ✓ | · | · | · |
| `math.sin` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.sinh` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.sqrt` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.tan` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.tanh` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `math.wrap` | ✓ | ✓ | · | · | · |
| `max` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `min` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `mod` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `newproxy` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `next` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `pairs` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `pcall` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `rad` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `random` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `rawequal` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `rawget` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `rawset` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `Round` | ✓ | ✓ | · | · | · |
| `RoundToSignificantDigits` | ✓ | ✓ | · | · | · |
| `Saturate` | ✓ | ✓ | · | · | · |
| `select` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `setfenv` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `setmetatable` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `Sign` | ✓ | ✓ | · | · | · |
| `sin` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `sort` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `sqrt` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strbyte` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strchar` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strcmputf8i` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strconcat` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strfind` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.byte` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.char` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.concat` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.contains` | ✓ | ✓ | · | · | · |
| `string.endswith` | ✓ | ✓ | · | · | · |
| `string.find` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.format` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.gfind` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.gmatch` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.gsub` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.join` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.len` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.lower` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.ltrim` | ✓ | ✓ | · | · | · |
| `string.match` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.rep` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.reverse` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.rtrim` | ✓ | ✓ | · | · | · |
| `string.split` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.startswith` | ✓ | ✓ | · | · | · |
| `string.sub` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.trim` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `string.upper` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strjoin` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strlen` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strlenutf8` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strlower` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strmatch` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strrep` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strrev` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strsplit` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strsplittable` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strsub` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strtrim` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `strupper` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.concat` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.contains` | ✓ | ✓ | · | · | · |
| `table.count` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.create` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.foreach` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.foreachi` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.freeze` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.getcountinfo` | ✓ | ✓ | · | · | · |
| `table.getn` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.indexof` | ✓ | ✓ | · | · | · |
| `table.insert` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.isempty` | ✓ | ✓ | · | · | · |
| `table.isfrozen` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.keys` | ✓ | ✓ | · | · | · |
| `table.maxn` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.remove` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.removemulti` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.removeunordered` | ✓ | ✓ | · | · | · |
| `table.removevalue` | ✓ | ✓ | · | · | · |
| `table.setn` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.sort` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `table.values` | ✓ | ✓ | · | · | · |
| `table.wipe` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `TableIsEmpty` | ✓ | ✓ | · | · | · |
| `tan` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `tContains` | ✓ | ✓ | · | · | · |
| `tDeleteItem` | ✓ | ✓ | · | · | · |
| `time` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `tIndexOf` | ✓ | ✓ | · | · | · |
| `tinsert` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `tonumber` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `tostring` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `tremove` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `tUnorderedRemove` | ✓ | ✓ | · | · | · |
| `type` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `unpack` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `wipe` | ✓ | ✓ | ✓ | ✓ | ✓ |
| `xpcall` | ✓ | ✓ | ✓ | ✓ | ✓ |

Signature coverage: 5217 from Blizzard docs, 1863 from the wiki, 114 inferred from Blizzard's UI code, 54 with nothing. 772 undocumented functions also have a usage line from the Forever client.
