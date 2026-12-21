# TTUD · Short 03 · mezcla (misma lógica que el Short 02)
import subprocess, sys
R = '/mnt/user-data/uploads/TE TIRO UNA DUDA/05_Recursos/'
S2 = R + 'SFX/short02/'; S3 = R + 'SFX/short03/'
VOZ = R + 'Voz/short03/voz-short03-lionel-v1-toma1.mp3'
MUS = R + 'Musica/short02/atmospheric-cinematic-626201.mp3'
MUS_IN = 6.0
DUR = 60.0
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ttd/work/mezcla3.wav'
EV = [
    (0.00, S2 + 'whoosh-cinematic-376875', -16, None, 0),
    (3.85, S2 + 'boom-03-294435', -14, None, 0),
    (5.70, S2 + 'whoosh-panning-620360', -17, 3.0, 1.0),
    (7.55, S2 + 'boom-645942', -10, 3.0, 1.5),
    (11.85, S3 + 'descompresion-329819', -8, None, 0),
    (12.00, S3 + 'hervor-229209', 4, 5.8, 1.0),
    (17.80, S2 + 'whoosh-cinematic-376875', -18, None, 0),
    (22.35, S3 + 'burbujas-258281', -14, 3.1, 0.8),
    (25.50, S2 + 'whoosh-cinematic-376875', -18, None, 0),
    (26.40, S2 + 'latido-372487', -12, 4.6, 0.6),
    (27.50, S3 + 'zumbido-71519', -10, 3.8, 0.5),
    (31.20, S2 + 'sub-drop-450456', -12, 4.0, 1.5),
    (31.90, S2 + 'viento-frio-482876', -24, 6.4, 2.0),
    (38.30, S2 + 'braam-184276', -14, 4.0, 1.5),
    (38.40, S3 + 'proyector-26188', 12, 10.2, 0.6),
    (44.75, S3 + 'hervor-229209', 0, 3.8, 0.8),
    (48.55, S2 + 'boom-03-294435', -14, None, 0),
    (48.60, S2 + 'whoosh-panning-620360', -16, 4.0, 1.5),
    (54.15, S2 + 'boom-03-294435', -16, None, 0),
    (56.05, S2 + 'whoosh-cinematic-376875', -18, None, 0),
]
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', VOZ, '-ss', str(MUS_IN), '-i', MUS]
for e in EV: cmd += ['-i', e[1] + '.mp3']
f = []
f.append(f'[0:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={DUR}[voz]')
f.append('[voz]asplit=3[vozA][vozSC][vozSC2]')
vol = "volume='if(lt(t,29.6),1,if(lt(t,31.95),max(0.15,1-(t-29.6)/1.2),if(lt(t,33.5),0.15+(t-31.95)/1.8,1)))':eval=frame"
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
