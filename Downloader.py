import yt_dlp
from imageio_ffmpeg import get_ffmpeg_exe

print("Digite a url do vídeo que deseja baixar: ")
url = input()
print("Digite 1 se quer qualidade BAIXA\nDigite 2 se quer qualidade MÉDIA\nDigite 3(ou outro) se quer qualidade ALTA: ")
qualidade = input()
ydl_opts = {}
if qualidade == "1":
    ydl_opts = {
        'format': '/mp4/worstaudio/worst',
        'outtmpl': '%(title)s.%(ext)s',
    }
elif qualidade == "2":
    ydl_opts = {
        'format': 'mp4/bestaudio/best',
        'outtmpl': '%(title)s.%(ext)s',
    }
else:
    ydl_opts = {
        'format': 'mp4/bestaudio/best',
        'outtmpl': '%(title)s.%(ext)s',
    }

with yt_dlp.YoutubeDL(ydl_opts) as Baixador:
    Baixador.download([url])
    print("Download concluído!")
    