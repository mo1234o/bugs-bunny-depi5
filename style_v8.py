# style pass v8 - reference header design from Project_team_info_Group1.xlsx
import openpyxl, io, os
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.drawing.image import Image as XLImage
from PIL import Image as PILImage

SRC='SALLA-TESTCASES-v7.xlsx'; DST='SALLA-TESTCASES-v8.xlsx'
wb=openpyxl.load_workbook(SRC)

# load header images, normalize to ~46px height


BLUE=PatternFill('solid',fgColor='FF4472C4')
YEL=PatternFill('solid',fgColor='FFFFC000')
DARK=PatternFill('solid',fgColor='FF1F3864')
WHITE=Font(bold=True,color='FFFFFFFF',size=11)
YELF=Font(bold=True,color='FF000000',size=11)
CTR=Alignment(horizontal='center',vertical='center',wrap_text=False)
WRAP=Alignment(vertical='top',wrap_text=True)
NOWRAP=Alignment(vertical='top',wrap_text=False)
thin=Side(style='thin',color='FFBFBFBF')
BORDER=Border(left=thin,right=thin,top=thin,bottom=thin)

HDR_ROW={'Test Cases':2,'Mostafa':3,'Shorouk':3,'Farouk':3,'Amr':3,'Zahran':3,'Exploit Code':3,'Findings Map':3,'Summary':None}
BANNER={'Test Cases':1,'Mostafa':(1,2),'Shorouk':(1,2),'Amr':(1,2),'Zahran':(1,2),'Farouk':(1,2),'Summary':(1,),'Exploit Code':(1,2),'Findings Map':(1,2)}
W14=[9,15,10,42,38,58,34,44,44,10,10,10,9,26]
W6=[10,45,10,32,60,30]
W4=[32,16,12,45]

def place_images(ws,ncols):
    # fresh image instance per sheet (openpyxl dedupes shared media)
    positions=[0, max(1,ncols//2-3), max(2,ncols-4)]
    for i,col in enumerate(positions):
        p=f'hdr_imgs/img{i}.png'
        pil=PILImage.open(p); ar=pil.size[0]/pil.size[1]
        im=XLImage(p); im.height=46; im.width=int(46*ar)
        im.anchor=f'{openpyxl.utils.get_column_letter(col+1)}1'
        ws.add_image(im)

for ws in wb.worksheets:
    if ws.title in ('Exploit Code','Findings Map'):
        ws.insert_rows(1,2)
        ws.cell(1,1).value='Bugs Bunny Team — Security Findings Registry — SRT-2026-001'
        ws.cell(2,1).value=ws.title
        ws.freeze_panes='A4'
    ncols=ws.max_column
    # column widths
    if ncols>=14: widths=W14
    elif ncols==6: widths=W6
    else: widths=W4
    for i,w in enumerate(widths,1):
        ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width=w
    # banner styling
    if ws.title in BANNER:
        rows=BANNER[ws.title]
        rows=rows if isinstance(rows,tuple) else (rows,)
        for r in rows:
            ws.row_dimensions[r].height=30 if r==rows[-1] else 34
            for c in range(1,ncols+1):
                cell=ws.cell(r,c)
                if r==rows[0]:
                    cell.fill=DARK; cell.font=Font(bold=True,color='FFFFFFFF',size=13)
                    cell.alignment=Alignment(horizontal='center',vertical='center')
                else:
                    cell.fill=YEL; cell.font=YELF; cell.alignment=CTR
        place_images(ws,ncols)
    hr=HDR_ROW.get(ws.title)
    if hr is None: continue
    # header row
    ws.row_dimensions[hr].height=28
    for c in range(1,ncols+1):
        cell=ws.cell(hr,c)
        cell.fill=BLUE; cell.font=WHITE; cell.alignment=CTR; cell.border=BORDER
    # data cells: center single-line cols, wrap only long-text cols
    wrapcols={6,7,8,9} if ncols>=14 else set()
    for row in ws.iter_rows(min_row=hr+1):
        for cell in row:
            if cell.value is None: continue
            cell.border=BORDER
            cell.alignment=WRAP if cell.column in wrapcols else NOWRAP

wb.save(DST)
print('saved',DST)
