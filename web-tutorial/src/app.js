(()=>{'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const D=JSON.parse($('#datos').textContent),S=D.sec,U=D.uni,byS=Object.fromEntries(S.map((s,i)=>[s.id,(s.i=i,s)])),byU=Object.fromEntries(U.map(u=>[u.id,u]));
S.forEach(s=>{s.m=byU[s.u].m});
const secs=u=>S.filter(s=>s.u===u),E=t=>t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const esc=c=>c.replace(/^A/,'Anexo '),tit=s=>(s.n[0]==='A'?esc(s.n)+'. ':s.n+'. ')+s.t,don=s=>`Módulo ${s.m}, Unidad ${byU[s.u].n}`;
const pags=s=>`Primaria_${s.u.slice(0,2).toUpperCase()}_${s.u.slice(2).toUpperCase()}.pdf, ${s.p0===s.p1?'página '+s.p0:`páginas ${s.p0} a ${s.p1}`}`;
/* ---- datos del docente ---- */
const K='ctrl-alt-futuro',vacio=()=>({leido:{},fav:{},notas:{},listas:{},ult:null,ab:{}});
let G=vacio(),guarda=true;
try{G=Object.assign(vacio(),JSON.parse(localStorage.getItem(K)||'{}'));localStorage.setItem(K+'-p','1')}catch(e){guarda=false}
let tA;const di=t=>{const a=$('#aviso');a.textContent=t;clearTimeout(tA);tA=setTimeout(()=>a.textContent='',4000)};
const save=()=>{try{localStorage.setItem(K,JSON.stringify(G))}catch(e){di('Este navegador no deja guardar. Usa «Descargar copia» en Favoritos y notas.')}};
/* ---- buscador ---- */
const lim=t=>[...t.toLowerCase()].map(c=>{const n=c.normalize('NFD')[0];return n.length===c.length?n:c}).join('');
const N0=t=>lim(t.normalize('NFC'));
let IX=null;const indexa=()=>{if(IX)return IX;IX=[];const p=new DOMParser();
 for(const s of S){IX.push({s,k:0,x:tit(s)});const d=p.parseFromString(s.h,'text/html');let n=0;
  for(const e of d.querySelectorAll('p,li,h3,h4,tr,dl>div,.pasos')){if(e.closest('li')&&e.tagName!=='LI'||e.closest('dl>div')&&!e.matches('dl>div')||e.tagName==='LI'&&e.closest('.pasos')||e.closest('.bh'))continue;
   const x=(e.matches('tr,dl>div,.pasos,.recs li')?[...e.children].map(c=>c.textContent.trim()).filter(Boolean).map(c=>/[.:;?!…]$/.test(c)?c:c+'.').join(' '):e.textContent).replace(/\s+/g,' ').trim();if(x.length>2)IX.push({s,k:/^H/.test(e.tagName)?1:2,x})}}
 for(const o of IX)o.z=N0(o.x);return IX};
let fm=0,sel=-1;
const marca=(x,z,ts)=>{let r=[];for(const t of ts){let i=-1;while((i=z.indexOf(t,i+1))>-1)r.push([i,i+t.length])}r.sort((a,b)=>a[0]-b[0]);let o='',p=0;for(const[a,b]of r){if(a<p)continue;o+=E(x.slice(p,a))+'<mark>'+E(x.slice(a,b))+'</mark>';p=b}return o+E(x.slice(p))};
const busca=q=>{const ts=N0(q).split(/\s+/).filter(Boolean);if(!ts.length||ts.join('').length<2)return null;const por=new Map(),fr=N0(q).trim();
 const secZ=busca.z||(busca.z=S.map(s=>indexa().filter(o=>o.s===s).map(o=>o.z).join(' \n ')));
 for(const o of indexa()){if(fm&&o.s.m!==fm)continue;if(!ts.every(t=>secZ[o.s.i].includes(t)))continue;const c=ts.filter(t=>o.z.includes(t)).length;if(!c)continue;
  let v=c===ts.length?[90,45,12][o.k]:c*[4,3,1][o.k];if(ts.length>1&&o.z.includes(fr))v+=20;if(ts.every(t=>new RegExp('(^|[^a-z0-9])'+t.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).test(o.z)))v+=8;
  const p=por.get(o.s)||{s:o.s,v:0,n:0,b:null,bv:-1};p.n++;p.v=Math.max(p.v,v)+.2;const w=o.k===0?0:v;if(w>p.bv&&o.k){p.b=o;p.bv=w}por.set(o.s,p)}
 return{ts,r:[...por.values()].map(p=>{if(/^Referencias/.test(p.s.t))p.v*=.4;return p}).sort((a,b)=>b.v-a.v)}};
const pinta=()=>{const q=$('#q').value,R=busca(q),L=$('#res');sel=-1;
 if(!R){L.innerHTML='';$('#cuantos').textContent='Escribe al menos dos letras. No importan las tildes ni las mayúsculas.';return}
 $('#cuantos').textContent=R.r.length?`${R.r.length} ${R.r.length===1?'apartado':'apartados'}`:(fm?'Nada en este módulo. Prueba con «Todo el curso».':'Nada con esas palabras. Prueba con una sola o con un sinónimo.');
 L.innerHTML=R.r.slice(0,60).map(({s,b})=>{let f='';if(b){const i=Math.max(0,Math.min(...R.ts.map(t=>b.z.indexOf(t)).filter(i=>i>-1))-60),a=i?b.x.indexOf(' ',i)+1:0,z=b.x.length>a+190?b.x.lastIndexOf(' ',a+190):b.x.length,x=b.x.slice(a,z>a?z:a+190);f=(a?'… ':'')+marca(x,N0(x),R.ts)+(b.x.length>a+190?' …':'')}
  const T=tit(s);return`<li data-m="${s.m}"><a href="#/${s.id}?${encodeURIComponent(q.trim())}"><small>${don(s)}</small><strong>${marca(T,N0(T),R.ts)}</strong><span>${f}</span></a></li>`}).join('')};
const dlg=$('#buscador'),abre=()=>{document.body.classList.remove('men');if(!dlg.open)dlg.showModal();$('#q').select();pinta()};
$('.filtros',dlg).innerHTML=`<button type="button" data-f="0" aria-pressed="true">Todo el curso</button>`+D.mod.map(m=>`<button type="button" data-f="${m.n}" aria-pressed="false">${m.t}</button>`).join('');
$('#q').addEventListener('input',()=>{clearTimeout(busca.t);busca.t=setTimeout(pinta,60)});
dlg.addEventListener('click',e=>{if(e.target===dlg||e.target.closest('#res a'))dlg.close();const f=e.target.closest('[data-f]');if(f){fm=+f.dataset.f;$$('[data-f]',dlg).forEach(b=>b.setAttribute('aria-pressed',b===f));pinta();$('#q').focus()}});
dlg.addEventListener('keydown',e=>{const a=$$('#res a');if(e.key==='ArrowDown'||e.key==='ArrowUp'){if(!a.length)return;e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:-1)+a.length)%a.length;a.forEach((x,i)=>x.classList.toggle('on',i===sel));a[sel].scrollIntoView({block:'nearest'})}
 else if(e.key==='Enter'&&e.target.id==='q'){e.preventDefault();clearTimeout(busca.t);const v=sel;pinta();(($$('#res a'))[Math.max(0,v)]||{click(){}}).click()}});
