\# Auto Video Translate Tool



\## Mục tiêu



Ứng dụng desktop Python cho phép:



1\. Dán URL Youtube

2\. Download video

3\. Tách audio

4\. Chuyển speech -> text

5\. Dịch sang tiếng Việt

6\. Sinh giọng đọc tiếng Việt

7\. Ghép lại video

8\. Xuất file MP4

9\. (Phase 2) Upload Youtube



Ưu tiên:



\- Miễn phí

\- Chạy được trên máy yếu

\- Dễ thay thế model

\- UI desktop hoàn chỉnh

\- Không phụ thuộc cloud bắt buộc



\---



\# Công nghệ



\## GUI



PySide6



Lý do:



\- Native desktop

\- Đã quen sử dụng

\- Dễ đóng gói exe



\---



\## Download Video



yt-dlp



Nhiệm vụ:



\- Download video Youtube

\- Download playlist

\- Chọn chất lượng



Module:



download/youtube\_downloader.py



\---



\## Audio Processing



FFmpeg



Nhiệm vụ:



\- Extract audio

\- Replace audio

\- Merge subtitle

\- Export MP4



Module:



video/ffmpeg\_processor.py



\---



\# STT (Speech To Text)



Thiết kế abstract:



```python

class STTEngine:

&#x20;   def transcribe(self, audio\_path):

&#x20;       raise NotImplementedError

```



\## Engine mặc định



Faster-Whisper



Model:



\- large-v3

\- medium

\- small



Ưu tiên:



medium



Lý do:



\- Chính xác

\- Chạy local

\- Không tốn phí



Module:



stt/faster\_whisper\_engine.py



\---



\# Translator



Interface:



```python

class Translator:

&#x20;   def translate(self, text):

&#x20;       raise NotImplementedError

```



\## Engine mặc định



Google Translate



Thư viện:



deep-translator



Module:



translator/google\_translator.py



\---



\# TTS



Interface:



```python

class TTSEngine:

&#x20;   def synthesize(self, text):

&#x20;       raise NotImplementedError

```



\## Engine 1



Edge TTS



Ưu điểm:



\- Free

\- Nhẹ

\- Giọng khá tự nhiên



Module:



tts/edge\_tts\_engine.py



\---



\## Engine 2



Kokoro



Ưu điểm:



\- Open source

\- Chất lượng cao



Module:



tts/kokoro\_engine.py



\---



\## Engine 3



Fish Speech



Ưu điểm:



\- Giọng rất thật



Nhược điểm:



\- Nặng



Module:



tts/fishspeech\_engine.py



\---



\# Subtitle



Định dạng:



SRT



Ví dụ:



00:00:01,000 --> 00:00:03,000



Hello world



Module:



subtitle/srt\_generator.py



\---



\# Video Merge



Input:



video.mp4

audio\_vi.wav



Output:



video\_vi.mp4



Module:



video/video\_builder.py



\---



\# Cấu trúc thư mục



src/



&#x20;   main.py



&#x20;   ui/

&#x20;       main\_window.py

&#x20;       settings\_dialog.py



&#x20;   workflow/

&#x20;       pipeline.py



&#x20;   download/

&#x20;       youtube\_downloader.py



&#x20;   stt/

&#x20;       base.py

&#x20;       faster\_whisper\_engine.py



&#x20;   translator/

&#x20;       base.py

&#x20;       google\_translator.py



&#x20;   tts/

&#x20;       base.py

&#x20;       edge\_tts\_engine.py

&#x20;       kokoro\_engine.py

&#x20;       fishspeech\_engine.py



&#x20;   subtitle/

&#x20;       srt\_generator.py



&#x20;   video/

&#x20;       ffmpeg\_processor.py

&#x20;       video\_builder.py



&#x20;   config/

&#x20;       settings.py



\---



\# Phase 1



MVP



\- Download Youtube

\- STT

\- Translate

\- TTS

\- Merge Video

\- Export MP4



\---



\# Phase 2



\- Upload Youtube

\- Auto title

\- Auto description

\- Queue nhiều video



\---



\# Phase 3



\- Scheduler

\- Playlist monitoring

\- RSS monitoring

\- Auto publish



\---



\# Điều quan trọng



Tất cả engine phải dùng interface.



Ví dụ:



```python

stt\_engine = FasterWhisperEngine()



tts\_engine = EdgeTTSEngine()

```



Sau này đổi thành:



```python

stt\_engine = OpenAIWhisper()



tts\_engine = FishSpeechEngine()

```



không phải sửa workflow.

