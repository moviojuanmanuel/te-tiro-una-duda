var c=findItem('SC1 · Apertura','Composition');c.openInViewer();clearComp(c);var E=[];
var cm=cam(c,'CAM');
var is=iso(c,'Isotipo',[250,860],170,HEX.L,HEX.B);
var tp=SL(c,'Tipeo');ell(tp,'Punto 3',[22,22],[560,860],HEX.N);ell(tp,'Punto 2',[22,22],[520,860],HEX.N);ell(tp,'Punto 1',[22,22],[480,860],HEX.N);rect(tp,'Globo',[200,104],[520,860],52,HEX.W);
for(var i=1;i<=3;i++){expr(GT(tp,'Punto '+i).property('ADBE Vector Position'),'value+[0,-10*Math.max(0,Math.sin(time*11-'+i+'*0.9))]',E,'punto '+i);}
pivot(tp,[440,860]);
var t=txt(c,'te tiro una duda…',FONT.U,78,HEX.N,[540,1060],'center');t.name='Texto apertura';t.comment='font:'+FONT.U;
var b=SL(c,'Globo apertura');rect(b,'Globo',[100,100],[0,0],40,HEX.W);path(b,'Cola',[[0,0],[56,0],[8,50]],true,false,[0,0],HEX.W);
b.parent=t;expr(b.transform.position,'parent.transform.anchorPoint',E,'globo pos');
expr(GC(b,'Globo').property(1).property('ADBE Vector Rect Size'),'var r=parent.sourceRectAtTime(time,false);[r.width+90,r.height+64]',E,'globo tam');
expr(GC(b,'Globo').property(1).property('ADBE Vector Rect Roundness'),'var r=parent.sourceRectAtTime(time,false);(r.height+64)/2',E,'globo red');
expr(GT(b,'Cola').property('ADBE Vector Position'),'var r=parent.sourceRectAtTime(time,false);[-(r.width+90)/2+40,(r.height+64)/2-4]',E,'cola');
expr(b.transform.opacity,'parent.transform.opacity',E,'globo opac');b.moveAfter(t);
parentAll([is,tp,t],cm);
pop(is,0.05,118);pop(tp,0.25,115);popOut(tp,0.95,0.15);pop(t,1.0,110);typeOn(t,1.05,1.6,E);
var r=is.transform.rotation;keys(r,[[0.05,-14],[0.45,0]]);
var s=cm.transform.scale;keys(s,[[0,[100,100]],[2.4,[112,112]]]);
return {errs:E,layers:c.numLayers};
