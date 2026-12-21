var c=findItem('SC4 · Frenazo','Composition');c.openInViewer();clearComp(c);var E=[];
var sk=streaks(c,'Líneas de velocidad',[280,400,520,640,1180,1300,1420],HEX.W,22,2200,200,E);
keys(sk.transform.opacity,[[1.15,22],[1.3,0],[1.85,0],[2.0,30],[2.8,30],[3.0,0]],false);
var cm=cam(c,'CAM');
// Tierra y lo que hay arriba
var e=earth(c,'Tierra',[540,1080],360,E);
var fk=addKeys(e.fase,[[0,0],[1.2,1000],[1.36,1035],[1.6,1022]]);ease(e.fase,fk[2],70);ease(e.fase,fk[3],80);
var ca=casa(c,'Casa',[400,745],0.9);ca.transform.rotation.setValue(-24);
var ab=arbol(c,'Árbol',[690,752],0.9);ab.transform.rotation.setValue(24);
var pe=persona(c,'Vos',[540,722]);
keys(pe.transform.rotation,[[1.2,0],[1.32,28],[1.6,14]]);
var pk=addKeys(pe.transform.position,[[1.85,[540,722]],[2.55,[1500,180]]]);ease(pe.transform.position,pk[0],10);
keys(pe.transform.rotation,[[1.85,14],[2.55,560]],false);
keys(ca.transform.position,[[2.15,[400,745]],[2.8,[1450,300]]],false);keys(ca.transform.rotation,[[2.15,-24],[2.8,300]],false);
keys(ab.transform.position,[[2.3,[690,752]],[2.95,[1500,420]]],false);keys(ab.transform.rotation,[[2.3,24],[2.95,400]],false);
// cartel "vos" sobre la persona
var vt=txt(c,'vos',FONT.U,64,HEX.N,[540,470],'center');vt.name='Cartel vos';vt.comment='font:'+FONT.U;
var vb=SL(c,'Cartel vos fondo');rect(vb,'Globo',[100,100],[0,0],40,HEX.W);path(vb,'Cola',[[-26,0],[26,0],[0,34]],true,false,[0,0],HEX.W);vb.parent=vt;
expr(vb.transform.position,'parent.transform.anchorPoint',E,'vos pos');
expr(GC(vb,'Globo').property(1).property('ADBE Vector Rect Size'),'var r=parent.sourceRectAtTime(time,false);[r.width+70,r.height+44]',E,'vos tam');
expr(GC(vb,'Globo').property(1).property('ADBE Vector Rect Roundness'),'var r=parent.sourceRectAtTime(time,false);(r.height+44)/2',E,'vos red');
expr(GT(vb,'Cola').property('ADBE Vector Position'),'var r=parent.sourceRectAtTime(time,false);[0,(r.height+44)/2-4]',E,'vos cola');
expr(vb.transform.opacity,'parent.transform.opacity',E,'vos opac');vb.moveAfter(vt);
pop(vt,1.55,115);popOut(vt,1.85,0.15);
// ¡FRENA!
var fr=txt(c,'¡FRENA!',FONT.U,130,HEX.N,[540,330],'center');fr.name='Frena';fr.comment='font:'+FONT.U;
var fb=SL(c,'Frena fondo');rect(fb,'Pastilla',[100,100],[0,0],40,HEX.L);fb.parent=fr;
expr(fb.transform.position,'parent.transform.anchorPoint',E,'frena pos');
expr(GC(fb,'Pastilla').property(1).property('ADBE Vector Rect Size'),'var r=parent.sourceRectAtTime(time,false);[r.width+90,r.height+60]',E,'frena tam');
expr(GC(fb,'Pastilla').property(1).property('ADBE Vector Rect Roundness'),'var r=parent.sourceRectAtTime(time,false);(r.height+60)/2',E,'frena red');
expr(fb.transform.opacity,'parent.transform.opacity',E,'frena opac');fb.moveAfter(fr);
pop(fr,1.18,125);keys(fr.transform.rotation,[[1.18,-14],[1.5,-5]]);popOut(fr,2.9,0.2);
// salida de la Tierra hacia abajo
var ek=addKeys(e.ctrl.transform.position,[[3.4,[540,1080]],[3.95,[540,2700]]]);ease(e.ctrl.transform.position,ek[0],70);
// el auto
var rd=SL(c,'Ruta');rect(rd,'Ruta',[1500,12],[540,1110],6,HEX.W);rd.transform.opacity.setValue(0);keys(rd.transform.opacity,[[3.75,0],[3.95,35]],false);
var wl=SL(c,'Pared');rect(wl,'Pared',[90,330],[880,945],14,HEX.N,HEX.W,8);pivot(wl,[880,1110]);pop(wl,3.85,108);
var au=auto(c,'Auto',[-260,1104]);
var ap=au.transform.position;var a1=addKeys(ap,[[3.9,[-260,1104]],[4.55,[680,1104]]]);ease(ap,a1[0],35);
var as=au.transform.scale;addKeys(as,[[4.55,[100,100]],[4.62,[84,110]],[4.8,[100,100]]]);
keys(au.transform.rotation,[[4.55,0],[4.62,-6],[4.85,0]]);
var p2=persona(c,'Vos (auto)',[-260,1036],HEX.L);p2.transform.scale.setValue([62,62]);
var pp=p2.transform.position;var b1=addKeys(pp,[[3.9,[-260,1036]],[4.55,[680,1036]],[5.25,[1450,560]]]);ease(pp,b1[0],35);
keys(p2.transform.rotation,[[4.55,0],[5.25,620]],false);p2.moveAfter(au);
// destellos de golpe
var fl=SL(c,'Destello');rect(fl,'Blanco',[1200,2100],[540,960],0,HEX.W);fl.transform.opacity.setValue(0);
addKeys(fl.transform.opacity,[[1.18,0],[1.2,55],[1.36,0],[4.53,0],[4.55,45],[4.72,0]]);
parentAll([e.ctrl,ca,ab,pe,vt,fr,rd,wl,au,p2],cm);
shake(cm.transform.position,[[1.2,48],[4.55,36]],E);
keys(cm.transform.scale,[[0,[100,100]],[1.2,[108,108]],[1.35,[102,102]],[6.2,[106,106]]]);
return {errs:E,layers:c.numLayers};
