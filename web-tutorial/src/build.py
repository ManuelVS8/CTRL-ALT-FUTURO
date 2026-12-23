"""Genera ctrl-alt-futuro.html (un solo archivo) a partir de los datos extraídos de los PDF.
Uso: python3 src/build.py   (antes: python3 src/extraer.py *.pdf, con los .json en datos/)
Una unidad pasa de «volcado» a «maquetado» cuando existe src/unidades/<id>.py con una función secciones(ctx)."""
import json,re,glob,os,html,base64,collections,importlib.util
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D=R+'/datos/'
MOD={1:'Pensamiento Computacional',2:'Programación',3:'Robótica e Impresión 3D',4:'Inteligencia Artificial'}
UNI={'m1u1':'Introducción al Pensamiento Computacional','m1u2':'Dimensiones del Pensamiento Computacional. Actividades desconectadas','m1u3':'Aplicación de actividades para el desarrollo de habilidades de Pensamiento Computacional',
'm2u1':'¿Por qué enseñar programación en Primaria?','m2u2':'Programar con bloques en Primaria','m2u3':'Consejos para trabajar la programación en el aula',
'm3u1':'Introducción a la robótica educativa y la impresión 3D en Primaria','m3u2':'Proyectos de robótica educativa e impresión 3D en Primaria','m3u3':'Modelado e impresión 3D en el aula',
'm4u1':'Trabajo docente con inteligencia artificial','m4u2':'Posibilidades de trabajo con inteligencia artificial en centros escolares de Andalucía'}
# avisos sobre defectos del propio PDF: se muestran en el apartado, no se corrige el texto
NOTAS={'m4u2-4.5':'En la página 88 del PDF, la última columna de la rúbrica («4. Sólido») sale cortada por el borde derecho: a algunas palabras les falta el final. Aquí se reproducen como están.',
'm3u2-5.2':'En la página 33 del PDF, la columna «Vinculación curricular» sale cortada por el borde derecho y los códigos de criterios y saberes están incompletos. Aquí se reproducen como están: compruébalos en la Orden de 30 de mayo de 2023 antes de usarlos en una programación.',
'm4u1-3.2.3':'El PDF publicado está incompleto en este apartado: conserva marcas «[PENDIENTE…]» donde debían ir la respuesta de Google Gemini y los tres cambios de la docente.'}
def runs(b): return b['runs']
def txt(b): return re.sub(r'\s+',' ',''.join(r[0] for r in runs(b))).strip()
def rich(b,bold=True):
    rs=[]
    for t,B,I,S in runs(b):
        k=(bool(B) and bold,bool(I),bool(S))
        if rs and (rs[-1][1]==k or not t.strip()): rs[-1][0]+=t
        else: rs.append([t,k])
    o=''
    for t,(B,I,S) in rs:
        a=len(t)-len(t.lstrip()); z=len(t.rstrip()); c=html.escape(t[a:z],False)
        if c:
            if S: c=f'<s>{c}</s>'
            if I: c=f'<em>{c}</em>'
            if B: c=f'<strong>{c}</strong>'
        o+=t[:a]+c+t[z:] if t.strip() else t
    return re.sub(r'\s+',' ',o).strip()
allb=lambda b: all(r[1] for r in runs(b) if r[0].strip())
# ---------- mayúsculas de rótulos: se recuperan las formas que usa el propio texto
raw={}; NP={}; forms=collections.defaultdict(collections.Counter)
for f in sorted(glob.glob(D+'Primaria_M?_U?.json')):
    u='m'+f[-9]+'u'+f[-6]; _a=json.load(open(f)); NP[u]=max(b['p'] for b in _a); raw[u]=[b for b in _a if not b.get('img')]
    for b in raw[u]:
        t=txt(b)
        if t.upper()==t: continue
        for m in re.finditer(r'[\w:]+',t):
            pre=t[:m.start()].rstrip()
            if pre and pre[-1] not in '.:¿¡«(—·?!”"→': forms[m.group().upper()][m.group()]+=1
