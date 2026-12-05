# PDF to Audio (PDF-to-Audio-Exe)

**Python app that converts PDF text to MP3 · Aplikacja w Pythonie zamieniająca tekst z PDF na MP3**

[![License](https://img.shields.io/github/license/pi0trdotsys/PDF-to-Audio-Exe)](LICENSE)

PDF-to-Audio-Exe is a Python-based application designed to convert text from PDF files into MP3 audio files using text-to-speech (TTS) synthesis. This application can be used to listen to your PDFs, whether they are books, documents, or articles, by converting them into audio format. The project uses the PyPDF2 library for handling PDF files and pyttsx3 for offline TTS conversion. It's packaged as a standalone executable with PyInstaller for ease of use.

<div align="center">
    <img src="images/screenshot.png" alt="Application Screenshot 1" width="200" style="display: inline-block;"/>
    <img src="images/screenshot_2.png" alt="Application Screenshot 2" width="300" style="display: inline-block;"/>
</div>

## Features

- Convert any PDF file to audio in MP3 format.
- Two front ends: a console version (`PDFtoAudio`) and a Tkinter GUI version (`PDFtoAudioGUI`) with a file picker.
- Offline text-to-speech via pyttsx3.
- Prebuilt Windows executables (built with PyInstaller) are included in the repository.

## Tech stack

- Python 3.x
- PyPDF2 (reads PDF text)
- pyttsx3 (offline TTS, writes the MP3)
- Tkinter (GUI version)
- PyInstaller (`.spec` files and prebuilt `.exe` files are in the repo)

## Getting started

Clone this repository:

```bash
git clone https://github.com/pi0trdotsys/PDF-to-Audio-Exe.git
cd PDF-to-Audio-Exe
```

### Run the executables

The repository contains `PDFtoAudio.exe` (console) and `PDFtoAudioGUI.exe` (GUI) in the root folder.

For the console version, place the PDF file you want to convert in the same directory as the executable and run it; it asks for the PDF file name (without extension) and saves the MP3 next to it:

```bash
./PDFtoAudio.exe
```

The GUI version opens a file dialog; the MP3 is saved in the same directory as the selected PDF.

### Run from source

```bash
pip install -r requirements.txt
python PDFtoAudio/PDFtoAudio.py       # console version
python PDFtoAudioGUI/PDFtoAudioGUI.py # GUI version
```

## Project status

Stable / low activity

## License

MIT — see [LICENSE](LICENSE).
