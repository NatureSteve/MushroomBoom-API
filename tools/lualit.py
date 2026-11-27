"""Minimal parser for the Lua table literals used in Blizzard's API documentation
exports and Ketho's BlizzardInterfaceResources. It never executes Lua."""
import re

_TOK = re.compile(r'''
    (?P<ws>\s+|--\[\[.*?\]\]|--[^\n]*) |
    (?P<str>"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*') |
    (?P<num>-?0x[0-9a-fA-F]+|-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?) |
    (?P<name>[A-Za-z_][A-Za-z0-9_.]*) |
    (?P<sym>[{}=,;\[\]():+*/#-])
''', re.X | re.S)


def tokenize(src):
    pos, out = 0, []
    while pos < len(src):
        m = _TOK.match(src, pos)
        if not m:
            raise ValueError(f"bad char at {pos}: {src[pos:pos+30]!r}")
        pos = m.end()
        k = m.lastgroup
        if k == 'ws':
            continue
        out.append((k, m.group()))
    return out


def _unq(s):
    body = s[1:-1]
    return re.sub(r'\\(.)', lambda m: {'n': '\n', 't': '\t'}.get(m.group(1), m.group(1)), body)


class _P:
    def __init__(self, toks):
        self.t, self.i = toks, 0

    def peek(self, o=0):
        return self.t[self.i + o] if self.i + o < len(self.t) else (None, None)

    def take(self, v=None):
        tok = self.t[self.i]
        if v is not None and tok[1] != v:
            raise ValueError(f"expected {v}, got {tok}")
        self.i += 1
        return tok

    def value(self):
        k, v = self.peek()
        if v == '{':
            return self.table()
        self.take()
        if k == 'str':
            return _unq(v)
        if k == 'num' and self.peek()[1] not in (',', ';', '}', None):
            parts = [v]
            while self.peek()[1] not in (',', ';', '}', None):
                parts.append(self.take()[1])
            return ' '.join(parts)
        if k == 'num':
            return int(v, 16) if 'x' in v.lower() else (float(v) if ('.' in v or 'e' in v.lower()) else int(v))
        if k == 'name' or v in ('-', '#', '('):
            parts = [v]
            while self.peek()[1] not in (',', ';', '}', None):
                parts.append(self.take()[1])
            if len(parts) == 1 and k == 'name':
                return {'true': True, 'false': False, 'nil': None}.get(v, v)
            return ' '.join(parts)
        raise ValueError(f"unexpected {k} {v}")

    def table(self):
        self.take('{')
        arr, d = [], {}
        while self.peek()[1] != '}':
            k, v = self.peek()
            if k == 'name' and self.peek(1)[1] == '=':
                self.take(); self.take('=')
                d[v] = self.value()
            elif v == '[':
                self.take('['); key = self.value(); self.take(']'); self.take('=')
                d[key] = self.value()
            else:
                arr.append(self.value())
            if self.peek()[1] in (',', ';'):
                self.take()
        self.take('}')
        if d and arr:
            d['__array'] = arr
            return d
        return d if d else arr


def parse_assignments(src):
    """Return {name: value} for every top-level `[local] Name = <table>` in src."""
    toks = tokenize(src)
    p, out = _P(toks), {}
    while p.i < len(toks):
        k, v = p.peek()
        if v == 'local':
            p.take(); continue
        if k == 'name' and p.peek(1)[1] == '=' and p.peek(2)[1] == '{':
            p.take(); p.take('=')
            out[v] = p.table()
        else:
            p.take()
    return out