document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();abre()}else if(e.key==='/'&&!e.ctrlKey&&!e.metaKey&&!/INPUT|TEXTAREA/.test(document.activeElement.tagName)){e.preventDefault();abre()}else if(e.key==='Escape')menu(false)});
/* ---- alicatado: estrella y cruz de ocho puntas ---- */
const pol=(cx,cy,f=1)=>{let p=[];for(let i=0;i<16;i++){const r=(i%2?15.307:20)*f,a=i*Math.PI/8;p.push([cx+r*Math.cos(a),cy+r*Math.sin(a)])}return'M'+p.map(q=>q.map(v=>v.toFixed(1)).join(' ')).join('L')+'Z'};
const cru=(cx,cy,f=1)=>{const b=[[20,0],[14.142,5.858],[5.858,5.858],[5.858,14.142],[0,20]],p=[];for(const[sx,sy,rev]of[[1,1,0],[-1,1,1],[-1,-1,0],[1,-1,1]]){const q=rev?[...b].reverse():b;for(const[x,y]of q.slice(0,4))p.push([cx+sx*x*f,cy+sy*y*f])}return'M'+p.map(q=>q.map(v=>v.toFixed(1)).join(' ')).join('L')+'Z'};
const azu=u=>{const L=secs(u);let o='',w=0;L.forEach((s,i)=>{const c=Math.floor(i/3),j=i%3,x=j===2?40*c+41:40*c+21,y=j===2?41:j*40+21,f=j===2?cru:pol;w=Math.max(w,x+21);
  o+=`<a href="#/${s.id}" class="${j===2?'cz':''}${G.leido[s.id]?' ok':''}" data-pie="${E(tit(s))}" aria-label="${E(tit(s))}${G.leido[s.id]?', leído':''}"><path d="${f(x,y)}"/><path class="in" d="${f(x,y,.8)}"/><text x="${x}" y="${y+3.3}">${s.n}</text></a>`});
 return`<div class="azu"><svg viewBox="0 0 ${w} 82" width="${Math.round(w*1.35)}" role="group" aria-label="Apartados de la unidad">${o}</svg><p class="pie" aria-hidden="true"></p></div>`};
