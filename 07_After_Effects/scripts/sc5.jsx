var c=findItem('SC5 · Aire y mar','Composition');c.openInViewer();clearComp(c);var E=[];
var cm=cam(c,'CAM');
// suelo curvo y ciudad
var su=SL(c,'Suelo');ell(su,'Planeta',[2600,1400],[540,1820],HEX.O,HEX.W,10);
var bx=[170,280,380,700,800,910],bh=[150,230,120,190,260,140],bl=[];
for(var i=0;i<bx.length;i++){var g=SL(c,'Edificio '+(i+1));rect(g,'Ventanas',[30,bh[i]*0.55],[bx[i],1150-bh[i]*0.55],4,HEX.O);rect(g,'Edificio',[78,bh[i]],[bx[i],1150-bh[i]/2],8,i%2?HEX.W:HEX.L);pivot(g,[bx[i],1150]);bl.push(g);}
var ab=arbol(c,'Árbol',[540,1140],1.1);bl.push(ab);
// viento
var wv=SL(c,'Viento');var ys=[330,450,560,690,800,930];
for(var i=0;i<ys.length;i++){var nm='Ráfaga '+(i+1);var pts=[];for(var j=0;j<=6;j++){pts.push([j*70,Math.sin(j*1.1+i)*16]);}
 path(wv,nm,pts,false,true,[0,ys[i]],null,HEX.W,9,true);
 expr(GT(wv,nm).property('ADBE Vector Position'),'[((time*1700+'+(i*389)+')%1900)-520,'+ys[i]+']',E,nm);}
wv.transform.opacity.setValue(0);keys(wv.transform.opacity,[[0.2,0],[0.6,70]],false);
// chips aire / mar
function chip(s,fill,pos,t){var l=txt(c,s,FONT.U,70,HEX.N,pos,'center');l.name='Chip '+s;l.comment='font:'+FONT.U;var b=SL(c,'Chip '+s+' fondo');rect(b,'P',[100,100],[0,0],40,fill);b.parent=l;
 expr(b.transform.position,'parent.transform.anchorPoint',E,s+' pos');expr(GC(b,'P').property(1).property('ADBE Vector Rect Size'),'var r=parent.sourceRectAtTime(time,false);[r.width+70,r.height+46]',E,s+' tam');
 expr(GC(b,'P').property(1).property('ADBE Vector Rect Roundness'),'var r=parent.sourceRectAtTime(time,false);(r.height+46)/2',E,s+' red');expr(b.transform.opacity,'parent.transform.opacity',E,s+' op');b.moveAfter(l);pop(l,t,118);return l;}
var c1=chip('aire',HEX.W,[330,560],1.15);var c2=chip('mar',HEX.L,[740,560],1.45);
keys(c1.transform.rotation,[[1.15,-12],[1.5,-4]]);keys(c2.transform.rotation,[[1.45,12],[1.8,4]]);
popOut(c1,2.45,0.18);popOut(c2,2.5,0.18);
// barras huracán vs frenazo
var h1=txt(c,'huracán',FONT.IS,44,HEX.W,[140,520],'left');h1.name='Etiqueta huracán';h1.comment='font:'+FONT.IS;h1.transform.anchorPoint.expression='var r=sourceRectAtTime(time,false);[r.left,r.top+r.height/2]';
var b1=SL(c,'Barra huracán');rect(b1,'Barra',[260,56],[270,600],28,HEX.W);pivot(b1,[140,600]);
var h2=txt(c,'frenazo',FONT.IS,44,HEX.W,[140,690],'left');h2.name='Etiqueta frenazo';h2.comment='font:'+FONT.IS;h2.transform.anchorPoint.expression='var r=sourceRectAtTime(time,false);[r.left,r.top+r.height/2]';
var b2=SL(c,'Barra frenazo');rect(b2,'Barra',[1300,56],[790,770],28,HEX.L);pivot(b2,[140,770]);
var hu=SL(c,'Huracán');for(var i=0;i<3;i++){var nm='Brazo '+(i+1);ell(hu,nm,[150-i*40,150-i*40],[490,600],null,HEX.W,10);trim(hu,nm,0,38);GT(hu,nm).property('ADBE Vector Rotation').setValue(i*120);}
pivot(hu,[490,600]);expr(hu.transform.rotation,'time*-540',E,'huracán giro');
pop(h1,2.6,108);b1.transform.scale.setValue([0,100]);keys(b1.transform.scale,[[2.7,[0,100]],[3.1,[100,100]]]);pop(hu,2.8,110);
pop(h2,3.55,108);b2.transform.scale.setValue([0,100]);keys(b2.transform.scale,[[3.65,[0,100]],[4.5,[100,100]]]);
var L=[h1,b1,h2,b2,hu];for(var i=0;i<L.length;i++)popOut(L[i],4.55,0.18);
// ola
var ol=SL(c,'Ola');
path(ol,'Espuma',[[-700,-40],[-450,-150],[-180,-260],[60,-230],[180,-140],[120,-60],[220,-40]],false,true,[0,0],null,HEX.W,22,true);
path(ol,'Agua',[[-1500,-40],[-700,-40],[-450,-150],[-180,-260],[60,-230],[180,-140],[120,-60],[220,-40],[260,900],[-1500,900]],true,false,[0,0],HEX.L);
var op=ol.transform.position;ol.transform.position.setValue([-600,1150]);keys(op,[[4.65,[-600,1150]],[6.4,[1900,1150]]],false);
expr(op,'value+[0,14*Math.sin(time*9)]',E,'ola vaivén');
// edificios que caen al pasar la ola
for(var i=0;i<bl.length;i++){var x=bl[i].transform.anchorPoint.value[0];var t=4.65+(x+600-220)/2500*1.75;
 keys(bl[i].transform.rotation,[[t,0],[t+0.35,70+i*8]],false);keys(bl[i].transform.position,[[t,[x,1150]],[t+0.5,[x+420,820-i*30]]],false);}
parentAll([su,wv,c1,c2,h1,b1,h2,b2,hu,ol].concat(bl),cm);
expr(cm.transform.position,'value+wiggle(7,6)-value',E,'temblor');
expr(cm.transform.rotation,'var d=time-4.9;d>0?value+3*Math.exp(-5*d)*Math.sin(d*38):value',E,'giro golpe');
keys(cm.transform.scale,[[0,[104,104]],[6.6,[100,100]]]);
return {errs:E,layers:c.numLayers};
