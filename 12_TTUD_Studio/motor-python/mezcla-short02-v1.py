# TTUD · Short 02 · mezcla: voz arriba de todo, música con ducking y huecos, SFX grabados (Pixabay)
import subprocess, sys
R = '/mnt/user-data/uploads/TE TIRO UNA DUDA/05_Recursos/'
S = R + 'SFX/short02/'
VOZ = R + 'Voz/short02/voz-short02-lionel-v1.mp3'
MUS = R + 'Musica/short02/space-ambient-638873.mp3'
MUS_IN = 12.0
DUR = 74.5
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ttd/work/mezcla.wav'
# (inicio, archivo, dB, recorte_s o None, fade_out_s)
EV = [
    (0.00, 'whoosh-cinematic-376875', -16, None, 0),
    (3.55, 'apagon-386180', -9, None, 0),
    (3.80, 'sub-drop-450456', -12, 4.0, 1.5),
    (4.85, 'whoosh-panning-620360', -16, 3.0, 1.0),
    (6.10, 'reloj-lento-357979', -22, 6.4, 1.0),
    (12.45, 'whoosh-cinematic-376875', -18, None, 0),
    (18.74, 'riser-414575', -13, 3.0, 0.1),
    (19.75, 'reloj-lento-357979', -15, 1.97, 0.05),
    (21.70, 'boom-645942', -6, 5.0, 2.0),
    (21.70, 'apagon-7103', -12, None, 0),
    (24.05, 'whoosh-cinematic-376875', -20, None, 0),
    (26.15, 'apagon-386180', -13, None, 0),
    (28.55, 'whoosh-panning-620360', -12, 5.0, 1.5),
    (28.85, 'boom-03-294435', -14, None, 0),
    (30.80, 'whoosh-cinematic-376875', -18, None, 0),
    (33.55, 'viento-frio-482876', -19, 8.0, 2.0),
    (35.45, 'hielo-congelando-445024', -2, None, 0),
    (35.58, 'boom-03-294435', -16, None, 0),
    (39.10, 'hielo-cruje-445027', -14, 2.8, 0.8),
    (39.38, 'boom-03-294435', -15, None, 0),
    (41.35, 'whoosh-cinematic-376875', -20, None, 0),
    (46.25, 'boom-03-294435', -18, None, 0),
    (48.45, 'hielo-cruje-445027', -12, 3.6, 1.0),
    (52.20, 'bajo-agua-376890', -16, 4.3, 1.2),
    (55.66, 'braam-184276', -12, 4.0, 1.5),
    (56.60, 'latido-372487', -16, 1.6, 0.4),
    (58.00, 'cueva-gotas-114694', -12, 1.9, 0.5),
    (62.50, 'boom-645942', -12, 3.0, 1.5),
    (62.50, 'viento-frio-482876', -22, 2.2, 0.8),
    (64.50, 'whoosh-panning-620360', -15, 3.0, 1.0),
    (67.55, 'whoosh-cinematic-376875', -18, None, 0),
    (70.60, 'boom-03-294435', -15, None, 0),
    (70.65, 'whoosh-cinematic-376875', -18, None, 0),
]
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', VOZ, '-ss', str(MUS_IN), '-i', MUS]
for e in EV: cmd += ['-i', S + e[1] + '.mp3']
f = []
f.append(f'[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={DUR}[voz]')
f.append('[voz]asplit=3[vozA][vozSC][vozSC2]')
# música: hueco total en «noche» (21.70–23.2) y vuelta suave; sube un poco en «tranqui»
vol = ("volume='if(lt(t,21.70),1,if(lt(t,23.2),0.0,if(lt(t,25.0),(t-23.2)/1.8,if(lt(t,64.6),1,1.25))))':eval=frame")
f.append(f'[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{DUR},asetpts=PTS-STARTPTS,{vol},volume=-17dB,'
         f'afade=t=in:d=1.0,afade=t=out:st={DUR-2.5}:d=2.5[mus0]')
f.append('[mus0][vozSC]sidechaincompress=threshold=0.04:ratio=4:attack=25:release=400[mus]')
labels = []
for i, (t0, name, db, dmax, fo) in enumerate(EV):
    ch = f'[{i+2}:a]aresample=48000,aformat=channel_layouts=stereo'
    if dmax: ch += f',atrim=0:{dmax}'
    if fo and dmax: ch += f',afade=t=out:st={max(0, dmax-fo)}:d={fo}'
    ch += f',volume={db}dB,adelay={int(t0*1000)}|{int(t0*1000)}[s{i}]'
    f.append(ch); labels.append(f'[s{i}]')
f.append(f'{"".join(labels)}amix=inputs={len(labels)}:normalize=0:duration=longest,apad=whole_dur={DUR}[sfx0]')
f.append('[sfx0][vozSC2]sidechaincompress=threshold=0.03:ratio=3:attack=15:release=300[sfx]')
f.append(f'[vozA][mus][sfx]amix=inputs=3:normalize=0:duration=first,atrim=0:{DUR},'
         f'afade=t=out:st={DUR-0.4}:d=0.4,loudnorm=I=-14:TP=-1.5:LRA=11[out]')
cmd += ['-filter_complex', ';'.join(f), '-map', '[out]', '-ar', '48000', '-c:a', 'pcm_s16le', OUT]
subprocess.run(cmd, check=True)
print('ok', OUT)
