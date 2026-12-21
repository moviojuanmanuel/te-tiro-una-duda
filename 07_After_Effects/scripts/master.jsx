var m=findItem('S01 · MASTER','Composition');m.openInViewer();clearComp(m);var E=[];
var bg=m.layers.addSolid(C(HEX.B),'Fondo azul',1080,1920,1,36);
// puntos que derivan
var pt=SL(m,'Fondo · puntos');G(pt,'Grilla');var gc=GC(pt,'Grilla');var el=gc.addProperty('ADBE Vector Shape - Ellipse');el.property('ADBE Vector Ellipse Size').setValue([11,11]);
var ff=GC(pt,'Grilla').addProperty('ADBE Vector Graphic - Fill');ff.property('ADBE Vector Fill Color').setValue(C(HEX.W));
var r1=GC(pt,'Grilla').addProperty('ADBE Vector Filter - Repeater');r1.property('ADBE Vector Repeater Copies').setValue(22);r1.property('ADBE Vector Repeater Transform').property('ADBE Vector Repeater Position').setValue([60,0]);
var r2=GC(pt,'Grilla').addProperty('ADBE Vector Filter - Repeater');r2.property('ADBE Vector Repeater Copies').setValue(36);r2.property('ADBE Vector Repeater Transform').property('ADBE Vector Repeater Position').setValue([0,60]);
expr(GT(pt,'Grilla').property('ADBE Vector Position'),'var v=time<11.8?30:(time<18?160:45);[((time*v)%60)-60,((time*v*0.6)%60)-60]',E,'puntos deriva');
pt.transform.opacity.setValue(12);
// pastillas grandes que flotan
var pl=SL(m,'Fondo · pastillas');var PP=[[120,330,420,150],[930,1500,380,140],[980,420,260,110],[90,1640,300,120]];
for(var i=0;i<PP.length;i++){var nm='Pastilla '+(i+1);rect(pl,nm,[PP[i][2],PP[i][3]],[PP[i][0],PP[i][1]],PP[i][3]/2,HEX.N);GT(pl,nm).property('ADBE Vector Group Opacity').setValue(30);
 expr(GT(pl,nm).property('ADBE Vector Position'),'value+[40*Math.sin(time*0.6+'+i+'),30*Math.cos(time*0.5+'+(i*2)+')]',E,nm);}
// escenas
var S=[['SC1 · Apertura',0],['SC2 · Pregunta',2.2],['SC3 · Velocidad',5.2],['SC4 · Frenazo',11.8],['SC5 · Aire y mar',17.8],['SC6 · Fuerza',24.2],['SC7 · Tranqui',29.2],['SC8 · Cierre',32.2]];
var SL_=[];for(var i=0;i<S.length;i++){var it=findItem(S[i][0],'Composition');var l=m.layers.add(it);l.startTime=S[i][1];SL_.push(l);}
for(var i=0;i<SL_.length;i++){var l=SL_[i],t0=l.inPoint,t1=l.outPoint;
 if(i>0){var k=addKeys(l.transform.scale,[[t0,[88,88]],[t0+0.3,[100,100]]]);ease(l.transform.scale,k[0],10);ease(l.transform.scale,k[1],90);addKeys(l.transform.opacity,[[t0,0],[t0+0.12,100]]);}
 if(i<SL_.length-1){var k2=addKeys(l.transform.scale,[[t1-0.22,[100,100]],[t1,[122,122]]]);ease(l.transform.scale,k2[0],80);addKeys(l.transform.opacity,[[t1-0.12,100],[t1,0]]);}}
