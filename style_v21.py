# style pass v9b - images row / title banner / sub-header / column headers
import openpyxl, re, json, os
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.drawing.image import Image as XLImage
from openpyxl.utils import get_column_letter

SRC='SALLA-TESTCASES-v10-raw.xlsx'; DST='SALLA-TESTCASES-v21.xlsx'
wb=openpyxl.load_workbook(SRC)

BLUE=PatternFill('solid',fgColor='FF4472C4')
YEL=PatternFill('solid',fgColor='FFFFC000')
DARK=PatternFill('solid',fgColor='FF1F3864')
IMGROW=PatternFill('solid',fgColor='FF0B0E14')
WHITE=Font(bold=True,color='FFFFFFFF',size=11)
YELF=Font(bold=True,color='FF000000',size=11)
CTR=Alignment(horizontal='center',vertical='center',wrap_text=False)
WRAP=Alignment(vertical='top',wrap_text=True)
NOWRAP=Alignment(vertical='top',wrap_text=False)
thin=Side(style='thin',color='FFBFBFBF')
BORDER=Border(left=thin,right=thin,top=thin,bottom=thin)

ORDER=[('hdr_imgs/img1.png',112,84),('hdr_imgs/img2.png',118,140),('hdr_imgs/img0.png',155,62)]

def parse_cell(x):
    col=''.join(ch for ch in x if ch.isalpha()); row=int(''.join(ch for ch in x if ch.isdigit()))
    n=0
    for ch in col: n=n*26+ord(ch)-64
    return n,row

def add_images(ws,positions):
    for (p,w,h),col in zip(ORDER,positions):
        im=XLImage(p); im.width=w; im.height=h
        im.anchor=f'{get_column_letter(col+1)}1'
        ws.add_image(im)

# per-sheet layout plan: (extra_top_rows, title_text, sub_text, has_col_headers)
PLAN={
 'Summary':      (1,'Bugs Bunny Team — Engagement Summary — SRT-2026-001',None,False),
 'Test Cases':   (1,None,None,True),
 'Mostafa':      (1,None,'Test Cases',True),
 'Shorouk':      (1,None,'Test Cases',True),
 'Farouk':       (1,None,'Test Cases',True),
 'Amr':          (1,None,'Test Cases',True),
 'Zahran':       (1,None,'Test Cases',True),
 'Exploit Code': (3,'Bugs Bunny Team — Exploit Code Registry — SRT-2026-001','Exploit Code',True),
 'Findings Map': (3,'Bugs Bunny Team — Findings Map — SRT-2026-001','Findings Map',True),
}

