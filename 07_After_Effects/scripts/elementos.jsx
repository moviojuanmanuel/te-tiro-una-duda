// TTUD Short 01 — elementos dibujados (solo declaraciones). Requiere lib.jsx
function earth(comp,name,c,R,errs){
  var ctrl=comp.layers.addNull();ctrl.name=name;ctrl.transform.anchorPoint.setValue([50,50]);ctrl.transform.position.setValue(c);ctrl.label=11;
  var base=SL(comp,name+' · océano');ell(base,'Disco',[2*R,2*R],c,HEX.O);
  var co=SL(comp,name+' · continentes');var fase=slider(co,'Fase',0);
  var w=Math.round(2.6*R);G(co,'Franja');var gc=GC(co,'Franja');
  var B=[[-0.36,-0.40,0.30,0.22,1],[-0.10,0.18,0.16,0.34,2],[0.22,-0.30,0.22,0.16,3],[0.30,0.25,0.12,0.18,4],[0.44,-0.02,0.08,0.10,5],[-0.42,0.30,0.10,0.12,6]];
  for(var i=0;i<B.length;i++){var p=gc.addProperty('ADBE Vector Shape - Group');p.name='Continente '+(i+1);p.property('ADBE Vector Shape').setValue(mkShape(blob(B[i][0]*w,B[i][1]*2*R,B[i][2]*w*0.5,B[i][3]*2*R*0.5,B[i][4],10),true,true));}
  var f=GC(co,'Franja').addProperty('ADBE Vector Graphic - Fill');f.property('ADBE Vector Fill Color').setValue(C(HEX.L));
  var rp=GC(co,'Franja').addProperty('ADBE Vector Filter - Repeater');rp.property('ADBE Vector Repeater Copies').setValue(3);rp.property('ADBE Vector Repeater Transform').property('ADBE Vector Repeater Position').setValue([w,0]);
  expr(GT(co,'Franja').property('ADBE Vector Position'),'var f=effect("Fase")("Slider");var w='+w+';var x=((f%w)+w)%w;['+c[0]+'-w+x,'+c[1]+']',errs,name+' fase');
  co.setTrackMatte(base,TrackMatteType.ALPHA);base.enabled=true;
  var sh=SL(comp,name+' · sombra');G(sh,'Sombra');var sc=GC(sh,'Sombra');
  var e1=sc.addProperty('ADBE Vector Shape - Ellipse');e1.property('ADBE Vector Ellipse Size').setValue([2*R,2*R]);
  var e2=GC(sh,'Sombra').addProperty('ADBE Vector Shape - Ellipse');e2.property('ADBE Vector Ellipse Size').setValue([2.1*R,2.1*R]);e2.property('ADBE Vector Ellipse Position').setValue([-0.38*R,-0.30*R]);
  var mg=GC(sh,'Sombra').addProperty('ADBE Vector Filter - Merge');mg.property('ADBE Vector Merge Type').setValue(3);
  var sf=GC(sh,'Sombra').addProperty('ADBE Vector Graphic - Fill');sf.property('ADBE Vector Fill Color').setValue(C(HEX.N));
  GT(sh,'Sombra').property('ADBE Vector Position').setValue(c);GT(sh,'Sombra').property('ADBE Vector Group Opacity').setValue(38);
  var tp=SL(comp,name+' · contorno');
  ell(tp,'Brillo',[0.34*R,0.22*R],[c[0]-0.45*R,c[1]-0.55*R],HEX.W);GT(tp,'Brillo').property('ADBE Vector Group Opacity').setValue(35);GT(tp,'Brillo').property('ADBE Vector Rotation').setValue(-35);
  ell(tp,'Borde',[2*R,2*R],c,null,HEX.W,Math.max(8,R*0.04));
  ell(tp,'Meridiano',[0.9*R,2*R],c,null,HEX.W,4);GT(tp,'Meridiano').property('ADBE Vector Group Opacity').setValue(30);
  path(tp,'Ecuador',[[-R,0],[R,0]],false,false,c,null,HEX.W,4);GT(tp,'Ecuador').property('ADBE Vector Group Opacity').setValue(30);
  var L=[base,co,sh,tp];for(var j=0;j<L.length;j++)L[j].parent=ctrl;
  return {ctrl:ctrl,base:base,co:co,sh:sh,tp:tp,fase:co.property('ADBE Effect Parade').property('Fase').property(1),R:R,c:c};
}
function persona(comp,name,feet,body){
  var l=SL(comp,name);var x=feet[0],y=feet[1];
  ell(l,'Ojo D',[11,13],[x+13,y-152],HEX.N);ell(l,'Ojo I',[11,13],[x-9,y-152],HEX.N);
  ell(l,'Cabeza',[76,76],[x,y-150],HEX.W);
  rect(l,'Brazo D',[22,74],[x+40,y-70],11,body||HEX.L);GT(l,'Brazo D').property('ADBE Vector Rotation').setValue(-18);
  rect(l,'Brazo I',[22,74],[x-40,y-70],11,body||HEX.L);GT(l,'Brazo I').property('ADBE Vector Rotation').setValue(18);
  rect(l,'Cuerpo',[66,104],[x,y-58],33,body||HEX.L);
  rect(l,'Piernas',[50,40],[x,y-16],12,HEX.N);
  pivot(l,feet);return l;}