// subtítulos
var CH=[[5.3,'aunque no lo sientas,'],[6.3,'ahora mismo estás girando'],[7.6,'en el ecuador,'],[8.4,'a casi 1.700 km/h'],[9.9,'acá, en Buenos Aires,'],[10.9,'a unos 1.400'],[12.0,'si la Tierra frena de golpe…'],[13.6,'vos no.'],[14.5,'seguís a esa velocidad,'],[15.8,'como en un auto que choca…'],[17.0,'sin cinturón.'],[18.0,'y no solo vos:'],[18.9,'el aire y el mar también.'],[20.4,'vientos más fuertes'],[21.4,'que cualquier huracán'],[22.5,'y olas que barren las costas.'],[24.3,'frenar en un segundo'],[25.3,'es como aguantar'],[26.2,'50 veces tu peso.'],[27.6,'ni en un búnker te salvás.'],[29.3,'tranqui:'],[30.0,'nada puede frenar'],[30.9,'la Tierra así.'],[32.2,'']];
var arr=[],tt=[];for(var i=0;i<CH.length;i++){arr.push('['+CH[i][0]+','+Q(CH[i][1])+']');tt.push(CH[i][0]);}
var sub=txt(m,'aunque no lo sientas,',FONT.I,62,HEX.N,[540,1350],'center');sub.name='SUBTÍTULOS (editar la lista en Source Text)';sub.comment='font:'+FONT.I;
expr(sub.property('ADBE Text Properties').property('ADBE Text Document'),'// [segundo, texto] — retocar al sincronizar la voz\nvar C=['+arr.join(',')+'];var s="";for(var i=0;i<C.length;i++){if(time>=C[i][0])s=C[i][1];}s',E,'subtítulos');
expr(sub.transform.scale,'var T=['+tt.join(',')+'];var t0=-9;for(var i=0;i<T.length;i++){if(time>=T[i])t0=T[i];}var d=time-t0;var k=d<0.1?linear(d,0,0.1,82,107):ease(d,0.1,0.22,107,100);[k,k]',E,'subt pop');
expr(sub.transform.opacity,'text.sourceText.length>0?100:0',E,'subt opac');
var sb=SL(m,'Subtítulos fondo');rect(sb,'Globo',[100,100],[0,0],30,HEX.W);sb.parent=sub;
expr(sb.transform.position,'parent.transform.anchorPoint',E,'sb pos');
expr(GC(sb,'Globo').property(1).property('ADBE Vector Rect Size'),'var r=parent.sourceRectAtTime(time,false);[r.width+64,r.height+40]',E,'sb tam');
expr(GC(sb,'Globo').property(1).property('ADBE Vector Rect Roundness'),'var r=parent.sourceRectAtTime(time,false);(r.height+40)/2',E,'sb red');
expr(sb.transform.opacity,'parent.transform.opacity',E,'sb op');sb.moveAfter(sub);
// barra de progreso
var pb=SL(m,'Barra de progreso');rect(pb,'Barra',[10,10],[0,232],5,HEX.L);
expr(GC(pb,'Barra').property(1).property('ADBE Vector Rect Size'),'[Math.max(10,1080*time/thisComp.duration),10]',E,'barra tam');
expr(GT(pb,'Barra').property('ADBE Vector Position'),'[Math.max(10,1080*time/thisComp.duration)/2,232]',E,'barra pos');
// marca de agua y logo final
var isoId=OPS.import_footage({path:'D:/Desktop/Claude/te tiro una duda/01_logos/svg/ttud-isotipo-color.svg',name:'ttud-isotipo-color.svg'});
var logoId=OPS.import_footage({path:'D:/Desktop/Claude/te tiro una duda/01_logos/svg/ttud-logo-principal-color-transparente.svg',name:'ttud-logo-principal.svg'});
var rec=findItem('Recursos','Folder');
function itemById(id){for(var i=1;i<=app.project.numItems;i++){if(app.project.item(i).id===id)return app.project.item(i);}return null;}
var isoIt=itemById(isoId.id||isoId.itemId||isoId),logoIt=itemById(logoId.id||logoId.itemId||logoId);
var out={isoImport:isoId,logoImport:logoId};
if(isoIt){isoIt.parentFolder=rec;var wm=m.layers.add(isoIt);wm.name='Marca de agua';wm.transform.position.setValue([975,300]);var sc=90/isoIt.width*100;wm.transform.scale.setValue([sc,sc]);wm.transform.opacity.setValue(85);wm.outPoint=32.2;}
if(logoIt){logoIt.parentFolder=rec;var lg=m.layers.add(logoIt);lg.name='Logo final';lg.startTime=0;lg.inPoint=34.7;lg.transform.position.setValue([540,1300]);var s2=560/logoIt.width*100;
 var k3=addKeys(lg.transform.scale,[[34.7,[0,0]],[34.92,[s2*1.12,s2*1.12]],[35.05,[s2,s2]]]);ease(lg.transform.scale,k3[0],70);ease(lg.transform.scale,k3[2],80);}
var MK=[[0,'Apertura'],[2.2,'Pregunta'],[5.2,'Velocidad'],[11.8,'Frenazo'],[17.8,'Aire y mar'],[24.2,'Fuerza'],[29.2,'Tranqui'],[32.2,'Cierre']];
for(var i=0;i<MK.length;i++){m.markerProperty.setValueAtTime(MK[i][0],new MarkerValue(MK[i][1]));}
app.project.save();out.errs=E;out.layers=m.numLayers;return out;
