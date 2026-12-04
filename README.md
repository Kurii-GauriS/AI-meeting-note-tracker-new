# 🎙️ AI Meeting & Lecture Note Taker


An AI-powered Python application that converts audio recordings into **timestamped transcripts** and generates automatic text summaries using Natural Language Processing (NLP).


Built with [OpenAI Whisper](https://github.com/openai/whisper) for speech recognition and [Sumy](https://github.com/miso-belica/sumy) for text summarization.


## ✨ Features


- 🎧 **Audio Transcription:** Converts audio recordings into text using Whisper.
- ⏱️ **Timestamped Transcripts:** Displays the start and end time of each transcribed segment.
- 🧠 **Automatic Summarization:** Generates concise summaries using Sumy's LSA summarization algorithm.
- 📁 **Organized Output:** Saves transcripts and summaries in separate folders.
- 💻 **Local Processing:** Runs locally without requiring an external AI API key.
- 🎵 **MP3 Support:** Processes MP3 audio files through FFmpeg.


## 🛠️ Tech Stack


| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenAI Whisper | Speech recognition and transcription |
| FFmpeg | Audio processing |
| Sumy | Text summarization |
| NLTK | Natural Language Processing |
| PyTorch | Deep learning framework used by Whisper |


## 📂 Project Structure


```text
AI-Meeting-Note-Taker/
│
├── app.py
├── audio/
│   └── English_Lecture.mp3
│
├── transcripts/
│   └── English_Lecture_transcript.txt
│
├── summaries/
│   └── English_Lecture_summary.txt
│
├── requirements.txt
├── .gitignore
└── README.md
```


> The `venv/` directory is excluded from version control using `.gitignore`. Generated transcript and summary files are created when the application runs.


## ⚙️ Installation & Setup


### 1. Clone the repository


```bash
git clone https://github.com/Kurii-GauriS/AI-Meeting-Lecture-Note-Taker 1.git
cd AI-Meeting-Lecture-Note-Taker
```


### 2. Create a virtual environment


```bash
python -m venv venv
```


Activate it on Windows:


```bash
venv\Scripts\activate
```


### 3. Install dependencies


```bash
pip install -r requirements.txt
```


### 4. Install FFmpeg


Whisper requires FFmpeg to process audio files.


- Download FFmpeg from [ffmpeg.org](https://ffmpeg.org/download.html).
- Add the FFmpeg `bin` directory to your system PATH.
- Verify the installation:


```bash
ffmpeg -version
```


### 5. Add your audio file


Place your audio recording inside the `audio/` directory.


Make sure the filename and extension match the audio path configured in `app.py`.


### 6. Run the application


```bash
python app.py
```


The application will transcribe the audio and generate a summary.


## 📊 Example Output


### 📝 Timestamped Transcript


```text
[0.00s - 4.50s]
Hello everyone, today's meeting starts now.


[4.50s - 10.20s]
We will discuss project deadlines.
```


### 🧠 Generated Summary


```text
Today's meeting focuses on project deadlines
and planning.
```


*The above is an illustrative example of the output format.*


## 🚀 How It Works


1. The user places an audio file in the `audio/` folder.
2. Whisper processes the audio and generates a transcription.
3. The application extracts individual segments and their timestamps.
4. The transcribed text is passed to the Sumy summarizer.
5. The generated transcript and summary are saved in their respective folders.


## 💡 Potential Use Cases


- 🎓 Lecture transcription and study notes
- 🏢 Meeting documentation
- 🎤 Interview transcription
- 📚 Educational content and revision material


## 🔮 Future Improvements


- 🌐 Web interface using Streamlit
- 📄 Export transcripts and summaries to PDF or Word
- 👥 Speaker identification (speaker diarization)
- 🔊 Real-time audio transcription
- 🧠 More advanced AI-powered summarization
- 🎨 Improved user interface and audio file selection


## 🎵 Development Note


For testing this project, I used one of my favourite songs, **OLeander by Hannah Bahng**. ❤️⭐


It was a fun way to experiment with audio transcription and see how Whisper handles music.


*Note: Speech recognition models may not accurately transcribe sung vocals or lyrics.*


## 👩‍💻 Author


**Gauri Sangare**


[GitHub Profile](https://github.com/Kurii-GauriS)


---


⭐ If you find this project interesting, feel free to explore the repository!