def frase(t):
    if t.upper()!=t: return t
    def w(m):
        c=forms.get(m.group()); return c.most_common(1)[0][0] if c else m.group().lower()
    s=re.sub(r'[\w:]+',w,t); s=re.sub(r'^([¿¡«]*)(\w)',lambda m:m.group(1)+m.group(2).upper(),s)
    return s
# ---------- secciones
def corta(u):
    secs=[];cur=None
    for b in raw[u]:
        if b['p']<2: continue
        if b['sz']>=23:
            t=txt(b).replace('( ','(').replace(' )',')')
            if t=='Índice': cur=None; continue
            m=re.match(r'^(\d+(?:\.\d+)*)\. (.*)$',t); a=re.match(r'^Anexo (\d+)\. (.*)$',t)
            num,tit=(m.groups() if m else ('A'+a.group(1),a.group(2)))
            cur=dict(num=num,t=tit,p0=b['p'],b=[]); secs.append(cur); continue
        if cur is not None: cur['b'].append(b)
    ids=set()
    for i,s in enumerate(secs):
        s['id']=f"{u}-{s['num']}"
        k=ord('b')
        while s['id'] in ids: s['id']=f"{u}-{s['num']}{chr(k)}"; k+=1
        ids.add(s['id']); s['lv']=1 if s['num'][0]=='A' else s['num'].count('.')+1
        s['p1']=max(s['p0'],secs[i+1]['p0']-1) if i+1<len(secs) else NP[u]
        # el recuadro «Apartados que encontrarás» se sustituye por el índice navegable
        o=[];skip=False
        for b in s['b']:
            t=txt(b)
            if t.startswith('APARTADOS QUE ENCONTRAR'): skip=True; continue
            if skip and (re.match(r'^\d+(\.\d+)*$',t) or b['sz']>=13 or (b['sz'] in(11.0,10.3) and b['x0']>105 and b['x0']<120)): continue
            skip=False
            if re.match(r'^UNIDAD \d$',t): continue
            o.append(b)
        s['b']=o
    # la página de «Apartados» que precede a un subapartado pertenece al apartado padre
    return secs
class Ctx:
    def __init__(s): s.items=[]
    def reg(s,sec,kind,title,html_):
        a=f"b{sum(1 for i in s.items if i['s']==sec)+1}"; s.items.append(dict(s=sec,a=a,k=kind,t=title)); return html_.replace('<',f'<',1).replace('@ID',a)
ctx=Ctx()
def prompt(sec,title,body): return ctx.reg(sec,'prompt',title,f'<div class="prompt" id="@ID"><div class="bh"><h4>Prompt</h4><button class="cp" data-copy>Copiar prompt</button></div>{body}</div>')
def check(sec,title,its):
    lis=''.join(f'<li><label><input type="checkbox" data-i="{i}"><span>{t}</span></label></li>' for i,t in enumerate(its))
    return ctx.reg(sec,'lista',title,f'<div class="check" id="@ID" data-check><div class="bh"><h4>{html.escape(title)}</h4><button class="cp" data-copy>Copiar lista</button><button class="cp" data-clear>Desmarcar todo</button></div><ol>{lis}</ol></div>')
def tabla(sec,title,head,rows):
    h=''.join(f'<th scope="col">{c}</th>' for c in head)
    r=''.join('<tr>'+''.join((f'<th scope="row">{c}</th>' if i==0 else f'<td>{c}</td>') for i,c in enumerate(x))+'</tr>' for x in rows)
    return ctx.reg(sec,'falla' if title.startswith('Si algo falla') else 'tabla',re.sub('^Si algo falla: ','',title),f'<div class="tw{" ancha" if len(head)>3 else ""}" id="@ID" tabindex="0" role="region" aria-label="{html.escape(re.sub("<.*?>","",title))}"><table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>')
