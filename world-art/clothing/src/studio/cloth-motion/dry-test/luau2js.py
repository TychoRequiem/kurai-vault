"""Turns a plain Luau file into JavaScript, so the real source runs outside Studio (no Luau program is installed here). Only what our modules use; no type notes.
python luau2js.py in.luau out.js"""
import re, sys
TOK = re.compile(r'''(?P<ws>\s+|--\[\[.*?\]\]|--[^\n]*)|(?P<num>0x[0-9a-fA-F]+|\d*\.?\d+(?:[eE][-+]?\d+)?)|(?P<str>"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|(?P<name>[A-Za-z_]\w*)|(?P<op>\.\.\.|\.\.=|//=|[-+*/%^]=|==|~=|<=|>=|\.\.|//|[-+*/%^#<>=(){}\[\];:,.])''', re.S)
KEY = set('and break do else elseif end false for function if in local nil not or repeat return then true until while'.split())
def lex(s):
    i, out, line = 0, [], 1
    while i < len(s):
        m = TOK.match(s, i)
        if not m: raise SyntaxError(f'line {line}: {s[i:i + 20]!r}')
        if m.lastgroup != 'ws': out.append((m.lastgroup if m[0] not in KEY else 'key', m[0], line))
        line += m[0].count('\n'); i = m.end()
    return out + [('eof', '', line)]
