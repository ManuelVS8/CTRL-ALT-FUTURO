import sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from piezas import Piezas
def secciones(raw,rich,txt,ctx,tabla,check,prompt):
    z=Piezas('m1u3',raw,rich,txt,ctx); P,R,H,J,T=z.P,z.R,z.H,z.J,z.T
    S={}; k='m1u3-'; s=k+'1'; h4=lambda t:f'<h4>{t}</h4>'; V=['']*6
    r=lambda p,ns:[R(p,n,False) for n in ns]
    def act(p,ciclo,curso,pasos,fichas,ejemplo,mal,vin):
        t=T(p,3); d=''.join(f'<div><dt>{R(p,i,False)}</dt><dd>{R(p,i+1)}</dd></div>' for i in(7,9,11,13))
        return (H(p,1,ciclo)+z.acti(s,f'{t} ({curso})',f'<p class="amb">Actividad desarrollada, {curso}</p><h4>{R(p,3,False)}</h4>')+P(p,4)+f'<dl class="defs">{d}</dl>'
          +h4('Consigna para leer en voz alta')+f'<blockquote><p>{R(p,16)}</p></blockquote>'+h4('Pasos del alumnado')+z.ol(*[z.paso(*x) for x in pasos])
          +fichas+h4('Ejemplo resuelto')+ejemplo+h4('Si no sale')+ctx.reg(s,'falla',t,f'<div class="clave" id="@ID">{mal}</div>')+h4('Vinculación curricular')+P(*vin))
    a1=act(5,'1.º y 2.º','1.º curso',[[(5,i)] for i in range(18,23)]+[[(6,1)]],
      z.ficha(s,'Ficha de descifrado',f'<p><strong>{R(6,3,False)}:</strong> {R(6,4,False)}</p>'+z.tab([[R(6,5,False)]+r(6,range(6,12)),[R(6,12,False)]+V],c='hue')+z.tab([[R(6,13,False)]+V],c='hue fuera')),
      f'<p><strong>{R(6,15,False)}</strong><br>{R(6,16,False)}</p>',P(6,18,19),(6,21))
    a2=act(7,'3.º y 4.º','4.º curso',[[(7,i)] for i in(18,19,20,21)]+[[(8,1),(8,2)],[(8,3),(8,4)]],
      z.ficha(s,'Tabla del alfabeto y ficha de codificación',z.tab([r(8,range(6,21)),r(8,range(21,36)),r(8,range(36,50))+[''],r(8,range(50,64))+['']],c='alf')+z.tab([r(8,range(64,71)),[R(8,71,False)]+V,[R(8,72,False)]+V,[R(8,73,False)]+V],1,'hue')),
      z.tab([r(8,range(75,80)),r(8,range(80,85)),r(8,range(85,90))],1)+P(8,90),P(8,92,93),(9,2))
    a3=act(10,'5.º y 6.º','6.º curso',[[(10,18),(10,19)],[(11,1)],[(11,2)],[(11,3)],[(11,4),(11,5)],[(11,6),(11,7)]],
      z.ficha(s,'Plantilla del algoritmo',z.tab([r(11,(9,10,11))]+[[R(11,i,False),'',''] for i in range(12,17)],1,'pla')+P(11,17)),
      z.clave(P(11,19,20,21,22,23)),P(11,25)+P(12,1),(12,3))
    S[s]=P(3,3,4)+'<h3>Estrategias pedagógicas</h3>'+z.dl([(R(4,i,False),R(4,i+1)) for i in(2,4,6,8)])+P(4,10)+a1+a2+a3
    s2=k+'1.1'; it=lambda p,a,b:[f'<strong>{R(p,i,False)}.</strong> {R(p,i+1)}' for i in range(a,b,2)]
    S[s2]=(P(13,3,4)+z.clave(P(13,5))+'<h3>Lista de control para el diseño de actividades (Educación Primaria)</h3>'
      +P(15,16)+check(s2,'Habilidades de pensamiento computacional',it(14,4,17))+check(s2,'Procesos de resolución de problemas',it(15,4,15))
      +'<p><a href="#/m1u3-A1">Lista de control para imprimir, con columnas de «Sí/No» y «Evidencia» (Anexo 1)</a></p>')
    S[k+'2']=P(16,4,c='intro')
    duo=lambda p,a,b:f'<div class="duo">'+''.join(f'<div><p class="amb">{T(p,i)}</p><h4>{R(p,i+1,False)}</h4>{P(p,i+2)}</div>' for i in(a,b))+'</div>'
    S[k+'2.1']=P(17,3)+duo(17,4,7)+z.clave(z.a(P(17,10),'secuencia de diseño instruccional estructurada en seis fases','https://www.juntadeandalucia.es/educacion/eaprendizaje/servicios-educativos-digitales-2/rea/'))
    S[k+'2.2']='<h3>Secuencia de diseño instruccional</h3>'+z.fases(k+'2.2','Las seis fases del diseño instruccional',[(R(19,3,False),'Presentación del reto',P(19,5))]+[(R(19,i,False),'',P(19,i+1)) for i in(7,10,13,16)]+[(R(19,19,False),'',P(20,1))])
    S[k+'3']=P(21,4,c='intro')
    s3=k+'3.1'
    S[s3]=(ctx.reg(s3,'sda',T(22,2).split('SdA: ')[1]+' (6.º curso)','<div id="@ID"></div>')+z.ul(*r(22,(3,4,5,6)),c='dat')+z.img('mosaicos','Mosaico de nueve estrellas de ocho puntas y, al lado, un cuaderno cuadriculado con la estrella dibujada, regla, lápiz y escuadra','')
      +P(22,7,8)+'<h3>Objetivos</h3>'+z.dl([(R(23,i,False),R(23,i+1)) for i in(2,5,8)])+z.clave(P(23,11),t='Producto final')+P(23,12)+'<h3>Fases de la Situación de Aprendizaje</h3>'
      +z.fases(s3,'Las seis fases de «Los códigos secretos de los mosaicos andalusíes»',[(R(24,3,False),'Presentación del reto',P(24,5)),(R(24,7,False),'',P(24,8)),(R(24,10,False),'El laboratorio del geómetra',P(24,12)),(R(24,14,False),'',P(24,15)),
        (R(24,17,False),'',P(24,18)+'<h5>Acción 1. Escritura del algoritmo</h5>'+P(25,1)+'<h5>Acción 2. Puesta en marcha</h5>'+P(25,3)),(R(25,5,False),'',P(25,6))]))
    S[k+'4']='<ul class="refs">'+''.join(f'<li>{rich(b)}</li>' for b in z.by[26][3:])+'</ul>'
    S[k+'A1']=ctx.reg(k+'A1','imprimir','Lista de control para el diseño de actividades','<div class="anexo" id="@ID"><p><button class="bt pr" data-print>Imprimir este anexo</button> <a href="#/m1u3-1.1">Rellenarla en pantalla</a></p>'+z.img('anexo1a','Lista de control, habilidades de pensamiento computacional, con columnas Sí/No y Evidencia','')+z.img('anexo1b','Lista de control, procesos de resolución de problemas, con columnas Sí/No y Evidencia','')+'</div>')
    return S
