import os
import subprocess

os.makedirs('output', exist_ok=True)
text = 'Tardigrade adalah hewan mikroskopis yang bisa bertahan di luar angkasa. Ia dapat hidup tanpa air bertahun-tahun dengan mengeringkan tubuhnya. Saat air kembali, tardigrade hidup lagi seperti tidak terjadi apa-apa.'
with open('output/naskah.txt', 'w') as f:
    f.write(text)
subprocess.check_call(['edge-tts', '--voice', 'id-ID-ArdiNeural', '--text', text, '--write-media', 'output/narasi.mp3', '--write-subtitles', 'output/subtitle.srt'])
background = 'gradients=s=1080x1920:r=30:c0=0x0b3d5c:c1=0x12836f:c2=0x66c7a3:c3=0x0b3d5c:nb_colors=4:speed=0.01'
title = "drawtext=text='TARDIGRADE':fontcolor=white:fontsize=110:x=(w-text_w)/2:y=260:box=1:boxcolor=black@0.35:boxborderw=30"
subtitles = "subtitles=output/subtitle.srt:force_style='FontSize=18,PrimaryColour=&Hffffff,OutlineColour=&H000000,BorderStyle=1,Outline=2,Alignment=2,MarginV=120'"
subprocess.check_call([
    'ffmpeg', '-y',
    '-f', 'lavfi', '-i', background,
    '-i', 'output/narasi.mp3',
    '-vf', f'{title},{subtitles}',
    '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
    '-c:a', 'aac', '-shortest', '-movflags', '+faststart',
    'output/video-fakta-hewan.mp4',
])