function auto(comp,name,bottom){
  var l=SL(comp,name);var x=bottom[0],y=bottom[1];
  ell(l,'Tasa D',[22,22],[x+80,y-28],HEX.W);ell(l,'Rueda D',[60,60],[x+80,y-28],HEX.N);
  ell(l,'Tasa I',[22,22],[x-80,y-28],HEX.W);ell(l,'Rueda I',[60,60],[x-80,y-28],HEX.N);
  rect(l,'Ventana',[110,44],[x-10,y-128],14,HEX.O);
  rect(l,'Cabina',[150,70],[x-10,y-122],26,HEX.W);
  rect(l,'Faro',[18,14],[x+124,y-78],5,HEX.L);
  rect(l,'Carrocería',[270,74],[x,y-70],26,HEX.W);
  pivot(l,bottom);return l;}
function casa(comp,name,bottom,s){s=s||1;var l=SL(comp,name);var x=bottom[0],y=bottom[1];
  rect(l,'Puerta',[22*s,36*s],[x,y-18*s],4,HEX.N);
  path(l,'Techo',[[-58*s,0],[0,-50*s],[58*s,0]],true,false,[x,y-80*s],HEX.L);
  rect(l,'Pared',[90*s,80*s],[x,y-40*s],6,HEX.W);pivot(l,bottom);return l;}
function arbol(comp,name,bottom,s){s=s||1;var l=SL(comp,name);var x=bottom[0],y=bottom[1];
  ell(l,'Copa',[80*s,80*s],[x,y-82*s],HEX.L);rect(l,'Tronco',[18*s,50*s],[x,y-25*s],5,HEX.W);pivot(l,bottom);return l;}
function iso(comp,name,center,size,bub,q){var l=SL(comp,name);var k=size/200;var x=center[0],y=center[1];
  ell(l,'Punto',[20*k,20*k],[x,y+28*k],q);
  path(l,'Pregunta',[[-22*k,-30*k],[-2*k,-52*k],[22*k,-36*k],[8*k,-14*k],[0,0],[0,6*k]],false,true,[x,y],null,q,17*k,true);
  path(l,'Cola',[[-4*k,62*k],[-48*k,98*k],[-40*k,62*k]],true,false,[x,y],bub);
  rect(l,'Globo',[172*k,126*k],[x,y-2*k],26*k,bub);
  pivot(l,center);return l;}
function streaks(comp,name,ys,col,op,speed,lenMin,errs){var l=SL(comp,name);
  for(var i=0;i<ys.length;i++){var nm='Línea '+(i+1);var len=lenMin+((i*137)%180);rect(l,nm,[len,10],[0,ys[i]],5,col);
    expr(GT(l,nm).property('ADBE Vector Position'),'['+'((time*'+speed+'+'+(i*331)+')%1700)-300,'+ys[i]+']',errs,name+' '+nm);}
  l.transform.opacity.setValue(op);return l;}
