import os
import subprocess

os.makedirs('output', exist_ok=True)
text = 'Tardigrade adalah hewan mikroskopis yang bisa bertahan di luar angkasa. Ia dapat hidup tanpa air bertahun-tahun dengan mengeringkan tubuhnya. Saat air kembali, tardigrade hidup lagi seperti tidak terjadi apa-apa.'
with open('output/naskah.txt', 'w') as f:
    f.write(text)
subprocess.check_call(['edge-tts', '--voice', 'id-ID-ArdiNeural', '--text', text, '--write-media', 'output/narasi.mp3'])
duration = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=noprint_wrappers=1:nokey=1', 'output/narasi.mp3']))
crossfade = 1.0
scene = (duration + 2 * crossfade) / 3
filters = []
for i in range(3):
    filters.append(f'[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,settb=AVTB,format=yuv420p[v{i}]')
filters.append(f'[v0][v1]xfade=transition=fade:duration={crossfade}:offset={scene - crossfade:.3f}[x1]')
filters.append(f'[x1][v2]xfade=transition=fade:duration={crossfade}:offset={2 * (scene - crossfade):.3f}[x2]')
title = "drawtext=text='TARDIGRADE':fontcolor=white:fontsize=110:x=(w-text_w)/2:y=260:box=1:boxcolor=black@0.35:boxborderw=30"
filters.append(f'[x2]{title},format=yuv420p[vout]')
inputs = []
for name in ('tardigrade1', 'tardigrade2', 'tardigrade3'):
    inputs += ['-loop', '1', '-framerate', '30', '-t', f'{scene:.3f}', '-i', f'assets/{name}.webp']
subprocess.check_call([
    'ffmpeg', '-y',
    *inputs,
    '-i', 'output/narasi.mp3',
    '-filter_complex', ';'.join(filters),
    '-map', '[vout]', '-map', '3:a',
    '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-shortest', '-movflags', '+faststart',
    'output/video-fakta-hewan.mp4',
])
