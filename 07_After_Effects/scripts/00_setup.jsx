var root=folder('TTUD · Short 01 · Tierra frena');var fs=folder('Escenas',root);folder('Recursos',root);
var m=newComp('S01 · MASTER',36,root);
var scenes=[['SC1 · Apertura',2.4],['SC2 · Pregunta',3.2],['SC3 · Velocidad',6.8],['SC4 · Frenazo',6.2],['SC5 · Aire y mar',6.6],['SC6 · Fuerza',5.2],['SC7 · Tranqui',3.2],['SC8 · Cierre',3.8]];
var ids={master:m.id};for(var i=0;i<scenes.length;i++){var c=newComp(scenes[i][0],scenes[i][1],fs);ids[scenes[i][0]]=c.id;}
var f=new File('D:/Desktop/TE TIRO UNA DUDA/07_After_Effects/ttud-short01-tierra-frena-v1.aep');if(!f.parent.exists)f.parent.create();
app.project.save(f);ids.saved=f.fsName;return ids;
