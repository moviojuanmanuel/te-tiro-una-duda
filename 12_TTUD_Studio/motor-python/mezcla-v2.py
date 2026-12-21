import subprocess
S = "/mnt/user-data/uploads/Desktop/TE TIRO UNA DUDA/05_Recursos/SFX/short01/"
DUR = 74.6
# (inicio s, archivo, dB, duración máx s o None, fade out s)
EV = [(0.0,'whoosh-simple',-10,None,0),(2.35-0.19,'pop',-14,None,0),(3.52,'whoosh-simple',-12,None,0),(4.01,'whoosh-cinematic',-12,None,0),
      (7.92,'tipeo',-24,1.6,0.3),(10.64-0.11,'burbuja-pop',-12,None,0),(15.92,'impacto-boom',-9,None,0),(16.0,'temblor-grietas',-12,1.6,0.6),
      (16.64,'vuelo-cartoon',-9,None,0),(19.0,'whoosh-cinematic',-10,None,0),(20.8,'whoosh-simple',-12,None,0),
      (21.08-0.19,'pop',-12,None,0),(21.82-0.19,'pop',-12,None,0),(22.52-0.11,'burbuja-pop',-12,None,0),(22.57,'whoosh-cinematic',-9,None,0),
      (23.46,'viento-fuerte',-22,2.5,1.0),(26.0,'viento-fuerte',-26,4.6,1.2),(30.62,'whoosh-simple',-12,None,0),(35.4,'whoosh-simple',-12,None,0),
      (35.6,'ola',-15,None,0),(37.05,'temblor-grietas',-16,None,0),(40.61,'whoosh-cinematic',-12,None,0),(43.44,'impacto-boom',-9,None,0),
      (47.3,'viento-fuerte',-26,2.9,1.0),(50.2,'whoosh-simple',-12,None,0),(51.9-0.19,'pop',-14,None,0),(55.51,'whoosh-cinematic',-16,None,0),
      (61.8,'whoosh-simple',-12,None,0),(64.96,'reloj-tic-tac',-15,4.6,0.6),(67.28-0.19,'pop',-12,None,0),(69.8,'whoosh-simple',-12,None,0),
      (71.42-0.1,'notificacion',-10,None,0),(72.4-0.11,'burbuja-pop',-10,None,0)]
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', 'voz.mp3', '-i', 'musica.mp3']
for e in EV: cmd += ['-i', S + e[1] + '.mp3']
f = []
f.append('[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=%s[voz]' % DUR)
f.append('[voz]asplit=3[vozA][vozSC][vozSC2]')
f.append('[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:%s,volume=-21dB,afade=t=in:d=1.5,afade=t=out:st=%s:d=2.5[mus0]' % (DUR, DUR-2.5))
f.append('[mus0][vozSC]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=350[mus]')
labels = []
for i, (t0, name, db, dmax, fo) in enumerate(EV):
    ch = f'[{i+2}:a]aresample=48000,aformat=channel_layouts=stereo'
    if dmax: ch += f',atrim=0:{dmax}'
    if fo and dmax: ch += f',afade=t=out:st={max(0,dmax-fo)}:d={fo}'
    ch += f',volume={db-5}dB,adelay={int(t0*1000)}|{int(t0*1000)}[s{i}]'
    f.append(ch); labels.append(f'[s{i}]')
f.append(f'{"".join(labels)}amix=inputs={len(labels)}:normalize=0:duration=longest,apad=whole_dur={DUR}[sfx0]')
f.append('[sfx0][vozSC2]sidechaincompress=threshold=0.02:ratio=4:attack=15:release=300[sfx]')
f.append(f'[vozA][mus][sfx]amix=inputs=3:normalize=0:duration=first,atrim=0:{DUR},loudnorm=I=-14:TP=-1.5:LRA=11[out]')
cmd += ['-filter_complex', ';'.join(f), '-map', '[out]', '-c:a', 'pcm_s16le', 'mezcla.wav']
subprocess.run(cmd, check=True)
