<div align="center">

# PDF to Audio

**Turns the text of a PDF into an audio file, so you can listen to a document instead of reading it.**

🇬🇧 English · [🇵🇱 Polski](README.pl.md)

[![CI](https://github.com/pi0trdotsys/PDF-to-Audio-Exe/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/PDF-to-Audio-Exe/actions/workflows/ci.yml)
![Windows](https://img.shields.io/badge/platform-Windows-0078D4)
[![License](https://img.shields.io/github/license/pi0trdotsys/PDF-to-Audio-Exe)](LICENSE)

[**Download for Windows**](https://github.com/pi0trdotsys/PDF-to-Audio-Exe/raw/main/PDFtoAudioGUI.exe) · [Report a problem](https://github.com/pi0trdotsys/PDF-to-Audio-Exe/issues)

</div>

PDF to Audio reads a book, document or article with the voice built into your system and saves the recording next to the PDF. It works offline, so the document never leaves your computer. There is a small window version and a console version, both also as ready-made Windows programs that do not need Python.

## Screenshots

| Choose a PDF | The audio file is ready |
|:---:|:---:|
| <img src="images/en/screenshot.png" width="360" alt="Small window called PDF to Audio Converter with one button: Select PDF and Convert to Audio"> | <img src="images/en/screenshot_2.png" width="300" alt="Message: the text has been saved as an .mp3 file in the same directory as the PDF file"> |

The screenshots show the program on a Mac with a sample file. On Windows the window looks like other Windows programs.

## Features

- **Any PDF with text:** books, documents and articles, with all pages in one audio file.
- **Two versions:** a window with one button and a file picker (`PDFtoAudioGUI`), and a console program that asks for the file name (`PDFtoAudio`).
- **Offline speech:** pyttsx3 uses the voice installed in your system, so you need no account and no internet connection.
- **Easy to find:** the audio file has the same name as the PDF and is saved in the same folder.
- **Clear messages:** the program tells you when the file is ready or when the PDF has no text to read.
- **Polish and English:** the program follows your system language. Change it with the small switch in the window, or with `--lang pl` or `--lang en` in the console.
- **Ready-made Windows programs:** the `.exe` files were built with PyInstaller and are part of this repository.

## Getting started

### Install

On Windows download one file and run it. Nothing has to be installed.

| Version | File |
|---|---|
| Window | [`PDFtoAudioGUI.exe`](https://github.com/pi0trdotsys/PDF-to-Audio-Exe/raw/main/PDFtoAudioGUI.exe) (31 MB) |
| Console | [`PDFtoAudio.exe`](https://github.com/pi0trdotsys/PDF-to-Audio-Exe/raw/main/PDFtoAudio.exe) (28 MB) |

### Run from source

```bash
git clone https://github.com/pi0trdotsys/PDF-to-Audio-Exe.git
cd PDF-to-Audio-Exe
pip install -r requirements.txt
python PDFtoAudioGUI/PDFtoAudioGUI.py   # window version
python PDFtoAudio/PDFtoAudio.py         # console version
```

## Usage

**Window version:** click **Select PDF and Convert to Audio** and choose a file. A message appears when the audio file is ready.

**Console version:** put the PDF in the same folder as the program, open a terminal there and run:

```bash
./PDFtoAudio.exe
```

Type the name of the PDF without the extension. The audio file is saved next to it.

## Tech stack

- Python 3
- PyPDF2 (reads the text from the PDF)
- pyttsx3 (offline text-to-speech, saves the audio file)
- Tkinter (window version)
- PyInstaller (the `.spec` files are next to the source code)

## Development

Each version is a single file: `PDFtoAudioGUI/PDFtoAudioGUI.py` and `PDFtoAudio/PDFtoAudio.py`. The texts of both, in English and Polish, are in `i18n.py`. GitHub Actions checks the syntax on every pull request (`python -m compileall`) and runs the tests:

```bash
python -m unittest discover -s tests
```

The tests cover the texts and the choice of language. They do not check the speech itself.

## Project status

Stable, with low activity. Known limitations:

- **The audio is not a real MP3.** The file name ends in `.mp3`, but the Windows speech engine writes WAV audio into it. If a player refuses the file, change the extension to `.wav`.
- **The ready-made `.exe` files are in English only.** They were built before the program got its Polish interface and start screen. For now both work in the version run from source.
- Scanned pages without a text layer cannot be read.
- The program uses the default system voice at a fixed speed. Set a voice in the language of the document first.
- The window does not respond until the conversion ends.
- It is meant for Windows. On macOS the conversion never ends and no file appears, because the speech engine of macOS does not accept a file name that ends in `.mp3`.

## License

MIT, see [LICENSE](LICENSE).
