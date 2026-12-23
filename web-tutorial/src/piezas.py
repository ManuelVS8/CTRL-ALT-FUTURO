"""Piezas comunes para maquetar unidades. El texto siempre sale del bloque n de la página p del PDF."""
import base64,html,os,re
from PIL import Image
AQ=os.path.dirname(os.path.abspath(__file__))
class Piezas:
    def __init__(s,u,raw,rich,txt,ctx):
        s.u,s.rich,s.t,s.ctx=u,rich,txt,ctx; s.by={}
        for b in raw: s.by.setdefault(b['p'],[]).append(b)
    def T(s,p,n): return s.t(s.by[p][n-1])
    def R(s,p,n,bold=True): return s.rich(s.by[p][n-1],bold)
    def P(s,p,*ns,c=''): return ''.join(f'<p{f" class={chr(34)}{c}{chr(34)}" if c else ""}>{s.R(p,n)}</p>' for n in ns)
    def J(s,*pn): return ' '.join(s.R(p,n) for p,n in pn)          # une un párrafo partido entre líneas o páginas
    def H(s,p,n,l=''): return f'<h3>{s.R(p,n,False)}{f"<small>{l}</small>" if l else ""}</h3>'
    def clave(s,*x,t=''): return f'<div class="clave">{f"<h4>{t}</h4>" if t else ""}{"".join(x)}</div>'
    def dl(s,xs): return '<dl class="defs">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in xs)+'</dl>'
    def ol(s,*its): return '<ol class="pp">'+''.join(f'<li>{re.sub(r"^[0-9]+[.] ","",i)}</li>' for i in its)+'</ol>'
    def ul(s,*its,c='pu'): return f'<ul class="{c}">'+''.join(f'<li>{i}</li>' for i in its)+'</ul>'
    def a(s,h,t,u):
        assert h.count(t)==1,(t,h[-200:]); ext='' if u.startswith('#') else ' target="_blank" rel="noopener"'
        return h.replace(t,f'<a href="{html.escape(u)}"{ext}>{t}</a>')
    def img(s,n,alt,cap,c=''):
        f=f'{AQ}/img/{s.u}-{n}.webp'; w,h=Image.open(f).size; d=base64.b64encode(open(f,'rb').read()).decode()
        return f'<figure class="{c}"><img src="data:image/webp;base64,{d}" alt="{html.escape(alt)}" width="{w}" height="{h}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
    def sda(s,sec,p,n,curso,*q,im=''):
        return s.ctx.reg(sec,'sda',f'{s.T(p,n)} ({curso})',f'<article class="sda" id="@ID">{im}<p class="amb">Situación de Aprendizaje relacionada, {curso}</p><h4>{s.R(p,n,False)}</h4>{"".join(q)}</article>')
    def aula(s,sec,paras,preg):
        t=re.sub('<.*?>','',preg); k=t.index(':')+1
        return f'<div class="clave"><h4>En el aula de Primaria</h4>{"".join(f"<p>{x}</p>" for x in paras)}'+s.ctx.reg(sec,'pregunta',re.sub(r'^(¿?)(.)',lambda m:m[1]+m[2].upper(),html.unescape(t[k:].strip())),f'<p id="@ID">{preg}</p>')+'</div>'
    def acti(s,sec,t,h): return s.ctx.reg(sec,'acti',t,f'<div id="@ID"></div>')+h
    def web(s,b,u): return f'<li><h4>{s.rich(b[0],False)}</h4><p class="cita">{s.rich(b[1])}</p><p><a href="{html.escape(u)}" target="_blank" rel="noopener">{s.rich(b[2],False)}</a></p></li>'
