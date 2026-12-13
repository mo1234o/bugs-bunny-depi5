# dark-editor rich text for js code cells (vs-code dark+ style)
import re
from openpyxl.cell.rich_text import CellRichText, TextBlock
from openpyxl.cell.text import InlineFont

def js_rich(code):
    F = lambda c: InlineFont(rFont='Consolas', sz=9, color=c)
    BASE, CM, KW, ST, NM, LN = F('FFD4D4D4'), F('FF6A9955'), F('FFC586C0'), F('FFCE9178'), F('FFB5CEA8'), F('FF858585')
    tok = re.compile(r"(//.*$)|('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\")|\b(const|let|var|await|async|for|if|else|return|function|new|of|in|try|catch)\b|(\b\d+\b)")
    rt = CellRichText()
    for idx, ln in enumerate(code.split('\n')):
        if idx:
            rt.append(TextBlock(BASE, '\n'))
        rt.append(TextBlock(LN, '%3d | ' % (idx + 1)))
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
