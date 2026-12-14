"""Resolve what nextjs.org assembles at build time in a raw Next.js docs/ tree.

Fills Pages Router stub pages (frontmatter `source:`) with their App Router
source body, keeps <AppOnly> content on App Router pages and <PagesOnly> on
Pages Router pages (dropping the other), removes the "DO NOT EDIT" / "content
shared between routers" editor comments, renames 01-app/03-api-reference and
02-pages/04-api-reference to api-reference/, and leaves 04-community untouched.
Reproduces libraries/nextjs/16.4.5/content exactly from docs/ at v16.4.5.

usage: python3 -I tools/nextjs_docs.py <raw docs dir> <out content dir>
"""
import os, re, sys
src, out = sys.argv[1], sys.argv[2]
FM = re.compile(r'\A---\n(.*?\n)---\n', re.S)
COMMENT = re.compile(r'\n*[ \t]*\{/\*\s*(DO NOT EDIT|The content of this doc is shared)[^\n]*?\*/\}[ \t]*\n*')

def strip_num(p):
    return '/'.join(re.sub(r'^\d\d-', '', s) for s in p.split('/'))

def variant(body, keep):
    drop = 'PagesOnly' if keep == 'AppOnly' else 'AppOnly'
    body = re.sub(r'<%s\s*>.*?</%s\s*>' % (drop, drop), '', body, flags=re.S)
    body = re.sub(r'</?%s\s*>' % keep, '', body)
    return body

def outpath(rel):
    rel = rel.replace('01-app/03-api-reference', '01-app/api-reference')
    rel = rel.replace('02-pages/04-api-reference', '02-pages/api-reference')
    return rel

files = {}
for root, _, fs in os.walk(src):
    for f in fs:
        rel = os.path.relpath(os.path.join(root, f), src)
        files[rel] = open(os.path.join(root, f), encoding='utf-8').read()
# map site path (app/getting-started/fonts) -> rel
site = {}
for rel in files:
    p = strip_num(rel[:-4] if rel.endswith('.mdx') else rel)
    if p.endswith('/index'): p = p[:-6]
    site[p] = rel
filled = 0
for rel, text in files.items():
    dst = os.path.join(out, outpath(rel))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if rel.startswith('04-community/') or not rel.endswith('.mdx'):
        open(dst, 'w', encoding='utf-8').write(text); continue
    keep = 'PagesOnly' if rel.startswith('02-pages/') else 'AppOnly'
    m = FM.match(text)
    fm, body = (m.group(0), text[m.end():]) if m else ('', text)
    sm = re.search(r'^source:\s*(\S+)\s*$', fm, re.M)
    if sm and rel.startswith('02-pages/'):
        s = sm.group(1).strip('\'"')
        srel = site.get(s)
        if srel is None:
            print('MISSING SOURCE', rel, s, file=sys.stderr)
        else:
            stext = files[srel]
            sm2 = FM.match(stext)
            body = stext[sm2.end():] if sm2 else stext
            filled += 1
    body = COMMENT.sub('\n', body)
    body = variant(body, keep)
    body = re.sub(r'\n{3,}', '\n\n', body)
    open(dst, 'w', encoding='utf-8').write(fm + body)
print('filled', filled, 'files', len(files))
