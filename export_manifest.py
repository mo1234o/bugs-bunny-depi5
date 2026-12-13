# export manifest of (sheet, tcid) -> script file + js code for image rendering
import json, hashlib
import make_testcases_v2 as G

SHEET = {'Mostafa R. Algezawy':'Mostafa','Shorouk Mohamed Hamdan':'Shorouk',
         'Mohamed Farouk Ahmed Shafik':'Farouk','Amr Ismail Abdelazeem Ismail':'Amr',
         'Mohamed Ahmed Elsayed Zahran':'Zahran'}

cells = []   # per testcase row
renders = {} # unique images to generate
for i, t in enumerate(G.TC, 1):
    mod = t[0]
    owner = G.MOD_OWNER.get(mod)
    if not owner:
        continue
    mjs = G.MEMBER_JS.get(owner) or ['manual_check.js']
    fname = mjs[(i - 1) % len(mjs)]
    code = G.JS_SNIP.get(mod, '// manual verification — no dedicated script')
    key = hashlib.md5((fname + '|' + code).encode()).hexdigest()[:10]
    cells.append({'sheet': SHEET[owner], 'tcid': f'TC-{i:03d}', 'key': key})
    renders[key] = {'key': key, 'fname': fname, 'code': code}

json.dump({'cells': cells, 'renders': list(renders.values())},
          open('code_manifest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('cells:', len(cells), 'unique images:', len(renders))
