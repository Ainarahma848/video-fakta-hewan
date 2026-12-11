import subprocess, urllib.request, os
os.makedirs('output', exist_ok=True)
text='Tardigrade adalah hewan mikroskopis yang bisa bertahan di luar angkasa. Ia dapat hidup tanpa air bertahun-tahun dengan mengeringkan tubuhnya. Saat air kembali, tardigrade hidup lagi seperti tidak terjadi apa-apa.'
open('output/naskah.txt','w').write(text)
subprocess.check_call(['edge-tts','--voice','id-ID-ArdiNeural','--text',text,'--write-media','output/narasi.mp3','--write-subtitles','output/subtitle.srt'])
open('output/hewan.jpg','wb').write(urllib.request.urlopen(urllib.request.Request('https://upload.wikimedia.org/wikipedia/commons/thumb/2/2e/Water_bear.jpg/640px-Water_bear.jpg',headers={'User-Agent':'Mozilla/5.0'})).read())
subprocess.check_call(['ffmpeg','-y','-loop','1','-i','output/hewan.jpg','-i','output/narasi.mp3','-vf',"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,zoompan=z='min(zoom+0.0015,1.15)':d=750:s=1080x1920,subtitles=output/subtitle.srt:force_style='FontSize=18,PrimaryColour=&Hffffff,OutlineColour=&H000000,BorderStyle=1,Outline=2,Alignment=2,MarginV=120'",'-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-shortest','output/video-fakta-hewan.mp4'])
