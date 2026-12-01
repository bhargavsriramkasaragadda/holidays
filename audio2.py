import pypdf
import gtts
# from pypdf import PdfReader
# reader = PdfReader ("song.txt")



from gtts import gTTS
tts = gTTS('hello bhargav sri ram is trying to do all python projects alloted by vasu sir  good morning vasusir audio e book recorder projec is completed', lang='en')
tts. save('hello.mp3')