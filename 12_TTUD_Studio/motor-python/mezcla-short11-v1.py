# TTUD · Short 11 · mezcla (misma lógica que el Short 02)
import subprocess, sys
R = '/mnt/user-data/uploads/TE TIRO UNA DUDA/05_Recursos/'
S1 = R + 'SFX/short01/'; S2 = R + 'SFX/short02/'; S3 = R + 'SFX/short03/'
VOZ = R + 'Voz/short11/voz-short11-lionel-v1.mp3'
MUS = R + 'Musica/short02/cinematic-documentary-647427.mp3'
MUS_IN = 20.0
DUR = 51.7
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ttd/work/mezcla11.wav'
EV = [
    (0.00, S2 + 'reloj-lento-357979', -16, 4.6, 1.0),
    (4.60, S2 + 'bajo-agua-376890', -16, 9.2, 2.0),
    (5.00, S2 + 'boom-645942', -15, 2.0, 1.0),
    (13.80, S3 + 'burbujas-258281', -18, 5.0, 1.5),
    (17.30, S2 + 'boom-03-294435', -15, None, 0),
    (18.80, S3 + 'zumbido-71519', -14, 4.8, 1.0),
    (23.60, S1 + 'reloj-tic-tac', -16, 4.6, 0.8),
    (28.25, S2 + 'boom-645942', -14, 2.0, 1.0),
    (30.50, S2 + 'whoosh-panning-620360', -18, 2.5, 1.0),
    (35.50, S2 + 'whoosh-cinematic-376875', -19, None, 0),
    (39.30, S2 + 'reloj-lento-357979', -18, 5.5, 1.0),
    (43.00, S2 + 'boom-03-294435', -15, None, 0),
    (44.80, S2 + 'braam-184276', -16, 2.9, 1.5),
    (47.65, S2 + 'whoosh-cinematic-376875', -16, None, 0),
]
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', VOZ, '-ss', str(MUS_IN), '-i', MUS]
for e in EV: cmd += ['-i', e[1] + '.mp3']
f = []
f.append(f'[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={DUR}[voz]')
f.append('[voz]asplit=3[vozA][vozSC][vozSC2]')
vol = "volume='if(between(t,28.1,28.6),0.6,1)':eval=frame"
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