const pie=e=>{const a=e.target.closest&&e.target.closest('.azu a');if(a)$('.pie',a.closest('.azu')).textContent=a.dataset.pie};
document.addEventListener('mouseover',pie);document.addEventListener('focusin',pie);
/* ---- índice lateral ---- */
const arbol=cur=>{const cu=cur&&byS[cur]?byS[cur].u:cur;const ab=k=>G.ab[k];
 $('#arbol').innerHTML='<ul class="arb">'+D.mod.map(m=>`<li class="n1" data-m="${m.n}"><button class="pl" data-ab="m${m.n}" aria-expanded="${!!ab('m'+m.n)}">${m.n}. ${m.t}</button><ul class="n2" ${ab('m'+m.n)?'':'hidden'}>`+U.filter(u=>u.m===m.n).map(u=>`<li><button class="pl" data-ab="${u.id}" aria-expanded="${!!ab(u.id)}">Unidad ${u.n}. ${E(u.t)}</button><ul class="n3" ${ab(u.id)?'':'hidden'}><li><a href="#/${u.id}" ${cur===u.id?'aria-current="page"':''}>Vista de la unidad</a></li>`+secs(u.id).map(s=>`<li><a class="l${s.lv}${G.leido[s.id]?' ok':''}" href="#/${s.id}" ${cur===s.id?'aria-current="page"':''}><b>${s.n}</b><span>${E(s.t)}</span></a></li>`).join('')+'</ul></li>').join('')+'</ul></li>').join('')+'</ul>'};
