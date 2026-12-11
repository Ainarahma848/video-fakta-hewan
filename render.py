import os
import subprocess

os.makedirs('output', exist_ok=True)
text = 'Tardigrade adalah hewan mikroskopis yang bisa bertahan di luar angkasa. Ia dapat hidup tanpa air bertahun-tahun dengan mengeringkan tubuhnya. Saat air kembali, tardigrade hidup lagi seperti tidak terjadi apa-apa.'
with open('output/naskah.txt', 'w') as f:
    f.write(text)
subprocess.check_call(['edge-tts', '--voice', 'id-ID-ArdiNeural', '--text', text, '--write-media', 'output/narasi.mp3', '--write-subtitles', 'output/subtitle.srt'])
duration = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=noprint_wrappers=1:nokey=1', 'output/narasi.mp3']))
crossfade = 1.0
scene = (duration + 2 * crossfade) / 3
frames = int(scene * 30) + 1
motions = [
    ('min(zoom+0.0006,1.18)', '(iw-iw/zoom)*min(on/{frames},1)', '(ih-ih/zoom)/2'),
    ('if(eq(on,0),1.18,max(zoom-0.0006,1.02))', '(iw-iw/zoom)*(1-min(on/{frames},1))', '(ih-ih/zoom)*min(on/{frames},1)'),
    ('min(zoom+0.0006,1.18)', '(iw-iw/zoom)/2', '(ih-ih/zoom)*(1-min(on/{frames},1))'),
]
filters = []
for i, (zoom, x, y) in enumerate(motions):
    filters.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,zoompan=z='{zoom}':x='{x.format(frames=frames)}':y='{y.format(frames=frames)}':d={frames}:s=1080x1920:fps=30,trim=duration={scene:.3f},setpts=PTS-STARTPTS,fps=30,settb=AVTB,format=yuv420p[v{i}]")
filters.append(f'[v0][v1]xfade=transition=fade:duration={crossfade}:offset={scene - crossfade:.3f}[x1]')
filters.append(f'[x1][v2]xfade=transition=fade:duration={crossfade}:offset={2 * (scene - crossfade):.3f}[x2]')
title = "drawtext=text='TARDIGRADE':fontcolor=white:fontsize=110:x=(w-text_w)/2:y=260:box=1:boxcolor=black@0.35:boxborderw=30"
subtitles = "subtitles=output/subtitle.srt:force_style='FontSize=18,PrimaryColour=&Hffffff,OutlineColour=&H000000,BorderStyle=1,Outline=2,Alignment=2,MarginV=120'"
filters.append(f'[x2]{title},{subtitles},format=yuv420p[vout]')
subprocess.check_call([
    'ffmpeg', '-y',
    '-i', 'assets/tardigrade1.webp',
    '-i', 'assets/tardigrade2.webp',
    '-i', 'assets/tardigrade3.webp',
    '-i', 'output/narasi.mp3',
    '-filter_complex', ';'.join(filters),
    '-map', '[vout]', '-map', '3:a',
    '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-shortest', '-movflags', '+faststart',
    'output/video-fakta-hewan.mp4',
])