BIN = {'or': 1, 'and': 2, '<': 3, '>': 3, '<=': 3, '>=': 3, '~=': 3, '==': 3, '..': 4, '+': 5, '-': 5, '*': 6, '/': 6, '//': 6, '%': 6, '^': 8}
FN = {'+': 'add', '-': 'sub', '*': 'mul', '/': 'div', '//': 'idiv', '%': 'mod', '^': 'pow', '..': 'cat', '<': 'lt', '<=': 'le'}
RES = set('var new class delete typeof this function default case switch void with const let export import yield await static enum super throw try catch finally null'.split())
class P:
    def __init__(s, src): s.t = lex(src); s.i = 0; s.scope = [set()]
    def pk(s, *v): return s.t[s.i][1] in v and s.t[s.i][0] in ('op', 'key')
    def err(s, w): raise SyntaxError(f'line {s.t[s.i][2]}: wanted {w}, found {s.t[s.i][1]!r}')
    def eat(s, v):
        if not s.pk(v): s.err(v)
        s.i += 1
    def got(s, v):
        if s.pk(v): s.i += 1; return True
        return False
    def name(s):
        k, v, _ = s.t[s.i]
        if k != 'name': s.err('name')
        s.i += 1; return v
    def id(s, n): return n + '_' if n in RES or n == 'M' else n
    def decl(s, n): s.scope[-1].add(n); return s.id(n)
    def ref(s, n): return s.id(n) if any(n in q for q in s.scope) else f'G.{n}'
    def block(s, *end):
        s.scope.append(set()); o = []
        while not s.pk(*end) and s.t[s.i][0] != 'eof': o.append(s.stat())
        s.scope.pop(); return '\n'.join(o)
    def func(s, me=False):
        s.eat('('); s.scope.append(set()); a = [s.decl('self')] if me else []
        while not s.pk(')'):
            a.append(s.decl(s.name()))
            if not s.got(','): break
        s.eat(')'); b = s.block('end'); s.eat('end'); s.scope.pop(); return f'(function({", ".join(a)}){{{b}\n}})'
    def exprs(s):
        o = [s.expr()]
        while s.got(','): o.append(s.expr())
        return o
    def one(s, e): return f'one({e[1]})' if e[0] == 'call' else e[1]
    def stat(s):
        k, v, ln = s.t[s.i]
        if s.got(';'): return ''
        if s.got('local'):
            if s.got('function'): n = s.decl(s.name()); return f'let {n} = {s.func()};'
            ns = [s.name()]
            while s.got(','): ns.append(s.name())
            es = s.exprs() if s.got('=') else []
            if len(ns) == 1: r = f'let {s.id(ns[0])} = {s.one(es[0]) if es else "undefined"};'
            elif not es: r = 'let ' + ', '.join(map(s.id, ns)) + ';'
            else: r = f'let [{", ".join(map(s.id, ns))}] = {s.many(es)};'
            for n in ns: s.decl(n)
            return r
        if s.got('function'):
            n = s.name(); e = s.ref(n); path = None; me = False
            while s.pk('.', ':'):
                me = s.t[s.i][1] == ':'; s.i += 1; e = e if path is None else f'idx({e}, "{path}")'; path = s.name()
            f = s.func(me); return f'set({e}, "{path}", {f});' if path else f'{e} = {f};'
        if s.got('if'):
            o = f'if (tr({s.one(s.expr())})) {{'; s.eat('then'); o += s.block('elseif', 'else', 'end')
            while s.got('elseif'): o += f'}} else if (tr({s.one(s.expr())})) {{'; s.eat('then'); o += s.block('elseif', 'else', 'end')
            if s.got('else'): o += '} else {' + s.block('end')
            s.eat('end'); return o + '}'
        if s.got('while'): c = s.one(s.expr()); s.eat('do'); b = s.block('end'); s.eat('end'); return f'while (tr({c})) {{{b}}}'
        if s.got('do'): b = s.block('end'); s.eat('end'); return f'{{{b}}}'
        if s.got('return'):
            if s.pk('end', 'else', 'elseif', 'until') or s.t[s.i][0] == 'eof': return 'return;'
            es = s.exprs(); return f'return {es[0][1] if len(es) == 1 else f"new Multi(...{s.many(es)})"};'
        if s.got('break'): return 'break;'
        if v == 'continue' and s.t[s.i + 1][1] not in ('=', '.', '(', ',', ':', '['): s.i += 1; return 'continue;'
        if s.got('for'):
            ns = [s.name()]
            if s.got('='):
                es = [s.one(e) for e in s.exprs()]; s.eat('do'); s.scope.append({ns[0]}); b = s.block('end'); s.scope.pop(); s.eat('end'); st = es[2] if len(es) > 2 else '1'; n = s.id(ns[0])
                return f'for (let [$i, $e, $s] = [{es[0]}, {es[1]}, {st}]; $s > 0 ? $i <= $e : $i >= $e; $i += $s) {{ let {n} = $i;{b}}}'
            while s.got(','): ns.append(s.name())
            s.eat('in'); e = s.one(s.expr()); s.eat('do'); s.scope.append(set(ns)); b = s.block('end'); s.scope.pop(); s.eat('end'); return f'for (let [{", ".join(map(s.id, ns))}] of iter({e})) {{{b}}}'
        e = s.suffix()
        if e[0] == 'call' and not s.pk('=', ','): return e[1] + ';'
        for op in ('+=', '-=', '*=', '/=', '..='):
            if s.got(op): r = f'{FN[op[:-1]]}({e[1]}, {s.one(s.expr())})'; return s.put(e, r)
        ts = [e]
        while s.got(','): ts.append(s.suffix())
        s.eat('='); es = s.exprs()
        if len(ts) == 1: return s.put(e, s.one(es[0]))
        return f'{{ let m__ = {s.many(es)}; ' + ' '.join(s.put(t, f'm__[{i}]') for i, t in enumerate(ts)) + '}'
    def many(s, es): return '[' + ', '.join([s.one(e) for e in es[:-1]] + [f'...many({es[-1][1]})' if es[-1][0] == 'call' else es[-1][1]]) + ']'
    def put(s, t, v): return f'set({t[2]}, {t[3]}, {v});' if t[0] == 'idx' else f'{t[1]} = {v};'
    def args(s):
        if s.t[s.i][0] == 'str': s.i += 1; return s.t[s.i - 1][1]
        if s.pk('{'): return s.table()
        s.eat('(')
        if s.got(')'): return ''
        es = s.exprs(); s.eat(')'); return ', '.join([s.one(e) for e in es[:-1]] + [f'...many({es[-1][1]})' if es[-1][0] == 'call' else es[-1][1]])
    def suffix(s):
        if s.got('('): e = ('val', f'({s.one(s.expr())})'); s.eat(')')
        else: n = s.name(); e = ('var', s.ref(n))
        while True:
            if s.got('.'): n = s.name(); o = s.one(e); e = ('idx', f'idx({o}, "{n}")', o, f'"{n}"')
            elif s.got('['): k = s.one(s.expr()); s.eat(']'); o = s.one(e); e = ('idx', f'idx({o}, {k})', o, k)
            elif s.got(':'): n = s.name(); a = s.args(); e = ('call', f'meth({s.one(e)}, "{n}"{", " + a if a else ""})')
            elif s.pk('(', '{') or s.t[s.i][0] == 'str': e = ('call', f'{s.one(e)}({s.args()})')
            else: return e
    def table(s):
        s.eat('{'); o = []; n = 1; tail = None
        while not s.pk('}'):
            if s.pk('['): s.i += 1; k = s.one(s.expr()); s.eat(']'); s.eat('='); o.append(f'[{k}, {s.one(s.expr())}]')
            elif s.t[s.i][0] == 'name' and s.t[s.i + 1][1] == '=': k = s.name(); s.i += 1; o.append(f'["{k}", {s.one(s.expr())}]')
            else:
                e = s.expr(); o.append(f'[{n}, {s.one(e)}]'); n += 1
            if not (s.got(',') or s.got(';')): break
        s.eat('}'); return f'T.of([{", ".join(o)}])'
    def atom(s):
        k, v, _ = s.t[s.i]
        if k == 'num' or k == 'str': s.i += 1; return ('val', v)
        if v in ('true', 'false') : s.i += 1; return ('val', v)
        if s.got('nil'): return ('val', 'undefined')
        if s.pk('{'): return ('val', s.table())
        if s.got('function'): return ('val', s.func())
        if s.got('if'):
            c = s.one(s.expr()); s.eat('then'); a = s.one(s.expr()); s.eat('else'); return ('val', f'(tr({c}) ? {a} : {s.one(s.expr())})')
        return s.suffix()
    def expr(s, lim=0):
        if s.got('not'): e = ('val', f'!tr({s.one(s.expr(7))})')
        elif s.got('-'): e = ('val', f'neg({s.one(s.expr(7))})')
        elif s.got('#'): e = ('val', f'len({s.one(s.expr(7))})')
        else: e = s.atom()
        while s.t[s.i][1] in BIN and s.t[s.i][0] in ('op', 'key') and BIN[s.t[s.i][1]] > lim:
            op = s.t[s.i][1]; s.i += 1; r = s.one(s.expr(BIN[op] - (op in ('^', '..')))); l = s.one(e)
            if op == 'and': q = f'and({l}, () => {r})'
            elif op == 'or': q = f'or({l}, () => {r})'
            elif op == '==': q = f'eq({l}, {r})'
            elif op == '~=': q = f'!eq({l}, {r})'
            elif op == '>': q = f'lt({r}, {l})'
            elif op == '>=': q = f'le({r}, {l})'
            else: q = f'{FN[op]}({l}, {r})'
            e = ('val', q)
        return e
def convert(src):
    p = P(src); b = p.block()
    if p.t[p.i][0] != 'eof': p.err('end of file')
    return "'use strict';\nconst { T, Multi, G, one, many, idx, set, meth, iter, tr, add, sub, mul, div, idiv, mod, pow, cat, lt, le, eq, neg, len, and, or } = require(process.env.CLOTH_LIB || './roblox.js');\nmodule.exports = (function () {\n" + b + '\n})();\n'
if __name__ == '__main__': open(sys.argv[2], 'w', encoding='utf8').write(convert(open(sys.argv[1], encoding='utf8').read()))
