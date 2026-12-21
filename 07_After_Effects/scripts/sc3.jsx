var c=findItem('SC3 · Velocidad','Composition');c.openInViewer();clearComp(c);var E=[];
var sk=streaks(c,'Líneas de velocidad',[300,420,560,690,1150,1260,1380],HEX.W,0,1500,160,E);
keys(sk.transform.opacity,[[0.9,0],[1.4,22]]);
var cm=cam(c,'CAM');
var e=earth(c,'Tierra',[540,830],330,E);keys(e.fase,[[0,0],[6.8,2300]],false);
// flecha de giro sobre la Tierra
var ar=SL(c,'Flecha de giro');var R=400,cx=540,cy=830,pts=[];for(var i=0;i<=8;i++){var a=(150-i*15)*Math.PI/180;pts.push([cx+Math.cos(a)*R,cy+Math.sin(a)*R]);}
var tip=pts[pts.length-1];
path(ar,'Punta',[[tip[0]-48,tip[1]+6],[tip[0]+6,tip[1]-6],[tip[0]-10,tip[1]+52]],false,false,[0,0],null,HEX.L,14,true);
path(ar,'Arco',pts,false,true,[0,0],null,HEX.L,14,true);var tr=trim(ar,'Arco',0,0);
pivot(ar,[cx,cy+R]);
keys(GC(ar,'Arco').property('ADBE Vector Filter - Trim').property('ADBE Vector Trim End'),[[1.0,0],[1.6,100]]);
ar.transform.opacity.setValue(100);keys(ar.transform.opacity,[[1.0,0],[1.05,100]],false);
// ecuador resaltado
var eq=SL(c,'Ecuador resaltado');path(eq,'Línea',[[cx-330,cy],[cx+330,cy]],false,false,[0,0],null,HEX.L,10,true);trim(eq,'Línea',0,0);
keys(GC(eq,'Línea').property('ADBE Vector Filter - Trim').property('ADBE Vector Trim End'),[[2.3,0],[2.9,100]]);
// contador
var lab=txt(c,'en el ecuador',FONT.IS,46,HEX.W,[540,250],'center');lab.name='Etiqueta contador';lab.comment='font:'+FONT.IS;
expr(lab.property('ADBE Text Properties').property('ADBE Text Document'),'time<5.0?"en el ecuador":"en Buenos Aires"',E,'etiqueta');
var num=txt(c,'1.670',FONT.M,150,HEX.L,[540,350],'center');num.name='Contador';num.comment='font:'+FONT.M;
var v=slider(num,'Valor',0);
expr(num.property('ADBE Text Properties').property('ADBE Text Document'),'var v=effect("Valor")("Slider");var n=time<5.0?Math.round(v):Math.round(v/100)*100;var s=n.toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g,".");(time<5.0?"":"~")+s',E,'contador');
var u=txt(c,'km/h',FONT.M,54,HEX.W,[540,440],'center');u.name='km/h';u.comment='font:'+FONT.M;
var vv=num.property('ADBE Effect Parade').property('Valor').property(1);
var k=addKeys(vv,[[2.9,0],[3.9,1670],[4.9,1670],[5.8,1375]]);ease(vv,k[0],20);ease(vv,k[1],80);ease(vv,k[2],60);ease(vv,k[3],80);
pop(lab,2.8,110);pop(num,2.85,115);pop(u,2.95,110);
// pin Buenos Aires
var pn=SL(c,'Pin Buenos Aires');var px=455,py=1010;
ell(pn,'Centro',[26,26],[px,py-70],HEX.N);
path(pn,'Gota',[[0,0],[-34,-52],[-36,-78],[-20,-100],[0,-106],[20,-100],[36,-78],[34,-52]],true,true,[px,py],HEX.L);
pivot(pn,[px,py]);
var pp=pn.transform.position;keys(pp,[[4.75,[px,py-500]],[5.05,[px,py]]]);pn.transform.opacity.setValue(100);keys(pn.transform.opacity,[[4.74,0],[4.76,100]],false);
var ps=pn.transform.scale;var ki=addKeys(ps,[[5.05,[100,100]],[5.12,[125,75]],[5.3,[100,100]]]);
var ch=txt(c,'Buenos Aires · ~1.400 km/h',FONT.I,38,HEX.N,[px+40,py-170],'center');ch.name='Chip Buenos Aires';ch.comment='font:'+FONT.I;
var cb=SL(c,'Chip fondo');rect(cb,'Chip',[100,100],[0,0],30,HEX.W);cb.parent=ch;
expr(cb.transform.position,'parent.transform.anchorPoint',E,'chip pos');
expr(GC(cb,'Chip').property(1).property('ADBE Vector Rect Size'),'var r=parent.sourceRectAtTime(time,false);[r.width+50,r.height+36]',E,'chip tam');
expr(GC(cb,'Chip').property(1).property('ADBE Vector Rect Roundness'),'var r=parent.sourceRectAtTime(time,false);(r.height+36)/2',E,'chip red');
expr(cb.transform.opacity,'parent.transform.opacity',E,'chip opac');cb.moveAfter(ch);
pop(ch,5.2,112);
parentAll([e.ctrl,ar,eq,lab,num,u,pn,ch],cm);
var s=cm.transform.scale,p=cm.transform.position,r=cm.transform.rotation;
keys(s,[[0,[100,100]],[4.6,[106,106]],[5.6,[135,135]],[6.8,[138,138]]]);
keys(p,[[4.6,[540,960]],[5.6,[540+(540-px)*1.35,960+(960-py)*1.35+120]]]);
keys(r,[[0,-2],[4.6,2],[5.6,0]]);
return {errs:E,layers:c.numLayers};
