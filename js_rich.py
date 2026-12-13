# dark-editor rich text for js code cells (vs-code dark+ style)
import re
from openpyxl.cell.rich_text import CellRichText, TextBlock
from openpyxl.cell.text import InlineFont

def js_rich(code, fname=None):
    F = lambda c, b=False: InlineFont(rFont='Consolas', sz=9, color=c, b=b)
    BASE, CM, KW, ST, NM, LN = F('FFD4D4D4'), F('FF6A9955'), F('FFC586C0'), F('FFCE9178'), F('FFB5CEA8'), F('FF858585')
    TAB, TABX = F('FF9CDCFE', b=True), F('FF569CD6', b=True)
    tok = re.compile(r"(//.*$)|('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\")|\b(const|let|var|await|async|for|if|else|return|function|new|of|in|try|catch)\b|(\b\d+\b)")
    rt = CellRichText()

    # fake editor tab bar on top
    if fname:
        rt.append(TextBlock(TABX, ' '))
        rt.append(TextBlock(TAB, fname))
        rt.append(TextBlock(TABX, '  ×'))
        rt.append(TextBlock(BASE, '\n' + '─' * 40 + '\n'))

    lines = code.split('\n')
    for idx, raw in enumerate(lines):
        if idx or fname:
            rt.append(TextBlock(BASE, '\n'))
        rt.append(TextBlock(LN, '%3d | ' % (idx + 1)))

        # indent guides like a real editor
        stripped = raw.lstrip(' ')
        ind = len(raw) - len(stripped)
        guides = '│ ' * (ind // 2) + ' ' * (ind % 2)
        if guides.strip():
            rt.append(TextBlock(F('FF3A3A3A'), guides))
        ln = stripped

        if ln.strip().startswith('//'):
            rt.append(TextBlock(CM, ln))
            continue
        pos = 0
        for m in tok.finditer(ln):
            if m.start() > pos:
                rt.append(TextBlock(BASE, ln[pos:m.start()]))
            g = m.group(0)
            f = CM if m.group(1) else ST if m.group(2) else KW if m.group(3) else NM
            rt.append(TextBlock(f, g))
            pos = m.end()
        if pos < len(ln):
            rt.append(TextBlock(BASE, ln[pos:]))
    return rt
