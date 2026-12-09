from abc import ABC, abstractmethod

class File(ABC):
    @abstractmethod
    def open(self):
        pass
    @abstractmethod
    def get_file_info(self):
        pass

class TextFile(File):
    def open(self):
        print("Hi, I'm a text file")
    def get_file_info(self):
        print("15chs, 09.12.2026")

class ImageFile(File):
    def open(self):
        print("Image")
    def get_file_info(self):
        print("212kb, 09.12.2026")

class AudioFile(File):
    def open(self):
        print("Playing: Anxiety - NEFFEX.mp3")
    def get_file_info(self):
        print("7,25mb, 25.09.2025")

class VideoFile(File):
    def open(self):
        print("video")
    def get_file_info(self):
        print("212mb, 09.12.2026")

text1 = TextFile()
picture1 = ImageFile()
audio1 = AudioFile()
video1 = VideoFile()

files = [text1, picture1, audio1, video1]

for file in files:
    file.open()
    file.get_file_info()

class ArchiveFile(File):
    def open(self):
        print("archive")

try:
    archive1 = ArchiveFile()
except TypeError as e:
    print(e)
    print("Объект не создается, потому что дочерний класс должен иметь те же методы что и абстрактный")

try:
    file1 = File()
except TypeError as e:
    print(e)
    print("Объект не создается, потому что абстрактный класс просто шаблон, в котором методы не реализованы")