for ws in wb.worksheets:
    t=ws.title; ncols=ws.max_column
    widths=([9,15,10,42,38,58,34,44,44,10,10,10,9,26,22,118,32,32] if ncols>=16 else [9,15,10,42,38,58,34,44,44,10,10,10,9,26]) if ncols>=14 else ([10,45,10,58,60,30] if ncols==6 else [32,16,12,45])
    for i,w in enumerate(widths,1):
        ws.column_dimensions[get_column_letter(i)].width=w

    extra,title,sub,has_hdr=PLAN[t]
    # save merges, insert rows, restore merges shifted down
    merges=[str(m) for m in ws.merged_cells.ranges]
    for m in list(ws.merged_cells.ranges): ws.unmerge_cells(str(m))
    ws.insert_rows(1,extra)
    for m in merges:
        a,b=m.split(':'); c1,r1=parse_cell(a); c2,r2=parse_cell(b)
        ws.merge_cells(start_row=r1+extra,start_column=c1,end_row=r2+extra,end_column=c2)

    # row1 images band
    ws.row_dimensions[1].height=150
    for c in range(1,ncols+1): ws.cell(1,c).fill=IMGROW
    pos=[0,6,11] if ncols>=14 else ([0,2,5] if ncols==6 else [0,1,3])
    add_images(ws,pos)

    r=2
    if title: ws.cell(r,1).value=title
    ws.row_dimensions[r].height=34
    for c in range(1,ncols+1):
        cell=ws.cell(r,c); cell.fill=DARK
        cell.font=Font(bold=True,color='FFFFFFFF',size=13)
        cell.alignment=Alignment(horizontal='center',vertical='center')
    r+=1
    if sub:
        ws.cell(r,1).value=sub
        ws.row_dimensions[r].height=26
        for c in range(1,ncols+1):
            cell=ws.cell(r,c); cell.fill=YEL; cell.font=YELF; cell.alignment=CTR
        r+=1
    hdr_row=r if has_hdr else None

    if has_hdr:
        ws.row_dimensions[hdr_row].height=28
        for c in range(1,ncols+1):
            cell=ws.cell(hdr_row,c); cell.fill=BLUE; cell.font=WHITE; cell.alignment=CTR; cell.border=BORDER
        first_data=hdr_row+1
    else:
        first_data=2+extra  # summary: everything after banner row2
        # restyle summary data rows lightly
    wrapcols={6,7,8,9} if ncols>=14 else set()
    start=first_data if has_hdr else 3
    for row in ws.iter_rows(min_row=start):
        for cell in row:
            if cell.value is None: continue
            cell.border=BORDER
            cell.alignment=WRAP if cell.column in wrapcols else NOWRAP
    if has_hdr: ws.freeze_panes=f'A{hdr_row+1}'

    # embed editor screenshots in script code column (member tabs only)
    if t in ('Mostafa','Shorouk','Farouk','Amr','Zahran'):
        man=json.load(open('code_manifest.json',encoding='utf-8'))
        keymap={(c['sheet'],c['tcid']):c['key'] for c in man['cells']}
        from PIL import Image as PI
        for row in ws.iter_rows(min_row=hdr_row+1):
            tc=ws.cell(row[0].row,1).value
            if not tc or not str(tc).startswith('TC-'): continue
            key=keymap.get((t,tc))
            if not key: continue
            png=f'code_imgs/{key}.png'
            if not os.path.exists(png): continue
            ws.cell(row[0].row,16).value=None
            iw,ih=PI.open(png).size
            im=XLImage(png); im.width=740; im.height=int(740*ih/iw)
            im.anchor=f'P{row[0].row}'
            ws.add_image(im)
            ws.row_dimensions[row[0].row].height=max(ws.row_dimensions[row[0].row].height or 15, im.height*0.75)

    # embed poc editor screenshots on exploit/findings tabs
    if t in ('Exploit Code','Findings Map'):
        from PIL import Image as PI
        ws.cell(hdr_row,7).value='poc shot'
        hc=ws.cell(hdr_row,7); hc.fill=BLUE; hc.font=WHITE; hc.alignment=CTR; hc.border=BORDER
        ws.column_dimensions['G'].width=115
        for row in ws.iter_rows(min_row=hdr_row+1):
            pid=ws.cell(row[0].row,1).value
            if not pid: continue
            png='poc_imgs/%s.png' % str(pid).lower()
            if not os.path.exists(png): continue
            iw,ih=PI.open(png).size
            im=XLImage(png); im.width=740; im.height=int(740*ih/iw)
            im.anchor='G%d' % row[0].row
            ws.add_image(im)
            ws.row_dimensions[row[0].row].height=max(ws.row_dimensions[row[0].row].height or 15, im.height*0.75)

    # embed app evidence screenshots in evidence column (col 14)
    PT_IMG={'pt-01':'09-user-auth-bypass-no-otp.png','pt-02':'03-user-home-after-login.png',
     'pt-03':'04-user-balance-tampered.png','pt-04':'08-merchant-token-forgery-nile.png',
     'pt-05':'07-merchant-db-tampered.png','pt-06':'05-merchant-login.png',
     'pt-07':'04-user-balance-tampered.png','pt-08':'07-merchant-db-tampered.png',
     'pt-09':'08-merchant-token-forgery-nile.png','pt-10':'06-merchant-products-nakheel.png',
     'pt-11':'05-merchant-login.png','pt-12':'07-merchant-db-tampered.png',
     'pt-13':'01-user-login.png','pt-14':'04-user-balance-tampered.png',
     'pt-15':'02-user-otp-page.png','pt-16':'03-user-home-after-login.png',
     'pt-17':'01-user-login.png',
     'pt-db1':'19-user-otp-wrong-attempt.png','pt-db2':'09-user-auth-bypass-no-otp.png',
     'pt-db3':'12-user-orders.png','pt-db4':'08-merchant-token-forgery-nile.png',
     'pt-db5':'05-merchant-login.png','pt-db6':'26-merchant-account.png',
     'pt-db7':'25-merchant-history-detail.png','pt-db8':'20-merchant-forgot.png',
     'pt-db9':'27-merchant-changepw.png','pt-db10':'24-merchant-history.png',
     'pt-db11':'21-merchant-dashboard.png','pt-db12':'22-merchant-scan-qr.png',
     'pt-db13':'25-merchant-history-detail.png','pt-db14':'20-merchant-forgot.png',
     'pt-db15':'08-merchant-token-forgery-nile.png','pt-db16':'19-user-otp-wrong-attempt.png',
     'pt-db17':'27-merchant-changepw.png','pt-db18':'19-user-otp-wrong-attempt.png',
     'pt-db19':'25-merchant-history-detail.png','pt-db20':'26-merchant-account.png',
     'pt-db21':'21-merchant-dashboard.png','pt-db22':'23-merchant-redeem-confirm.png',
     'pt-db23':'20-merchant-forgot.png','pt-db24':'21-merchant-dashboard.png'}
    AFTER_PT={'pt-01':'09-user-auth-bypass-no-otp.png','pt-02':'09-user-auth-bypass-no-otp.png',
     'pt-03':'30-after-balance-forge.png','pt-04':'36-after-ato-nile.png',
     'pt-05':'37-after-db-tamper-price.png','pt-06':'21-merchant-dashboard.png',
     'pt-07':'31-after-neg-qty-coupon.png','pt-08':'38-after-redemption-replay.png',
     'pt-09':'33-after-pii-profile.png','pt-10':'32-after-idor-order.png',
     'pt-11':'24-merchant-history.png','pt-12':'38-after-redemption-replay.png',
     'pt-13':'01-user-login.png','pt-14':'31-after-neg-qty-coupon.png',
     'pt-15':'35-after-otp-brute.png','pt-16':'33-after-pii-profile.png',
     'pt-17':'39-after-weak-pw.png'}
    AFTER_MOD={'authentication':'35-after-otp-brute.png','session & token':'09-user-auth-bypass-no-otp.png',
     'client state':'30-after-balance-forge.png','pii / privacy':'33-after-pii-profile.png',
     'media / supply chain':'01-user-login.png','injection':'31-after-neg-qty-coupon.png',
     'crypto & secrets':'37-after-db-tamper-price.png','config / headers':'01-user-login.png',
     'idor / bola':'32-after-idor-order.png','database / api':'38-after-redemption-replay.png',
     'wallet & payments':'30-after-balance-forge.png','business logic':'31-after-neg-qty-coupon.png',
     'merchant app':'36-after-ato-nile.png','rate limit / dos':'35-after-otp-brute.png',
     'logging / monitoring':'24-merchant-history.png'}
    MOD_IMG={'authentication':'02-user-otp-page.png','session & token':'09-user-auth-bypass-no-otp.png',
     'client state':'04-user-balance-tampered.png','pii / privacy':'16-user-account.png',
     'media / supply chain':'01-user-login.png','injection':'14-user-cart-add.png',
     'crypto & secrets':'21-merchant-dashboard.png','config / headers':'01-user-login.png',
     'idor / bola':'12-user-orders.png','database / api':'25-merchant-history-detail.png',
     'wallet & payments':'10-user-wallet-card.png','business logic':'14-user-cart-add.png',
     'merchant app':'21-merchant-dashboard.png','rate limit / dos':'19-user-otp-wrong-attempt.png',
     'logging / monitoring':'24-merchant-history.png'}
    if has_hdr and t in ('Test Cases','Mostafa','Shorouk','Farouk','Amr','Zahran'):
        from PIL import Image as PI
        ws.column_dimensions['N'].width=34
        for row in ws.iter_rows(min_row=hdr_row+1):
            f=ws.cell(row[0].row,12).value
            mod=ws.cell(row[0].row,2).value
            res=ws.cell(row[0].row,10).value
            pick=None
            if str(res).upper()=='VULNERABLE':
                if f and str(f).lower().startswith('pt-'):
                    pick=AFTER_PT.get(str(f).lower())
                if not pick:
                    pick=AFTER_MOD.get(str(mod).lower())
            if not pick and f and str(f).lower().startswith('pt-'):
                pick=PT_IMG.get(str(f).lower())
            if not pick:
                pick=MOD_IMG.get(str(mod).lower(),'03-user-home-after-login.png')
            png='evidence/'+pick
            if not os.path.exists(png): continue
            iw,ih=PI.open(png).size
            ws.cell(row[0].row,14).value=None
            im=XLImage(png); im.width=170; im.height=int(170*ih/iw)
            im.anchor='N%d' % row[0].row
            ws.add_image(im)
            ws.row_dimensions[row[0].row].height=max(ws.row_dimensions[row[0].row].height or 15, im.height*0.75)

    # before/after shot columns for every finding
    BEFORE_PT={'pt-01':'01-user-login.png','pt-02':'02-user-otp-page.png','pt-03':'10-user-wallet-card.png',
     'pt-04':'05-merchant-login.png','pt-05':'06-merchant-products-nakheel.png','pt-06':'05-merchant-login.png',
     'pt-07':'14-user-cart-add.png','pt-08':'24-merchant-history.png','pt-09':'16-user-account.png',
     'pt-10':'12-user-orders.png','pt-11':'26-merchant-account.png','pt-12':'24-merchant-history.png',
     'pt-13':'01-user-login.png','pt-14':'15-user-qr-redemption.png','pt-15':'02-user-otp-page.png',
     'pt-16':'16-user-account.png','pt-17':'26-merchant-account.png'}
    BEFORE_MOD={'authentication':'01-user-login.png','session & token':'02-user-otp-page.png',
     'client state':'10-user-wallet-card.png','pii / privacy':'16-user-account.png',
     'media / supply chain':'01-user-login.png','injection':'14-user-cart-add.png',
     'crypto & secrets':'21-merchant-dashboard.png','config / headers':'01-user-login.png',
     'idor / bola':'12-user-orders.png','database / api':'21-merchant-dashboard.png',
     'wallet & payments':'10-user-wallet-card.png','business logic':'14-user-cart-add.png',
     'merchant app':'21-merchant-dashboard.png','rate limit / dos':'02-user-otp-page.png',
     'logging / monitoring':'24-merchant-history.png'}
    AFTER_PT.update({('pt-db%d'%i):'evidence/api/pt-db%d-after.png'%i for i in range(1,25)})
    BEFORE_PT.update({('pt-db%d'%i):'evidence/api/pt-db%d-before.png'%i for i in range(1,25)})
    if has_hdr and t in ('Test Cases','Mostafa','Shorouk','Farouk','Amr','Zahran'):
        from PIL import Image as PI
        members = t != 'Test Cases'
        bc, ac = (17,18) if members else (15,16)
        cl = get_column_letter
        for cc,txt in ((bc,'before shot'),(ac,'after shot')):
            hc=ws.cell(hdr_row,cc); hc.value=txt; hc.fill=BLUE; hc.font=WHITE; hc.alignment=CTR; hc.border=BORDER
            ws.column_dimensions[cl(cc)].width=32
        for row in ws.iter_rows(min_row=hdr_row+1):
            r=row[0].row
            f=ws.cell(r,12).value; mod=ws.cell(r,2).value; res=ws.cell(r,10).value
            fs=str(f).lower() if f else ''
            # before
            bp=None
            if fs.startswith('pt-db'): bp='evidence/api/'+fs+'-before.png'
            elif fs.startswith('pt-'): bp='evidence/'+BEFORE_PT.get(fs,'01-user-login.png')
            else: bp='evidence/'+BEFORE_MOD.get(str(mod).lower(),'03-user-home-after-login.png')
            if os.path.exists(bp):
                iw,ih=PI.open(bp).size
                im=XLImage(bp); im.width=170; im.height=int(170*ih/iw)
                im.anchor='%s%d'%(cl(bc),r); ws.add_image(im)
                ws.row_dimensions[r].height=max(ws.row_dimensions[r].height or 15, im.height*0.75)
            # after — only for vulnerable / findings
            if str(res).upper()=='VULNERABLE' or fs.startswith('pt-'):
                ap=None
                if fs.startswith('pt-db'): ap='evidence/api/'+fs+'-after.png'
                elif fs.startswith('pt-'): ap='evidence/'+AFTER_PT.get(fs,'')
                else: ap='evidence/'+AFTER_MOD.get(str(mod).lower(),'')
                if ap and os.path.exists(ap):
                    iw,ih=PI.open(ap).size
                    im=XLImage(ap); im.width=170; im.height=int(170*ih/iw)
                    im.anchor='%s%d'%(cl(ac),r); ws.add_image(im)
                    ws.row_dimensions[r].height=max(ws.row_dimensions[r].height or 15, im.height*0.75)

# final pass: all english lowercase, no capitals anywhere
for ws in wb.worksheets:
    for row in ws.iter_rows():
        for cell in row:
            if isinstance(cell.value,str):
                cell.value=cell.value.lower()

wb.save(DST)
print('saved',DST)
