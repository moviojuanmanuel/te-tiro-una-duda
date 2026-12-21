# TTUD · Short 04 · mezcla (misma lógica que el Short 02)
import subprocess, sys
R = '/mnt/user-data/uploads/TE TIRO UNA DUDA/05_Recursos/'
S1 = R + 'SFX/short01/'; S2 = R + 'SFX/short02/'; S3 = R + 'SFX/short03/'
VOZ = R + 'Voz/short04/voz-short04-lionel-v1.mp3'
MUS = R + 'Musica/short02/space-cinematic-epic-233130.mp3'
MUS_IN = 0.0
DUR = 61.4
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ttd/work/mezcla4.wav'
EV = [
    (0.00, S2 + 'whoosh-cinematic-376875', -15, None, 0),
    (3.95, S2 + 'boom-03-294435', -14, None, 0),
    (5.70, S2 + 'whoosh-panning-620360', -17, 3.0, 1.0),
    (6.30, S2 + 'boom-645942', -15, 2.5, 1.0),
    (9.40, S2 + 'riser-414575', -18, 0.7, 0.2),
    (9.95, S1 + 'impacto-boom', -6, None, 0),
    (10.00, S2 + 'sub-drop-450456', -10, 4.0, 2.0),
    (16.20, S2 + 'whoosh-cinematic-376875', -18, None, 0),
    (16.25, S1 + 'viento-fuerte', -16, 6.2, 1.5),
    (19.10, S2 + 'braam-184276', -16, 3.4, 1.5),
    (22.40, S2 + 'apagon-386180', -16, 2.5, 1.0),
    (25.90, S2 + 'boom-03-294435', -18, None, 0),
    (27.65, S2 + 'whoosh-panning-620360', -18, 2.5, 1.0),
    (31.95, S2 + 'boom-645942', -13, 2.5, 1.0),
    (35.40, S2 + 'riser-414575', -20, 1.2, 0.4),
    (38.65, S2 + 'whoosh-cinematic-376875', -19, None, 0),
    (43.95, S2 + 'boom-03-294435', -14, None, 0),
    (47.70, S2 + 'riser-414575', -16, 1.9, 0.2),
    (49.55, S1 + 'impacto-boom', -10, None, 0),
    (51.65, S2 + 'boom-645942', -14, 2.5, 1.0),
    (53.30, S2 + 'whoosh-panning-620360', -17, 3.0, 1.0),
    (57.35, S2 + 'whoosh-cinematic-376875', -16, None, 0),
]
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', VOZ, '-ss', str(MUS_IN), '-i', MUS]
for e in EV: cmd += ['-i', e[1] + '.mp3']
f = []
f.append(f'[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={DUR}[voz]')
f.append('[voz]asplit=3[vozA][vozSC][vozSC2]')
vol = "volume='if(between(t,9.9,11.5),0.4,1)':eval=frame"
f.append(f'[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{DUR},asetpts=PTS-STARTPTS,{vol},volume=-16dB,'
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
