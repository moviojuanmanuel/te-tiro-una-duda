var c=findItem('SC6 · Fuerza','Composition');c.openInViewer();clearComp(c);var E=[];
var cm=cam(c,'CAM');
// cronómetro
var cr=SL(c,'Cronómetro');var x=540,y=620,R=140;
path(cr,'Aguja',[[0,0],[0,-R*0.72]],false,false,[x,y],null,HEX.L,16,true);
ell(cr,'Centro',[30,30],[x,y],HEX.L);
rect(cr,'Botón',[56,34],[x,y-R-30],10,HEX.W);
ell(cr,'Esfera',[2*R,2*R],[x,y],HEX.D,HEX.W,16);
pivot(cr,[x,y]);var ag=GT(cr,'Aguja').property('ADBE Vector Rotation');keys(ag,[[0.25,0],[1.25,360]]);
pop(cr,0.1,112);
var un=txt(c,'1 s',FONT.M,96,HEX.W,[540,850],'center');un.name='1 s';un.comment='font:'+FONT.M;pop(un,0.35,115);
popOut(cr,1.75,0.2);popOut(un,1.75,0.2);
// persona que se aplasta
var pe=persona(c,'Vos',[540,1180]);pop(pe,0.95,112);
var ps=pe.transform.scale;addKeys(ps,[[2.22,[100,100]],[2.3,[150,40]],[2.45,[132,52]],[3.2,[132,52]]]);
// ×50
var x50=txt(c,'×50',FONT.M,300,HEX.L,[540,600],'center');x50.name='×50';x50.comment='font:'+FONT.M;
var xp=x50.transform.position;var xk=addKeys(xp,[[1.95,[540,-300]],[2.25,[540,620]],[2.4,[540,585]],[2.55,[540,600]]]);ease(xp,xk[0],80);
x50.transform.opacity.setValue(0);keys(x50.transform.opacity,[[1.94,0],[1.96,100]],false);
var tp=txt(c,'tu peso',FONT.U,64,HEX.W,[540,800],'center');tp.name='tu peso';tp.comment='font:'+FONT.U;pop(tp,2.45,115);
popOut(x50,3.2,0.2);popOut(tp,3.2,0.2);
// búnker
var bk=SL(c,'Búnker');
path(bk,'Grieta 2',[[60,-150],[30,-110],[70,-80],[40,-40]],false,false,[540,1185],null,HEX.L,9,true);trim(bk,'Grieta 2',0,0);
path(bk,'Grieta 1',[[-90,-170],[-60,-120],[-100,-90],[-70,-30]],false,false,[540,1185],null,HEX.L,9,true);trim(bk,'Grieta 1',0,0);
var dome=[];for(var i=0;i<=10;i++){var a=Math.PI+i/10*Math.PI;dome.push([Math.cos(a)*250,Math.sin(a)*230]);}
path(bk,'Cúpula',dome,true,true,[540,1185],HEX.D,HEX.W,10);
pivot(bk,[540,1185]);
var bp=bk.transform.position;var bkk=addKeys(bp,[[3.35,[540,-200]],[3.62,[540,1185]],[3.72,[540,1165]],[3.82,[540,1185]]]);ease(bp,bkk[0],85);
bk.transform.opacity.setValue(0);keys(bk.transform.opacity,[[3.34,0],[3.36,100]],false);
keys(GC(bk,'Grieta 1').property('ADBE Vector Filter - Trim').property('ADBE Vector Trim End'),[[3.95,0],[4.25,100]]);
keys(GC(bk,'Grieta 2').property('ADBE Vector Filter - Trim').property('ADBE Vector Trim End'),[[4.15,0],[4.45,100]]);
expr(bk.transform.rotation,'var d=time-3.95;d>0?2.5*Math.exp(-4*d)*Math.sin(d*45):0',E,'búnker temblor');
var bt=txt(c,'búnker',FONT.IS,44,HEX.W,[540,900],'center');bt.name='Etiqueta búnker';bt.comment='font:'+FONT.IS;pop(bt,3.7,110);
parentAll([cr,un,pe,x50,tp,bk,bt],cm);
shake(cm.transform.position,[[2.25,55],[3.62,30],[3.95,18]],E);
keys(cm.transform.scale,[[0,[100,100]],[2.25,[104,104]],[2.4,[110,110]],[5.2,[112,112]]]);
return {errs:E,layers:c.numLayers};
