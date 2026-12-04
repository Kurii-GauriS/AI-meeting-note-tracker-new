

from importlib import import_module
import os
import re
from pathlib import Path

try:
    whisper = import_module("whisper")
except ModuleNotFoundError as exc:
    if exc.name != "whisper":
        raise
    raise SystemExit(
        "The Whisper package is missing. Install it with: "
        "python -m pip install openai-whisper"
    ) from exc

try:
    PlaintextParser = import_module("sumy.parsers.plaintext").PlaintextParser
    Tokenizer = import_module("sumy.nlp.tokenizers").Tokenizer
    LsaSummarizer = import_module("sumy.summarizers.lsa").LsaSummarizer
except (ModuleNotFoundError, ImportError):
    class _FallbackDocument:
        def __init__(self, text):
            self.sentences = [
                sentence.strip()
                for sentence in re.split(r"(?<=[.!?])\s+", text)
                if sentence.strip()
            ]

    class PlaintextParser:
        @classmethod
        def from_string(cls, text, tokenizer):
            parser = cls()
            parser.document = _FallbackDocument(text)
            return parser

    class Tokenizer:
        def __init__(self, language):
            self.language = language

    class LsaSummarizer:
        def __call__(self, document, sentences_count=4):
            sentences = document.sentences
            if len(sentences) <= sentences_count:
                return sentences

            words = re.findall(r"\b[a-zA-Z]{3,}\b", " ".join(sentences).lower())
            frequencies = {}
            for word in words:
                frequencies[word] = frequencies.get(word, 0) + 1

            ranked = []
            for index, sentence in enumerate(sentences):
                sentence_words = re.findall(r"\b[a-zA-Z]{3,}\b", sentence.lower())
                score = sum(frequencies.get(word, 0) for word in sentence_words)
                ranked.append((score, index, sentence))

            selected = sorted(ranked, reverse=True)[:sentences_count]
            return [item[2] for item in sorted(selected, key=lambda item: item[1])]

# ---------------------------
# 1. Audio files and output paths
# ---------------------------


audio_paths = [
    Path("audio/Hannah_Bahng_OLeander_Audio_(getmp3.pro).mp3"),
    Path("audio/English_Lecture.mp3"),
    Path("audio/Seungmin - BIRDS OF A FEATHER (Billie Eilish Cover) _ [SONG by] Ep.09(MP3_160K).mp3")
]


os.makedirs("transcripts", exist_ok=True)
os.makedirs("summaries", exist_ok=True)




# ---------------------------
# 2. Load Whisper model
# ---------------------------


print("Loading Whisper model...")


model = whisper.load_model("small")


print("Whisper model loaded successfully!")




# ---------------------------
# 3. Process each audio file
# ---------------------------


for audio_path in audio_paths:


    if not audio_path.exists():
        print(f"Audio file not found: {audio_path}")
        continue


    print(f"\nProcessing: {audio_path.name}")


    audio_name = audio_path.stem


    transcript_path = Path("transcripts") / f"{audio_name}_transcript.txt"


    summary_path = Path("summaries") / f"{audio_name}_summary.txt"




    # ---------------------------
    # 4. Transcribe audio
    # ---------------------------


    print("Transcribing audio...")


    result = model.transcribe(str(audio_path), fp16=False)


    print("Transcription completed!")




    # ---------------------------
    # 5. Save timestamped transcript
    # ---------------------------


    with open(transcript_path, "w", encoding="utf-8") as f:


        for segment in result["segments"]:


            start = segment["start"]
            end = segment["end"]
            text = segment["text"].strip()


            f.write(f"[{start:.2f}s - {end:.2f}s]\n")
            f.write(f"{text}\n\n")


    print(f"Transcript saved to: {transcript_path}")




    # ---------------------------
    # 6. Prepare text for summarization
    # ---------------------------


    clean_text = result["text"].strip()




    # ---------------------------
    # 7. Generate summary
    # ---------------------------


    if not clean_text:


        print("No transcription found. Cannot generate summary.")
        continue


    parser = PlaintextParser.from_string(
        clean_text,
        Tokenizer("english")
    )


    summarizer = LsaSummarizer()


    summary_sentences = list(
        summarizer(parser.document, sentences_count=4)
    )




    # ---------------------------
    # 8. Remove duplicate sentences
    # ---------------------------


    unique_sentences = []


    for sentence in summary_sentences:


        sentence_text = str(sentence).strip()


        if sentence_text.lower() not in [
            s.lower() for s in unique_sentences
        ]:
            unique_sentences.append(sentence_text)
# ---------------------------
# 9. Save summary
# ---------------------------

with open(summary_path, "w", encoding="utf-8") as f:

    for sentence in unique_sentences:

        formatted_sentence = sentence.replace(",", ",\n")

        f.write(formatted_sentence + "\n")


# ---------------------------
# 10. Display summary
# ---------------------------

print("\nSummary:\n")

for sentence in unique_sentences:
    print(sentence.replace(",", ",\n"))

print(f"\nSummary saved to: {summary_path}")

print("\n" + "=" * 50)


print("\nAll audio files processed!")
