import pdfplumber,sys,re,json,glob,pypdf
def esc(s): return s.replace('&','&amp;').replace('<','&lt;')
def blocks(path):
    out=[]
    with pdfplumber.open(path) as pdf:
        for pn,pg in enumerate(pdf.pages,1):
            H=pg.height; cur=None; line=None; bl=[]
            items=[c for c in pg.chars if c['top']<H-50 and c['x0']>=0]
            thin=[r for r in pg.rects+pg.lines if abs(r['bottom']-r['top'])<1.6 and r['x1']-r['x0']<520]
            for c in items:
                mid=c['top']+(c['bottom']-c['top'])*.55; st=any(r['x0']-.5<=(c['x0']+c['x1'])/2<=r['x1']+.5 and abs((r['top']+r['bottom'])/2-mid)<c['size']*.17 for r in thin)
                b='Bold' in c['fontname']; i='Italic' in c['fontname']
                sz=round(c['size'],1); col=str(c.get('non_stroking_color'))
                base=c['bottom']
                if cur and abs(base-cur['base'])<2 and -5<c['x0']-cur['x1']<max(14,sz):
                    pass
                elif cur and sz==cur['sz'] and 0<base-cur['base']<sz*2.05 and c['x0']<cur['x1'] and abs(c['x0']-cur['x0'])<sz*.7+3:
                    if not cur['runs'][-1][0].endswith((' ','-')): cur['runs'].append([' ',b,i,st])
                    cur['lines']+=1
                else:
                    cur=dict(p=pn,x0=c['x0'],top=c['top'],sz=sz,col=col,lines=1,runs=[]); bl.append(cur)
                cur['base']=base; cur['x1']=c['x1']; cur['bot']=c['bottom']
                r=cur['runs']
                if r and r[-1][1:]==[b,i,st]: r[-1][0]+=c['text']
                else: r.append([c['text'],b,i,st])
            for im in pg.images:
                bl.append(dict(p=pn,img=1,x0=im['x0'],top=im['top'],bot=im['bottom'],w=im['width'],h=im['height']))
            out+=[b for b in bl if b.get('img') or ''.join(r[0] for r in b['runs']).strip()]
    return out
if __name__=='__main__':
    for f in sys.argv[1:]:
        bs=blocks(f); json.dump(bs,open(f.replace('.pdf','.json'),'w'),ensure_ascii=False)
        r=pypdf.PdfReader(f); o=[]
        def w(l,d):
            for x in l:
                if isinstance(x,list): w(x,d+1)
                else: o.append((d,x.title,r.get_destination_page_number(x)+1,round(float(x.top or 0))))
        w(r.outline,0)
        L=[]; doc=pdfplumber.open(f)
        for n,p in enumerate(r.pages,1):
            for a in (p.get('/Annots') or []):
                a=a.get_object(); u=a.get('/A',{}).get('/URI')
                
                if u:
                    x0,y0,x1,y1=[float(v) for v in a['/Rect']]; H=float(doc.pages[n-1].height)
                    t=''.join(c['text'] for c in doc.pages[n-1].chars if x0-1<=(c['x0']+c['x1'])/2<=x1+1 and H-y1-1<=(c['top']+c['bottom'])/2<=H-y0+1).strip()
                    if L and L[-1][0]==n and L[-1][2]==u: L[-1][3]+=' '+t
                    else: L.append([n,[x0,y0,x1,y1],str(u),t])
        json.dump(L,open(f.replace('.pdf','.links.json'),'w')); json.dump(o,open(f.replace('.pdf','.out.json'),'w'),ensure_ascii=False)
