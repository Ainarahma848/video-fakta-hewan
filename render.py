import os
import subprocess

os.makedirs('output', exist_ok=True)
text = 'Tardigrade adalah hewan mikroskopis yang bisa bertahan di luar angkasa. Ia dapat hidup tanpa air bertahun-tahun dengan mengeringkan tubuhnya. Saat air kembali, tardigrade hidup lagi seperti tidak terjadi apa-apa.'
with open('output/naskah.txt', 'w') as f:
    f.write(text)
subprocess.check_call(['edge-tts', '--voice', 'id-ID-ArdiNeural', '--text', text, '--write-media', 'output/narasi.mp3', '--write-subtitles', 'output/subtitle.srt'])
background = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,zoompan=z='min(zoom+0.0005,1.15)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=900:s=1080x1920:fps=30"
title = "drawtext=text='TARDIGRADE':fontcolor=white:fontsize=110:x=(w-text_w)/2:y=260:box=1:boxcolor=black@0.35:boxborderw=30"
subtitles = "subtitles=output/subtitle.srt:force_style='FontSize=18,PrimaryColour=&Hffffff,OutlineColour=&H000000,BorderStyle=1,Outline=2,Alignment=2,MarginV=120'"
subprocess.check_call([
    'ffmpeg', '-y',
    '-i', 'assets/tardigrade.webp',
    '-i', 'output/narasi.mp3',
    '-vf', f'{background},{title},{subtitles}',
    '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-shortest', '-movflags', '+faststart',
    'output/video-fakta-hewan.mp4',
])