def auto(s):
    B=s['b'];o=[];i=0;last='';ntab=0
    white=lambda b:b['col']=='(1.0, 1.0, 1.0)'
    while i<len(B):
        b=B[i];t=txt(b);sz=b['sz'];bo=allb(b)
        if t in('→','↻','·') or t=='Fuente: imagen generada con IA': i+=1;continue
        # lista de verificación
        if t.startswith('MARCA'):
            tit=s['t']
            if o and o[-1].startswith('<h4>'): tit=re.sub('<.*?>','',o.pop())
            its=[];i+=1
            while i+1<len(B) and re.match(r'^\d+\.$',txt(B[i])): its.append(rich(B[i+1]));i+=2
            if len(its)<2: raise SystemExit(f"lista vacía en {s['id']}")
            o.append(check(s['id'],f"{tit}: {s['t']}" if tit!=s['t'] else tit,its));continue
        # tabla: fila de cabecera en blanco sobre oscuro
        if white(b) and bo and 9<sz<11.5:
            j=i;H=[]
            while j<len(B) and allb(B[j]) and B[j]['sz']==sz and B[j]['p']==b['p'] and abs(B[j]['top']-b['top'])<22 and (not H or B[j]['x0']>H[-1]['x0']+20): H.append(B[j]);j+=1
            xs=[h['x0'] for h in H];rows=[]
            col=lambda c:next((k for k,x in enumerate(xs) if abs(x-c['x0'])<4),None)
            if len(H)>=2:
                pc=9
                while j<len(B) and B[j]['sz']<=11 :
                    c=B[j];k=col(c)
                    if c['p']!=b['p'] and allb(c) and txt(c) in [txt(h) for h in H]: j+=1;continue
                    if k is None or (white(c) and k==0) or (k==0 and re.match(r'^\d+$',txt(c)) and (j+1>=len(B) or col(B[j+1])is None)): break
                    if k==0 and pc!=0 or k<pc: 
                        if k!=0: break
                        rows.append(['']*len(xs))
                    elif k==0 and pc==0 and rows and c['p']==B[j-1]['p'] and c['top']-B[j-1]['bot']>14: rows.append(['']*len(xs))
                    rows[-1][k]+=('<br>' if rows[-1][k] else '')+rich(c,k!=0);pc=k;j+=1
                ok=(len(rows)>=2 or len(rows)==1 and len(xs)>2 and all(rows[0])) and all(rows[-1]) and sum(1 for r in rows if all(r))>=len(rows)*.6
                if ok:
                    tt=f"{last}: {s['t']}" if last and last!=s['t'] else s['t']
                    o.append(tabla(s['id'],tt,[rich(h,False) for h in H],rows));i=j;continue
        if t.upper().endswith('PROMPT') and t.upper() in('PROMPT','EL PROMPT') and sz<9:
            j=i+1;body=[]
            while j<len(B) and B[j]['sz'] in(10.3,11.0) and not allb(B[j]) and len(body)<1: body.append(rich(B[j]));j+=1
            if j<len(B) and txt(B[j]).startswith('TEXTO DE PARTIDA'):
                body.append('<strong>'+frase(txt(B[j]))+'</strong>');j+=1
                while j<len(B) and B[j]['sz']==10.3 and not allb(B[j]): body.append(rich(B[j]));j+=1
            if body:
                o.append(prompt(s['id'],s['t'],'<div class="ptx">'+''.join(f'<p>{x}</p>' for x in body)+'</div>'));i=j;continue
        m=re.match(r'^(\d{1,2})\.?$',t)
        if m and i+1<len(B) and B[i+1]['p']==b['p'] and B[i+1]['x0']>b['x0'] and len(txt(B[i+1]))>12:
            o.append(f'<p class="num"><b>{m.group(1)}</b><span>{rich(B[i+1])}</span></p>');i+=2;continue
        m=re.match(r'^(\d)(?=[A-ZÁÉÍÓÚÑ¿¡«])(.{12,})$',t)
        if m: 
            r=json.loads(json.dumps(b)); r['runs'][0][0]=r['runs'][0][0].lstrip()[1:]
            o.append(f'<p class="num"><b>{m.group(1)}</b><span>{rich(r)}</span></p>');i+=1;continue
        x=rich(b,not(bo and sz>=12))
        if bo and sz>=15: o.append(f'<h3>{x}</h3>');last=re.sub('<.*?>','',x)
        elif bo and sz>=12.4: o.append(f'<h4>{x}</h4>');last=re.sub('<.*?>','',x)
        elif t.upper()==t and sz<=8.3 and re.search('[A-ZÁÉÍÓÚ]{3}',t): o.append(f'<p class="lb">{html.escape(frase(t),False)}</p>');last=frase(t)
        elif o and o[-1].startswith('<p>') and i and B[i-1]['p']<b['p'] and re.match(r'[a-záéíóúñ(]',t) and not re.search(r'[.:;?!»]</?\w*>?</p>$|[.:;?!»]</p>$',o[-1]): o[-1]=o[-1][:-4]+' '+x+'</p>'
        elif sz<=9 : o.append(f'<p class="sm">{x}</p>')
        else: o.append(f'<p>{x}</p>')
        i+=1
    if s['links']:
        seen={};[seen.setdefault(u,l or u) for u,l in s['links']]
        o.append('<h3>Enlaces de este apartado</h3><ul class="lk">'+''.join(f'<li><a href="{html.escape(u)}" target="_blank" rel="noopener">{html.escape(l)}</a></li>' for u,l in seen.items())+'</ul>')
    return ''.join(o)
