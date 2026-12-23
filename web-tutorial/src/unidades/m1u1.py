"""M1 U1 maquetada a mano. P(pág,n) toma el bloque n de esa página del PDF: el texto nunca se reescribe."""
import base64,os
I=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/img/m1u1-'
def secciones(raw,rich,txt,ctx,tabla,check,prompt):
    by={}
    for b in raw: by.setdefault(b['p'],[]).append(b)
    R=lambda p,n,bold=True: rich(by[p][n-1],bold)
    P=lambda p,n,c='': f'<p{" class="+c if c else ""}>{R(p,n)}</p>'
    H=lambda p,n,l='': f'<h3>{R(p,n,False)}{f"<small>{l}</small>" if l else ""}</h3>'
    clave=lambda *x,t='': f'<div class="clave">{f"<h4>{t}</h4>" if t else ""}{"".join(x)}</div>'
    def img(n,alt,cap,w,h,c=''):
        d=base64.b64encode(open(I+n+'.webp','rb').read()).decode()
        return f'<figure class="{c}"><img src="data:image/webp;base64,{d}" alt="{alt}" width="{w}" height="{h}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
    dl=lambda xs,c='defs': f'<dl class="{c}">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in xs)+'</dl>'
    link=lambda t,u: f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
    IA='Fuente: imagen generada con IA'
    S={}; k='m1u1-'
    S[k+'1']=P(3,4,'intro')+P(3,5)
    S[k+'1.1']=P(5,3)+'<h3>Dos grandes pioneros</h3>'+f'<div class="pers">{img("papert","Seymour Papert",R(6,4),299,169)}<div><h4>{R(6,2,False)}</h4>{P(6,3)}</div></div><div class="pers">{img("wing","Jeannette Wing",R(7,1),943,530)}<div><h4>{R(6,5,False)}</h4>{P(6,6)}</div></div>'
    venn=[('Solo razonamiento matemático','Conteo, Aritmética, Álgebra, Geometría, Cálculo, Teoría de conjuntos, Topología'),('En común','Resolución de problemas, Modelización, Análisis e interpretación de datos, Estadística y probabilidad'),('Solo pensamiento computacional','Simulación, Minería de datos, Redes, Colección de datos automática, Juegos, Razonamiento algorítmico, Robótica, Programación')]
    S[k+'1.2']=P(8,3)+clave(P(8,4))+img('venn','Diagrama de Venn; su contenido está transcrito debajo',R(8,5)+' '+R(8,6),1000,644,'esq')+dl(venn)+P(9,1)
    conc=[(R(11,i,False),R(11,i+1)) for i in range(3,16,2)]
    S[k+'1.3']=(P(10,3)+P(10,4)+clave(P(10,5))+P(10,6)+H(10,8,'Dimensión 1')+P(10,9)+tabla(k+'1.3','Conceptos computacionales',['Concepto','Descripción'],conc)+clave(P(11,17))
      +H(11,19,'Dimensión 2')+P(11,20)+dl([(R(12,i,False),R(12,i+1)) for i in(2,4,6,8)])+P(12,10)
      +H(12,12,'Dimensión 3')+P(12,13)+dl([(R(12,14,False),R(12,15)),(R(12,16,False),R(12,17)),(R(13,1,False),R(13,2))])+P(13,3))
    def norma(sec,t,p,*q):
        return ctx.reg(sec,'norma',t,'<div class="norma" id="@ID"><h3>Normativa</h3>'+''.join(f'<section><p class="amb">{a}</p><h4>{R(p,x,False)}</h4>{P(p,y)}</section>' for a,x,y in q)+'</div>')
    S[k+'1.4']=P(14,3)+norma(k+'1.4','Pensamiento computacional en las leyes educativas',14,('Ámbito estatal',6,7),('Andalucía',9,10))+clave(P(14,11))
    S[k+'2']=P(15,4,'intro')+P(15,5)+f'<div class="duo"><div><p class="amb">Los cimientos</p><h4>{R(15,7,False)}</h4>{P(15,8)}</div><div><p class="amb">El método</p><h4>{R(15,10,False)}</h4>{P(15,11)}</div></div>'+clave(P(15,12))
    pasos=ctx.reg(k+'2.1','pasos','Resolver un problema: comprender, planificar, ejecutar, evaluar','<ol class="pasos" id="@ID">'+''.join(f'<li>{R(17,n,False)}</li>' for n in(6,9,12,15))+'</ol>')
    S[k+'2.1']=P(17,3)+P(17,4)+pasos+P(17,16)+f'<blockquote><p>{R(17,17)}</p><footer>{R(17,18)}</footer></blockquote>'+P(17,19)+'<h3>Aportaciones del reconocimiento de patrones</h3>'+dl([(R(18,i,False),R(18,i+1)) for i in(2,4,6)])
    S[k+'3']=P(19,4,'intro')
    rows=[[R(21,i,False),R(21,i+1),R(21,i+2)] for i in(4,7,10,13)]
    pct='https://www.juntadeandalucia.es/educacion/eaprendizaje/impulsocd/pct-codigo-escuela-4-0/'
    import json
    L=json.load(open(os.path.dirname(os.path.dirname(I))+'/../datos/Primaria_M1_U1.links.json')); U=[l[2] for l in L]
    fin=P(21,16); mk='página del PCT Código Escuela 4.0'; assert mk in fin; fin=fin.replace(mk,link(mk,U[0]))
    S[k+'3.1']=P(20,3)+norma(k+'3.1','Pensamiento computacional en el currículo andaluz',20,('Ámbito estatal',6,7),('Andalucía',9,10))+clave(P(20,11))+'<h3>Concreción por ciclos</h3>'+P(20,12)+tabla(k+'3.1','Concreción curricular por ciclos: Matemáticas y Conocimiento del Medio',[R(21,1,False),R(21,2,False),R(21,3,False)],rows).replace('class="tw"','class="tw ancha"')+fin+clave(P(22,2),t='Idea de cierre')
    def sda(p,im,alt,w,h,curso,*q):
        return ctx.reg(k+'3.2','sda',txt(by[p][2])+' ('+curso+')',f'<article class="sda" id="@ID">{img(im,alt,IA,w,h)}<p class="amb">Situación de Aprendizaje, {curso}</p><h4>{R(p,3,False)}</h4>{"".join(P(p,x) for x in q)}</article>')
    S[k+'3.2']=(P(23,3)+'<h3>Progresión a lo largo de la etapa</h3>'+dl([('Primer ciclo, 1.º y 2.º',R(23,6,False)),('Segundo ciclo, 3.º y 4.º',R(23,8,False)),('Tercer ciclo, 5.º y 6.º',R(23,10,False))])
      +H(23,12,'Primer ciclo, 1.º y 2.º de Primaria')+P(23,13)+P(23,14)+sda(24,'partitura','Grupo de niños y niñas tocando instrumentos de percusión en el aula',1000,541,'2.º curso',4)+P(24,5)+P(24,6)+sda(25,'laberinto','Tarjetas de instrucciones: avanzar, giro, saltar y stop',1000,554,'1.º curso',4)
      +H(25,6,'Segundo ciclo, 3.º y 4.º de Primaria')+P(25,7)+P(25,8)+sda(26,'patron','Dos alumnos ante una pizarra con series de colores, flechas y números',1000,580,'3.er curso',4)+P(26,5)+P(26,6)+sda(27,'huella','Tres niños montando con cajas y flechas un proceso: inicio, reciclar papel, apagar luces y cuidar el planeta',1000,560,'3.er curso',4)
      +H(27,6,'Tercer ciclo, 5.º y 6.º de Primaria')+P(27,7)+sda(28,'mosaicos','Manos de un niño escribiendo instrucciones con flechas en un cuaderno, rodeado de lápices de colores',1000,561,'6.º curso',4,5,6))
    pg=lambda i:by[30][i-1] if i<=18 else by[31][i-19]
    def rec(i,u): return f'<li><h4>{rich(pg(i),False)}</h4><p>{rich(pg(i+1))}</p><p class="cita">{rich(pg(i+2))}</p><p>{link(rich(pg(i+3),False),u)}</p></li>'
    S[k+'3.3']=P(29,3)+ctx.reg(k+'3.3','recurso','Cinco webs y documentos de referencia','<ul class="recs" id="@ID">'+''.join(rec(i,U[j+1]) for j,i in enumerate((2,6,10,14,18)))+'</ul>')
    S[k+'4']='<ul class="refs">'+''.join(f'<li>{rich(b)}</li>' for b in by[33][1:]+by[34])+'</ul>'
    return S
