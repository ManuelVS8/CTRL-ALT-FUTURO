import sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from piezas import Piezas
def secciones(raw,rich,txt,ctx,tabla,check,prompt):
    z=Piezas('m1u2',raw,rich,txt,ctx); P,R,H,J,T,img=z.P,z.R,z.H,z.J,z.T,z.img
    IA='Fuente: imagen generada con IA'; S={}; k='m1u2-'
    S[k+'1']=P(3,4,c='intro')+P(3,5)
    def ficha(sec,p,n,defs,paras,preg,im,alt,l=''):
        return H(p,n,l)+''.join(f'<p>{x}</p>' for x in defs)+z.aula(sec,paras,preg)+img(im,alt,IA)
    s=k+'1.1'
    S[s]=(P(5,3,4)
     +ficha(s,6,2,[R(6,3),R(6,4)],[R(6,6),R(6,7)],R(6,8),'tabla100','Manos que recorren una columna y una fila en una cuadrícula de diez por diez')
     +ficha(s,7,2,[R(7,3),R(7,4)],[R(7,6),R(7,7)],R(7,8),'eventos','Un timbre suena en un aula con dos equipos: uno consulta una tableta y otro prepara un mural')
     +ficha(s,8,2,[R(8,3),R(8,4)],[R(8,6),R(8,7)],R(9,1),'condicionales','Una niña ante un camino que se bifurca, junto a una caja con fichas')
     +ficha(s,9,3,[R(9,4),R(9,5)],[R(9,7),J((9,8),(10,1))],R(10,2),'datos','Dos equipos clasifican elementos de la naturaleza y los cuentan con torres de cubos'))
    s=k+'1.2'
    S[s]=(P(11,3)
     +ficha(s,12,2,[R(12,3)],[R(12,i) for i in(5,6,7)],R(12,8),'iterar','Dos equipos siguen guías de pasos para germinar una semilla y observan cómo crece')
     +ficha(s,13,2,[R(13,3)],[R(13,i) for i in(5,6,7)],R(13,8),'depurar','Dos parejas revisan construcciones de bloques, una de ellas con una lupa')
     +ficha(s,14,2,[R(14,3)],[R(14,i) for i in(5,6)],R(14,7),'remezclar','En el gimnasio, dos equipos comparan tiras con secuencias de pasos mientras otros las recorren')
     +ficha(s,15,2,[R(15,3)],[R(15,i) for i in(5,6)],R(15,7),'abstraer','Dos equipos dibujan un plano; un niño señala la calle desde la ventana'))
    s=k+'1.3'
    S[s]=(P(17,3)
     +ficha(s,18,2,[R(18,3)],[R(18,i) for i in(5,6)],R(18,7),'expresar','Una niña pisa aros con tarjetas de percusión mientras otro equipo dibuja')
     +ficha(s,19,1,[R(19,2)],[R(19,i) for i in(4,5)],R(19,6),'conectar','Dos parejas en mesas: una persona describe una figura y la otra la dibuja')
     +ficha(s,20,1,[R(20,2)],[R(20,i) for i in(4,5,6)],R(20,7),'cuestionar','Un niño recorre un camino marcado en el suelo del aula; el resto cuenta los pasos')
     +ficha(s,21,1,[R(21,2)],[R(21,i) for i in(4,5)],R(21,6),'perseverar','Un equipo ordena tarjetas con flechas y otro prepara fichas en una mesa',l='Perspectiva añadida en este curso'))
    s=k+'1.4'; h=lambda p,n,d:H(p,n,f'Habilidad {d}')
    S[s]=(P(22,3)+h(22,5,1)+P(22,6)+z.sda(s,22,8,'5.º curso',P(22,9),im=img('faro','Dibujo de un faro en una cartulina con una bombilla encendida',IA))
     +h(23,3,2)+P(23,4)+z.sda(s,23,6,'3.er curso',P(23,7),im=img('delivery','Panel en inglés «The delivery commands»: move forward, stop, números del 1 al 5, turn left y turn right',IA))
     +h(24,3,3)+P(24,4)+z.sda(s,24,6,'3.er curso',P(24,7))
     +h(24,9,4)+P(24,10)+z.sda(s,25,2,'2.º curso',P(25,3,4))
     +h(25,6,5)+P(25,7)+z.sda(s,25,9,'6.º curso',P(25,10))
     +h(25,12,6)+f'<p>{J((25,13),(26,1))}</p>'+z.sda(s,26,3,'4.º curso',P(26,4))
     +h(26,6,7)+P(26,7)+z.sda(s,26,9,'2.º curso',P(26,10),im=img('makey','Kit de Makey Makey: caja, placa, cables y pinzas de cocodrilo',R(27,1))))
    S[k+'1.5']=(P(28,3,4)+z.clave(P(28,5))+P(28,6)+'<h3>Procesos del razonamiento matemático</h3>'+z.dl([(R(29,i,False),R(29,i+1)) for i in(2,4,6,8)]+[(R(30,1,False),R(30,2))])
     +P(30,3)+z.a(P(30,4),'apartado 2','#/m1u2-2')+z.clave(P(30,6,7),t='Idea de cierre'))
    dig=[('1. Information search, evaluation, management','1.1 Browsing, searching, filtering; 1.2 Evaluating; 1.3 Managing'),('2. Communication and collaboration','2.1 Interacting; 2.2 Sharing; 2.3 Engaging in citizenship; 2.4 Collaborating; 2.5 Digital behaviour; 2.6 Digital identity'),('3. Content creation','3.1 Developing; 3.2 Integrating and re-elaborating; 3.3 Copyright and licenses; 3.4 Computational thinking and programming'),('4. Safety, wellbeing, and responsible use','4.1 Devices; 4.2 Personal data and privacy; 4.3 Wellbeing; 4.4 Environment'),('5. Problem identification and solving','5.1 Technical problems; 5.2 Needs and technological responses; 5.3 Creative solutions; 5.4 Digital competence needs')]
    S[k+'2']=(P(31,4,c='intro')+P(31,5)+z.clave(P(31,6))+img('digcomp','Pentágono de DigComp con cinco áreas y sus competencias, transcritas debajo',R(31,7),'esq')+f'<details><summary>Texto de la figura (en inglés)</summary>{z.dl(dig)}</details>'
     +P(32,1)+z.clave(P(32,2))+P(32,3))
    s=k+'2.1'; beb='https://sites.google.com/ucm.es/retos-bebras-es/3%C2%BA-y-4%C2%BA-prim-prim-ii/25_t03'
    S[s]=(P(34,3,4,5)+z.acti(s,'El tesoro de Álex (problema Bebras)',f'<div class="norma"><p class="amb">Enunciado</p><h3>{R(35,2,False)}</h3>'+P(35,3)+img('leyenda','Leyenda: tienda, punto de inicio; planta, hierba; pico, montaña; río, agua; cofre, tesoro','','chica')+P(35,4)+z.ul(R(35,5),R(35,6),R(35,7))+P(35,8)
      +img('mapa','Cuadrícula de cinco por cinco. Fila 1: montaña, hierba, montaña, hierba, tesoro. Fila 2: agua, montaña, hierba, montaña, hierba. Fila 3: hierba, agua, hierba, hierba, hierba. Fila 4: hierba, hierba, montaña, agua, hierba. Fila 5: inicio y cuatro casillas de hierba',R(36,1),'media')+f'<h4>{R(36,3,False)}</h4>'+img('caminos','Cuatro mapas iguales, cada uno con un camino distinto trazado desde el inicio hasta el tesoro',R(37,1),'media')+'</div>')
     +z.a(P(37,2),'Consultar el reto en la web de Bebras España',beb)+z.a(P(37,3),'El tesoro de Álex','#/m1u2-A1')+P(37,4,5)+z.clave(P(38,1))+P(38,2)+z.clave(P(38,3)))
    s=k+'2.2'; preg=lambda *pn: '<ul class="preg">'+''.join(f'<li>{R(p,n)}</li>' for p,n in pn)+'</ul>'
    S[s]=(P(39,3)+z.acti(s,'Pirámides de sumas (problema de indagación)',img('piramides','Seis pirámides de sumas. Extremos de la base y suma final: 1 y 3, 20; 2 y 4, 30; 3 y 5, 40; 4 y 6, 50; 5 y 7, 60; 6 y 8, 70',R(39,4)))
     +P(39,5)+P(40,1)+preg((40,3))+P(40,4)+z.a(P(40,5),'este enlace','#/m1u2-A2')+z.clave(P(40,7),t='Resultado esperado'))
    s=k+'2.3'
    S[s]=(z.a(P(41,3),'CS Unplugged','https://www.csunplugged.org/es/')+P(41,4)+z.acti(s,'Red de ordenación de números (CS Unplugged)',img('ordenar','Red de ordenación: seis números abajo (118, 530, 312, 924, 159 y 282) que suben por flechas y casillas de comparación hasta seis círculos vacíos',R(41,5),'media'))
     +P(41,6)+z.clave(P(42,1))+P(42,2,3)+z.a(P(42,4),'Consultar la propuesta en CS Unplugged (en inglés)','https://www.csunplugged.org/en/topics/sorting-networks/reinforcing-numeracy-through-a-sorting-network-junior/'))
    def act(sec,p,n,l,im,alt,c1,intro,*resto):
        t=f'<div class="tw"><table><thead><tr><th scope="col">{R(p,c1,False)}</th><th scope="col">{R(p,c1+1,False)}</th></tr></thead><tbody><tr><th scope="row">{R(p,c1+2,False)}</th><td>{R(p,c1+3)}</td></tr></tbody></table></div>'
        return z.acti(sec,T(p,n),H(p,n,l)+img(im,alt,IA)+t+P(p,intro)+''.join(resto))
    sub=lambda t:f'<h4>{t}</h4>'
    s=k+'2.4'
    S[s]=(P(43,3)+z.clave(P(43,4,5)+z.a(P(43,6),'web de <em>Getting Unstuck</em> de la Harvard Graduate School of Education','https://gettingunstuck.gse.harvard.edu/'))
     +act(s,44,1,'Actividad 1','multitarea','Una maestra levanta una bandera verde y, a la vez, una niña baila, un niño aplaude y otra niña canta',3,7,sub('Desarrollo'),z.ol(R(44,9),J((44,10),(44,11)),J((44,12),(44,13))),sub('Discusión'),preg((45,1),(45,2)),P(45,3),preg((45,4),(45,5))))
    s=k+'2.4b'
    S[s]=act(s,46,4,'Actividad 2','repeticion','Un niño camina sobre un cuadrado marcado en el suelo; en la pizarra, la lista de ocho instrucciones y el patrón que se repite cuatro veces',6,10,sub('Desarrollo'),z.ol(R(47,1),J((47,2),(47,3)),J((47,4),(47,5)),J((47,6),(47,7)),J((47,8),(47,9))),sub('Discusión'),preg((47,11),(47,12)),P(47,13),preg((47,14),(47,15)))
    s=k+'2.4c'
    S[s]=act(s,48,4,'Actividad 3','mensajes','Un niño sostiene los bloques «al presionar bandera» y «Enviar B»; una niña, los bloques «Al recibir B» y «¡Acción!»',6,10,sub('Preparación'),P(48,12),sub('Desarrollo'),z.ol(R(49,1),J((49,2),(49,3)),J((49,4),(49,5))+z.ul(*[R(49,i) for i in range(6,12)],c='chips')),sub('Discusión'),preg((49,13),(49,14)),'<p><a href="#/m1u2-A3">Descarga los materiales de «El juego de los mensajes» aquí</a></p>')
    import json
    L=json.load(open(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/datos/Primaria_M1_U2.links.json')); U=[l[2] for l in L if l[0]>50]
    B=z.by[51][1:]+z.by[52]; assert len(B)==24 and len(U)==8
    S[k+'2.5']=ctx.reg(k+'2.5','recurso','Ocho webs para trabajar el Pensamiento Computacional','<ul class="recs" id="@ID">'+''.join(z.web(B[i*3:i*3+3],U[i]) for i in range(8))+'</ul>')
    S[k+'3']='<ul class="refs">'+''.join(f'<li>{rich(b)}</li>' for b in z.by[54][1:]+z.by[55])+'</ul>'
    def anexo(n,t,*ims): 
        return ctx.reg(k+n,'imprimir',t,'<div class="anexo" id="@ID"><p><button class="bt pr" data-print>Imprimir este anexo</button></p>'+''.join(img(i,a,'') for i,a in ims)+'</div>')
    S[k+'A1']=anexo('A1','El tesoro de Álex',('anexo1a','Lámina «El tesoro de Álex» con la leyenda y el mapa'),('anexo1b','Lámina con los cuatro caminos posibles para recortar'))
    S[k+'A2']=anexo('A2','Pirámides de sumas',('anexo2','Seis pirámides de sumas para recortar'))
    S[k+'A3']=anexo('A3','El juego de los mensajes: fragmentos de código',('anexo3','Fragmentos de código de Scratch para recortar, en cuatro franjas'))
    return S
