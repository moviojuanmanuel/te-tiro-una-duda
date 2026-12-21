import bpy, sys, os
argv=sys.argv[sys.argv.index('--')+1:]
folder, nframes, out = argv[0], int(argv[1]), argv[2]
sc=bpy.data.scenes.new('enc'); bpy.context.window.scene=sc if bpy.context.window else None
sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=100
sc.render.fps=30; sc.frame_start=1; sc.frame_end=nframes
sc.view_settings.view_transform='Standard'
ed=sc.sequence_editor_create()
files=[f'f_{i:04d}.png' for i in range(1,nframes+1)]
st=ed.strips.new_image(name='seq', filepath=os.path.join(folder,files[0]), channel=1, frame_start=1)
for f in files[1:]: st.elements.append(f)
st.frame_final_duration=nframes
r=sc.render; r.use_sequencer=True
try: r.image_settings.media_type='VIDEO'
except Exception: pass
r.image_settings.file_format='FFMPEG'
r.ffmpeg.format='MPEG4'; r.ffmpeg.codec='H264'; r.ffmpeg.constant_rate_factor='PERC_LOSSLESS'; r.ffmpeg.ffmpeg_preset='GOOD'
r.filepath=out
bpy.ops.render.render(animation=True, scene=sc.name)
