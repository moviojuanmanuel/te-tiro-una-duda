var c=findItem('SC8 · Cierre','Composition');c.openInViewer();clearComp(c);var E=[];
var cm=cam(c,'CAM');
function globo(s,font,size,fg,bg,pos,tail,t,name,padX,padY){var l=txt(c,s,font,size,fg,pos,'center');l.name=name;l.comment='font:'+font;var b=SL(c,name+' fondo');rect(b,'Globo',[100,100],[0,0],40,bg);
 if(tail)path(b,'Cola',tail==='L'?[[0,0],[56,0],[8,50]]:[[0,0],[-56,0],[-8,50]],true,false,[0,0],bg);b.parent=l;
 expr(b.transform.position,'parent.transform.anchorPoint',E,name+' pos');
 expr(GC(b,'Globo').property(1).property('ADBE Vector Rect Size'),'var r=parent.sourceRectAtTime(time,false);[r.width+'+2*padX+',r.height+'+2*padY+']',E,name+' tam');
 expr(GC(b,'Globo').property(1).property('ADBE Vector Rect Roundness'),'var r=parent.sourceRectAtTime(time,false);(r.height+'+2*padY+')/2',E,name+' red');
 if(tail)expr(GT(b,'Cola').property('ADBE Vector Position'),'var r=parent.sourceRectAtTime(time,false);['+(tail==='L'?'-':'')+'(r.width+'+2*padX+')/2'+(tail==='L'?'+40':'-40')+',(r.height+'+2*padY+')/2-4]',E,name+' cola');
 expr(b.transform.opacity,'parent.transform.opacity',E,name+' op');b.moveAfter(l);pop(l,t,112);return l;}
var g1=globo('Ahora te toca a vos.',FONT.U,72,HEX.N,HEX.W,[540,470],'L',0.1,'Ahora te toca',45,32);typeOn(g1,0.12,0.75,E);
var g2=globo('Tirame una duda',FONT.U,80,HEX.N,HEX.L,[560,660],'R',1.15,'Tirame una duda',50,34);typeOn(g2,1.17,1.7,E);
keys(g2.transform.rotation,[[1.15,6],[1.5,-2]]);
var av=SL(c,'Avatar');ell(av,'Cara',[40,40],[150,880],HEX.N);ell(av,'Avatar',[96,96],[150,880],HEX.S);pivot(av,[150,880]);pop(av,1.95,115);
var g3=globo('¿y si la Luna desaparece?',FONT.I,44,HEX.W,HEX.N,[600,880],'L',2.05,'Comentario',36,26);typeOn(g3,2.1,2.7,E);
var hz=SL(c,'Corazón');path(hz,'Corazón',[[0,30],[-46,-6],[-40,-38],[-18,-46],[0,-30],[18,-46],[40,-38],[46,-6]],true,true,[930,960],HEX.L);pivot(hz,[930,960]);pop(hz,2.75,140);
expr(hz.transform.position,'var d=Math.max(0,time-2.75);value+[0,-120*d]',E,'corazón sube');
parentAll([g1,g2,av,g3,hz],cm);
keys(cm.transform.scale,[[2.3,[100,100]],[3.6,[93,93]]]);keys(cm.transform.position,[[2.3,[540,960]],[3.6,[540,900]]]);
return {errs:E,layers:c.numLayers};