$('#arbol').addEventListener('click',e=>{const b=e.target.closest('.pl');if(!b)return;const v=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',v);b.nextElementSibling.hidden=!v;G.ab[b.dataset.ab]=v?1:0;save()});
const menu=v=>{document.body.classList.toggle('men',v);$('#abre').setAttribute('aria-expanded',v);if(v)$('#lado a').focus()};
$('#abre').onclick=()=>menu(!document.body.classList.contains('men'));$('.velo').onclick=()=>menu(false);
/* ---- vistas ---- */
const M=$('#contenido'),nl=L=>L.filter(s=>G.leido[s.id]).length;
const inicio=()=>{const u=G.ult&&byS[G.ult];return`<div class="port"><h1 tabindex="-1">Ctrl + Alt + Futuro</h1><p class="ent">El curso «Código Escuela 4.0 en Andalucía», itinerario de Primaria, reunido para consultarlo mientras preparas tus clases.</p><button class="gb" data-buscar><span>Buscar en los 11 documentos</span><kbd>Ctrl K</kbd></button>${u?`<p class="seg">Lo último que abriste: <a href="#/${u.id}">${E(tit(u))}</a></p>`:''}<p class="ley">Cada pieza es un apartado del curso. Se esmalta cuando lo marcas como leído${nl(S)?`: llevas ${nl(S)} de ${S.length}`:''}.</p>`+
 D.mod.map(m=>`<section class="mod" data-m="${m.n}"><h2>${m.n}. ${m.t}</h2>`+U.filter(x=>x.m===m.n).map(x=>{const L=secs(x.id);return`<div class="uni"><div><a href="#/${x.id}">Unidad ${x.n}. ${E(x.t)}</a><p>${nl(L)} de ${L.length} leídos</p></div>${azu(x.id)}</div>`}).join('')+'</section>').join('')+'</div>'};
const indice=()=>`<h1 tabindex="-1">Índice completo</h1><p class="datos">4 módulos, ${U.length} unidades y ${S.length} apartados, con su página en el PDF.</p>`+D.mod.map(m=>`<section class="mod" data-m="${m.n}"><h2>${m.n}. ${m.t}</h2>`+U.filter(u=>u.m===m.n).map(u=>`<div class="txt"><h3><a href="#/${u.id}">Unidad ${u.n}. ${E(u.t)}</a><small>${u.r?'Texto completo, pendiente de maquetar':'Maquetada'}</small></h3><ul class="sub">${filas(u)}</ul></div>`).join('')+'</section>').join('');
const filas=u=>secs(u.id).map(s=>`<li class="l${s.lv}"><a href="#/${s.id}"><b>${s.n}</b><span>${E(s.t)}</span><span>${G.leido[s.id]?'Leído':`pág. ${s.p0}`}</span></a></li>`).join('');
const unidad=u=>{const L=secs(u.id);return`<p class="miga">Módulo ${u.m}: ${D.mod[u.m-1].t}</p><h1 tabindex="-1">Unidad ${u.n}. ${E(u.t)}</h1><p class="datos">${nl(L)} de ${L.length} apartados leídos</p>${azu(u.id)}<div class="txt"><ul class="sub">${filas(u)}</ul></div>`};
const apart=s=>{const h=s.n[0]==='A'?[]:S.filter(x=>x.u===s.u&&x.n.startsWith(s.n+'.')&&x.lv===s.lv+1),a=S[s.i-1],b=S[s.i+1],u=byU[s.u];
 const v=(x,t)=>x?`<a href="#/${x.id}"><small>${t}${x.u!==s.u?` (${don(x)})`:''}</small>${E(tit(x))}</a>`:'';
 return`<p class="miga"><a href="#/${u.id}">${don(s)}: ${E(u.t)}</a></p><h1 tabindex="-1">${E(tit(s))}</h1><div class="datos"><button class="bt" data-fav aria-pressed="${!!G.fav[s.id]}">${G.fav[s.id]?'En favoritos':'Guardar en favoritos'}</button><span>${pags(s)}</span></div><div class="hoja"><div><div class="txt">${s.r?`<p class="sin">Texto extraído del PDF, todavía sin maquetar. Faltan las imágenes y algún esquema puede leerse desordenado: el original está en ${pags(s)}.</p>`:''}${s.nt?`<p class="sin"><strong>Ojo con el original.</strong> ${E(s.nt)}</p>`:''}${s.h}${h.length?`<ul class="sub">${h.map(x=>`<li><a href="#/${x.id}"><b>${x.n}</b><span>${E(x.t)}</span></a></li>`).join('')}</ul>`:''}</div><div class="fin"><button class="bt pr" data-leido>${G.leido[s.id]?'Quitar la marca de leído':'Marcar como leído'}</button></div><nav class="vec" aria-label="Apartados contiguos">${v(a,'Anterior')}${v(b,'Siguiente')}</nav></div><aside class="margen"><div id="enp"></div><h2><label for="nota">Tus notas</label></h2><textarea id="nota" placeholder="Ideas para tu clase, dudas, cambios…">${E(G.notas[s.id]||'')}</textarea></aside></div>`};
const KT={lista:'Listas de verificación',prompt:'Prompts',falla:'Si algo falla',tabla:'Tablas',acti:'Actividades desconectadas',imprimir:'Para imprimir',pregunta:'Preguntas para el aula',sda:'Situaciones de Aprendizaje',pasos:'Pasos',norma:'Normativa',recurso:'Recursos'};let fk='lista';
const aula=()=>{const ks=Object.keys(KT).filter(k=>D.it.some(i=>i.k===k));return`<h1 tabindex="-1">Caja de aula</h1><p class="datos">Lo que se usa tal cual: listas, prompts, tablas y fichas de todo el curso.</p><div class="filtros" role="group" aria-label="Tipo de material">${ks.map(k=>`<button data-k="${k}" aria-pressed="${k===fk}">${KT[k]} (${D.it.filter(i=>i.k===k).length})</button>`).join('')}</div><ul class="items">${D.it.filter(i=>i.k===fk).map(i=>{const s=byS[i.s];return`<li data-m="${s.m}"><div><a href="#/${s.id}/${i.a}">${E(i.t)}</a><p>${don(s)}, apartado ${s.n}</p></div>${i.k==='prompt'?`<button class="cp" data-cpi="${s.id}/${i.a}">Copiar prompt</button>`:''}</li>`}).join('')}</ul>`};
const mio=()=>{const f=S.filter(s=>G.fav[s.id]),n=S.filter(s=>G.notas[s.id]);const li=(s,x='')=>`<li data-m="${s.m}"><div><a href="#/${s.id}">${E(tit(s))}</a><p>${don(s)}</p>${x}</div></li>`;
 return`<div class="mio"><h1 tabindex="-1">Favoritos y notas</h1><h2>Favoritos</h2>${f.length?`<ul class="items">${f.map(s=>li(s)).join('')}</ul>`:'<p>Pulsa «Guardar en favoritos» en cualquier apartado y lo tendrás aquí.</p>'}<h2>Notas</h2>${n.length?`<ul class="items">${n.map(s=>li(s,`<p class="nt">${E(G.notas[s.id])}</p>`)).join('')}</ul>`:'<p>Las notas que escribas junto a cada apartado se reúnen aquí.</p>'}<h2>Copia de seguridad</h2><p>Todo se guarda solo en este navegador. Descarga una copia para pasarlo a otro dispositivo.</p><p><button class="bt" data-exp>Descargar copia</button> <button class="bt" data-imp>Cargar copia</button><input type="file" accept=".json,application/json" hidden id="fich"></p></div>`};
const listas=s=>$$('[data-check]').forEach(c=>{const k=s.id+'/'+c.id,v=G.listas[k]||[];$$('input',c).forEach((x,i)=>{x.checked=v.includes(i)})});
let act=null;
const ruta=()=>{const h=decodeURI(location.hash.slice(2)),[pp,q]=h.split('?'),[id,anc]=pp.split('/');const s=byS[id],u=byU[id];act=s||null;
 M.dataset.m=s?s.m:u?u.m:1;document.body.removeAttribute('data-m');
 if(s){G.ult=s.id;G.ab['m'+s.m]=1;G.ab[s.u]=1;save()}else if(u){G.ab['m'+u.m]=1;G.ab[u.id]=1}
 M.innerHTML=s?apart(s):u?unidad(u):id==='aula'?aula():id==='indice'?indice():id==='mio'?mio():inicio();
 document.title=(s?tit(s):u?`Unidad ${u.n}. ${u.t}`:id==='aula'?'Caja de aula':id==='indice'?'Índice completo':id==='mio'?'Favoritos y notas':'Código Escuela 4.0, Primaria')+' | Ctrl + Alt + Futuro';
 arbol(s?s.id:u?u.id:null);$$('.atajos a').forEach(a=>a.getAttribute('href')==='#/'+id?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));menu(false);
 window.scrollTo(0,0);const t=$('h1',M);if(ruta.ya)t.focus({preventScroll:true});ruta.ya=1;
 const ca=$('#arbol [aria-current]');if(ca){const l=$('#lado'),r=ca.getBoundingClientRect(),lr=l.getBoundingClientRect();if(r.top<lr.top||r.bottom>lr.bottom)l.scrollTop+=r.top-lr.top-lr.height/3}
 if(s){listas(s);const hs=$$('.txt>h3',M);hs.forEach((x,i)=>x.id='h'+i);if(hs.length>1)$('#enp').innerHTML='<h2>En esta página</h2><ul>'+hs.map((x,i)=>`<li><a href="#/${s.id}/h${i}">${E([...x.childNodes].filter(n=>n.nodeName!=='SMALL').map(n=>n.textContent).join(''))}</a></li>`).join('')+'</ul>';
  if(anc){const e=document.getElementById(anc);if(e)e.scrollIntoView()}
  if(q){let qq=q;try{qq=decodeURIComponent(q)}catch(e){}resalta(N0(qq).split(/\s+/).filter(x=>x.length>1))}}};
const resalta=ts=>{if(!ts.length)return;const w=document.createTreeWalker($('.txt',M),4),L=[];while(w.nextNode())if(!w.currentNode.parentElement.closest('.sin,button'))L.push(w.currentNode);
 for(const n of L){const z=N0(n.data);if(ts.some(t=>z.includes(t))){const sp=document.createElement('span');sp.innerHTML=marca(n.data,z,ts);n.replaceWith(...sp.childNodes)}}
 const ms=$$('.txt mark',M);let m=ms[0];if(ts.length>1){const b=ms.map(x=>{const p=x.closest('p,li,tr,h3,h4,dl>div')||x;const z=N0(p.textContent);return[ts.filter(t=>z.includes(t)).length,x]});const mx=Math.max(...b.map(x=>x[0]));m=(b.find(x=>x[0]===mx)||[])[1]}if(m)m.scrollIntoView({block:'center'})};
const copia=async t=>{try{await navigator.clipboard.writeText(t)}catch(e){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();document.execCommand('copy');a.remove()}di('Copiado')};
const ptx=r=>$$('.ptx p',r).map(p=>p.textContent).join('\n\n');
document.addEventListener('click',e=>{const c=q=>e.target.closest(q);let b;
 if(c('[data-buscar]'))abre();
 else if(c('[data-fav]')&&act){G.fav[act.id]?delete G.fav[act.id]:G.fav[act.id]=1;save();b=c('[data-fav]');b.setAttribute('aria-pressed',!!G.fav[act.id]);b.textContent=G.fav[act.id]?'En favoritos':'Guardar en favoritos'}
 else if(c('[data-leido]')&&act){G.leido[act.id]?delete G.leido[act.id]:G.leido[act.id]=1;save();c('[data-leido]').textContent=G.leido[act.id]?'Quitar la marca de leído':'Marcar como leído';arbol(act.id);if(G.leido[act.id]){const L=secs(act.u);di(`Leído: ${nl(L)} de ${L.length} en esta unidad`)}}
 else if(b=c('[data-copy]')){const p=b.closest('.prompt,.check');copia(p.matches('.prompt')?ptx(p):$('h4',p).textContent+'\n'+$$('li',p).map(l=>'☐ '+l.textContent).join('\n'))}
 else if(b=c('[data-cpi]')){const[i,a]=b.dataset.cpi.split('/');copia(ptx(new DOMParser().parseFromString(byS[i].h,'text/html').getElementById(a)))}
 else if(b=c('[data-clear]')){const k=b.closest('.check');$$('input',k).forEach(x=>x.checked=false);delete G.listas[act.id+'/'+k.id];save()}
 else if(b=c('[data-k]')){fk=b.dataset.k;M.innerHTML=aula();$(`[data-k=${fk}]`).focus()}
 else if(c('[data-print]'))print();
 else if(b=c('[data-pf]')){let d=$('#imp');if(!d){d=document.createElement('div');d.id='imp';document.body.append(d)}const f=b.closest('.fi');d.innerHTML='<h1>'+E(D.it.find(i=>i.s===act.id&&i.a===f.id).t)+'</h1>'+$('.fp',f).innerHTML;d.dataset.m=act.m;document.body.classList.add('solo');print()}
 else if(c('[data-exp]')){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(G,null,1)],{type:'application/json'}));a.download='notas-ctrl-alt-futuro.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),9e3)}
 else if(c('[data-imp]'))$('#fich').click()});
document.addEventListener('change',async e=>{const k=e.target.closest('.check');if(k&&act){G.listas[act.id+'/'+k.id]=$$('input',k).flatMap((x,i)=>x.checked?[i]:[]);save()}
 if(e.target.id==='fich'){try{const j=JSON.parse(await e.target.files[0].text());if(!j||typeof j.notas!=='object')throw 0;for(const c of['leido','fav','listas'])Object.assign(G[c],j[c]);for(const[i,t]of Object.entries(j.notas))if(typeof t==='string'&&t!==G.notas[i])G.notas[i]=G.notas[i]?G.notas[i]+'\n\n'+t:t;save();ruta();di('Copia cargada y sumada a lo que tenías')}catch(x){di('Ese archivo no es una copia de esta web')}}});
document.addEventListener('input',e=>{if(e.target.id==='nota'&&act){const v=e.target.value;v.trim()?G.notas[act.id]=v:delete G.notas[act.id];save()}});
addEventListener('afterprint',()=>document.body.classList.remove('solo'));addEventListener('hashchange',ruta);ruta();if(!guarda)di('Este navegador no deja guardar datos: el progreso se perderá al cerrar.');
(window.requestIdleCallback||setTimeout)(()=>busca('zz'));
})();
