// TTUD Short 01 — librería de ayuda (solo declaraciones)
var HEX={B:'#2340FF',L:'#C6F432',W:'#FFFFFF',N:'#0A0F3D',O:'#3550FF',D:'#16206E',S:'#C9D1FF'};
var FONT={U:'Unbounded-ExtraBold',I:'Inter-ExtraBold',IS:'Inter-SemiBold',M:'JetBrainsMono-Bold'};
function C(h){h=h.replace('#','');return [parseInt(h.substr(0,2),16)/255,parseInt(h.substr(2,2),16)/255,parseInt(h.substr(4,2),16)/255];}
function Q(s){return '"'+String(s).replace(/\\/g,'\\\\').replace(/"/g,'\\"')+'"';}
function findItem(name,type){for(var i=1;i<=app.project.numItems;i++){var it=app.project.item(i);if(it.name===name&&(!type||it.typeName===type))return it;}return null;}
function folder(name,parent){var f=findItem(name,'Folder');if(!f){f=app.project.items.addFolder(name);}if(parent)f.parentFolder=parent;return f;}
function newComp(name,dur,fold,bg){var c=findItem(name,'Composition');if(c)throw new Error('Ya existe la comp '+name);c=app.project.items.addComp(name,1080,1920,1,dur,30);c.bgColor=C(bg||HEX.B);if(fold)c.parentFolder=fold;return c;}
function V(l){return l.property('ADBE Root Vectors Group');}
function SL(comp,name){var l=comp.layers.addShape();l.name=name;l.transform.position.setValue([0,0]);l.transform.anchorPoint.setValue([0,0]);return l;}
function pivot(l,p){l.transform.anchorPoint.setValue(p);l.transform.position.setValue(p);}
function G(l,name){var g=V(l).addProperty('ADBE Vector Group');g.name=name;return name;}
function GC(l,name){return V(l).property(name).property('ADBE Vectors Group');}
function GT(l,name){return V(l).property(name).property('ADBE Vector Transform Group');}
function paint(l,name,fill,stroke,sw,cap){
  if(stroke){var s=GC(l,name).addProperty('ADBE Vector Graphic - Stroke');s.property('ADBE Vector Stroke Color').setValue(C(stroke));s.property('ADBE Vector Stroke Width').setValue(sw||8);if(cap){s.property('ADBE Vector Stroke Line Cap').setValue(2);s.property('ADBE Vector Stroke Line Join').setValue(2);}}
  if(fill){var f=GC(l,name).addProperty('ADBE Vector Graphic - Fill');f.property('ADBE Vector Fill Color').setValue(C(fill));}
}
function rect(l,name,size,pos,round,fill,stroke,sw){G(l,name);var r=GC(l,name).addProperty('ADBE Vector Shape - Rect');r.property('ADBE Vector Rect Size').setValue(size);r.property('ADBE Vector Rect Roundness').setValue(round||0);paint(l,name,fill,stroke,sw);GT(l,name).property('ADBE Vector Position').setValue(pos);return name;}
function ell(l,name,size,pos,fill,stroke,sw){G(l,name);var e=GC(l,name).addProperty('ADBE Vector Shape - Ellipse');e.property('ADBE Vector Ellipse Size').setValue(size);paint(l,name,fill,stroke,sw);GT(l,name).property('ADBE Vector Position').setValue(pos);return name;}
// path: pts en coordenadas locales del grupo; smooth=true genera tangentes tipo catmull-rom
function mkShape(pts,closed,smooth){var s=new Shape();s.vertices=pts;s.closed=closed;var n=pts.length,it=[],ot=[];for(var i=0;i<n;i++){if(!smooth){it.push([0,0]);ot.push([0,0]);continue;}var a=pts[(i-1+n)%n],b=pts[(i+1)%n];if(!closed&&(i===0||i===n-1)){it.push([0,0]);ot.push([0,0]);continue;}var tx=(b[0]-a[0])/6,ty=(b[1]-a[1])/6;it.push([-tx,-ty]);ot.push([tx,ty]);}s.inTangents=it;s.outTangents=ot;return s;}
function path(l,name,pts,closed,smooth,pos,fill,stroke,sw,cap){G(l,name);var p=GC(l,name).addProperty('ADBE Vector Shape - Group');p.property('ADBE Vector Shape').setValue(mkShape(pts,closed,smooth));paint(l,name,fill,stroke,sw,cap);GT(l,name).property('ADBE Vector Position').setValue(pos||[0,0]);return name;}
function trim(l,name,start,end){var t=GC(l,name).addProperty('ADBE Vector Filter - Trim');t.property('ADBE Vector Trim Start').setValue(start||0);t.property('ADBE Vector Trim End').setValue(end===undefined?100:end);return t;}
function blob(cx,cy,rx,ry,seed,n){n=n||9;var pts=[];for(var i=0;i<n;i++){var a=i/n*Math.PI*2;var j=0.78+0.3*Math.abs(Math.sin(seed*7.13+i*2.31));pts.push([cx+Math.cos(a)*rx*j,cy+Math.sin(a)*ry*j]);}return pts;}
function slider(l,name,v){var e=l.property('ADBE Effect Parade').addProperty('ADBE Slider Control');e.name=name;l.property('ADBE Effect Parade').property(name).property(1).setValue(v||0);return l.property('ADBE Effect Parade').property(name).property(1);}
function keys(prop,arr,easeAll){var idx=addKeys(prop,arr);if(easeAll!==false){for(var i=0;i<idx.length;i++){ease(prop,idx[i],easeAll||66);}}return idx;}
function pop(l,t,peak){peak=peak||112;var s=l.transform.scale;var i=addKeys(s,[[t,[0,0]],[t+0.2,[peak,peak]],[t+0.32,[100,100]]]);ease(s,i[0],70);ease(s,i[1],50);ease(s,i[2],80);var o=l.transform.opacity;addKeys(o,[[t,0],[t+0.06,100]]);}
function popOut(l,t,d){d=d||0.2;var s=l.transform.scale;var v=s.valueAtTime(t,false);var i=addKeys(s,[[t,v],[t+d,[0,0]]]);ease(s,i[0],60);var o=l.transform.opacity;addKeys(o,[[t+d-0.06,100],[t+d,0]]);}
function expr(prop,code,errs,label){prop.expression=code;try{var e=prop.expressionError;if(e&&e!=='')errs.push((label||prop.name)+': '+e);}catch(x){}}
function txt(comp,s,font,size,hex,pos,just){var l=comp.layers.addText(s);var p=l.property('ADBE Text Properties').property('ADBE Text Document');var d=p.value;d.resetCharStyle();d.font=font;d.fontSize=size;d.applyFill=true;d.fillColor=C(hex);d.applyStroke=false;d.tracking=0;p.setValue(d);OPS.set_text({compId:comp.id,layerId:l.id,justification:just||'center'});l.transform.position.setValue(pos);l.transform.anchorPoint.expression='var r=sourceRectAtTime(time,false);[r.left+r.width/2,r.top+r.height/2]';return l;}
// globo detrás de un texto: copia posición/escala/rotación/opacidad del texto
function bubble(comp,t,name,fill,padX,padY,tail,errs){var b=SL(comp,name);rect(b,'Globo',[100,100],[0,0],40,fill);
 var tn=Q(t.name);
 expr(GC(b,'Globo').property(1).property('ADBE Vector Rect Size'),'var r=thisComp.layer('+tn+').sourceRectAtTime(time,false);[r.width+'+(2*padX)+',r.height+'+(2*padY)+']',errs,name+' tamaño');
 expr(GC(b,'Globo').property(1).property('ADBE Vector Rect Roundness'),'var r=thisComp.layer('+tn+').sourceRectAtTime(time,false);Math.min(44,(r.height+'+(2*padY)+')/2)',errs,name+' redondez');
 if(tail){path(b,'Cola',tail==='L'?[[0,0],[52,0],[6,46]]:[[0,0],[-52,0],[-6,46]],true,false,[0,0],fill);
  expr(GT(b,'Cola').property('ADBE Vector Position'),'var r=thisComp.layer('+tn+').sourceRectAtTime(time,false);var w=r.width+'+(2*padX)+',h=r.height+'+(2*padY)+';['+(tail==='L'?'-w/2+34':'w/2-34')+',h/2-2]',errs,name+' cola');}
 expr(b.transform.position,'var t=thisComp.layer('+tn+');t.toComp(t.anchorPoint)',errs,name+' pos');
 expr(b.transform.scale,'thisComp.layer('+tn+').transform.scale',errs,name+' esc');
 expr(b.transform.rotation,'thisComp.layer('+tn+').transform.rotation',errs,name+' rot');
 expr(b.transform.opacity,'thisComp.layer('+tn+').transform.opacity',errs,name+' opac');
 b.moveAfter(t);return b;}
function typeOn(t,t0,t1,errs){var s=t.property('ADBE Text Properties').property('ADBE Text Document').value.text;expr(t.property('ADBE Text Properties').property('ADBE Text Document'),'var s='+Q(s)+';var n=Math.round(linear(time,'+t0+','+t1+',0,s.length));s.substr(0,n)',errs,t.name+' tipeo');}
// cámara: null con sacudón por expresión (golpes en tiempos locales)
function cam(comp,name){var n=comp.layers.addNull();n.name=name||'CAM';n.transform.anchorPoint.setValue([50,50]);n.transform.position.setValue([540,960]);n.label=9;return n;}
function shake(prop,hits,errs){var a=[];for(var i=0;i<hits.length;i++)a.push('['+hits[i][0]+','+hits[i][1]+']');expr(prop,'var H=['+a.join(',')+'];var o=[0,0];for(var i=0;i<H.length;i++){var d=time-H[i][0];if(d>0){var k=H[i][1]*Math.exp(-7*d);o=o+[k*Math.sin(d*55),k*Math.cos(d*47)];}}value+o',errs,'sacudón');}
function parentAll(arr,p){for(var i=0;i<arr.length;i++){arr[i].parent=p;}}
function clearComp(c){while(c.numLayers>0)c.layer(1).remove();}
// posición de mundo -> espacio de la CAM (con la CAM en reposo: pos 540,960 · ancla 50,50)
function W2C(p){return [p[0]-490,p[1]-910];}