SEC=[];UN=[]
for u in UNI:
    ss=corta(u);L=json.load(open(D+f'Primaria_{u[:2].upper()}_{u[2:].upper()}.links.json'))
    for s in ss: s['links']=[(l[2],l[3]) for l in L if s['p0']<=l[0]<=s['p1']]
    pf=R+f'/src/unidades/{u}.py'; hand={}
    if os.path.exists(pf):
        sp=importlib.util.spec_from_file_location(u,pf);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
        hand=m.secciones(raw[u],rich,txt,ctx,tabla,check,prompt)
    for s in ss:
        h=hand.get(s['id']); 
        if hand and h is None: raise SystemExit('falta '+s['id'])
        SEC.append(dict(id=s['id'],u=u,n=s['num'],t=s['t'],lv=s['lv'],p0=s['p0'],p1=s['p1'],h=h if h is not None else auto(s),r=0 if hand else 1,**({'nt':NOTAS[s['id']]} if s['id'] in NOTAS else {})))
        s['h']=SEC[-1]['h']
    UN.append(dict(id=u,m=int(u[1]),n=int(u[3]),t=UNI[u],r=0 if hand else 1))
    # control: ningún bloque de texto se pierde
    norm=lambda x:re.sub(r'\W+','',html.unescape(re.sub('<.*?>','',x))).lower()
    for s in ss:
        N=norm(s['h'])
        miss=[txt(b) for b in s['b'] if norm(txt(b)) and norm(re.sub(r'^\d+\. ','',txt(b))) not in N and not txt(b).startswith(('MARCA','Fuente: imagen'))]
        if miss: print('AVISO',s['id'],len(miss),[x[:60] for x in miss[:6]])
data=dict(mod=[dict(n=k,t=v) for k,v in MOD.items()],uni=UN,sec=SEC,it=ctx.items)
b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F=R+'/src/fuentes/'
ff=''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{st};font-display:swap;src:url(data:font/woff2;base64,{b64(F+f)}) format('woff2')}}" for n,f,st,w in[('Andada','andada-pro-latin-wght-normal.woff2','normal','400 840'),('Atkinson','atkinson-hyperlegible-next-latin-wght-normal.woff2','normal','200 800'),('Atkinson','atkinson-hyperlegible-next-latin-wght-italic.woff2','italic','200 800')])
rd=lambda p:open(R+'/src/'+p).read()
page=rd('plantilla.html').replace('/*FUENTES*/',ff).replace('/*CSS*/',rd('estilo.css')).replace('/*JS*/',rd('app.js')).replace('"DATOS"',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
open(R+'/ctrl-alt-futuro.html','w').write(page)
c=collections.Counter(i['k'] for i in ctx.items)
print(len(SEC),'apartados',dict(c),round(len(page.encode())/1e6,2),'MB')
json.dump(data,open('/tmp/w/data.json','w'),ensure_ascii=False)
