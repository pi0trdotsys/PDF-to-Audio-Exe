<div align="center">

# PDF to Audio

**Zamienia tekst z PDF-a na plik dźwiękowy, więc dokumentu możesz posłuchać, zamiast go czytać.**

[🇬🇧 English](README.md) · 🇵🇱 Polski

[![CI](https://github.com/pi0trdotsys/PDF-to-Audio-Exe/actions/workflows/ci.yml/badge.svg)](https://github.com/pi0trdotsys/PDF-to-Audio-Exe/actions/workflows/ci.yml)
![Windows](https://img.shields.io/badge/platform-Windows-0078D4)
[![License](https://img.shields.io/github/license/pi0trdotsys/PDF-to-Audio-Exe)](LICENSE)

[**Pobierz na Windows**](https://github.com/pi0trdotsys/PDF-to-Audio-Exe/raw/main/PDFtoAudioGUI.exe) · [Zgłoś problem](https://github.com/pi0trdotsys/PDF-to-Audio-Exe/issues)

</div>

PDF to Audio czyta książkę, dokument lub artykuł głosem wbudowanym w system i zapisuje nagranie obok pliku PDF. Działa bez internetu, więc dokument nie opuszcza Twojego komputera. Jest wersja z małym oknem i wersja konsolowa, obie także jako gotowe programy dla Windowsa, które nie wymagają Pythona.

## Zrzuty ekranu

| Wybierz PDF | Nagranie jest gotowe |
|:---:|:---:|
| <img src="images/pl/screenshot.png" width="360" alt="Małe okno z jednym przyciskiem: Wybierz PDF i zamień na dźwięk"> | <img src="images/pl/screenshot_2.png" width="300" alt="Komunikat: tekst zapisano jako plik .mp3 w tym samym folderze co PDF"> |

Zrzuty pokazują program na Macu, z przykładowym plikiem. Na Windowsie okno wygląda jak w innych programach tego systemu.

## Funkcje

- **Każdy PDF z tekstem:** książki, dokumenty i artykuły, ze wszystkimi stronami w jednym nagraniu.
- **Dwie wersje:** okno z jednym przyciskiem i wyborem pliku (`PDFtoAudioGUI`) oraz program konsolowy, który pyta o nazwę pliku (`PDFtoAudio`).
- **Mowa bez internetu:** pyttsx3 używa głosu zainstalowanego w systemie, więc nie potrzebujesz konta ani połączenia z siecią.
- **Łatwo znaleźć wynik:** nagranie ma tę samą nazwę co PDF i trafia do tego samego folderu.
- **Jasne komunikaty:** program mówi, kiedy plik jest gotowy albo że w PDF-ie nie ma tekstu do przeczytania.
- **Po polsku i po angielsku:** program mówi w języku systemu. W oknie zmienisz go małym przełącznikiem, a w konsoli opcją `--lang pl` lub `--lang en`.
- **Gotowe programy dla Windowsa:** pliki `.exe` powstały w PyInstallerze i są częścią tego repozytorium.

## Jak zacząć

### Instalacja

Na Windowsie pobierz jeden plik i go uruchom. Niczego nie trzeba instalować.

| Wersja | Plik |
|---|---|
| Okienkowa | [`PDFtoAudioGUI.exe`](https://github.com/pi0trdotsys/PDF-to-Audio-Exe/raw/main/PDFtoAudioGUI.exe) (31 MB) |
| Konsolowa | [`PDFtoAudio.exe`](https://github.com/pi0trdotsys/PDF-to-Audio-Exe/raw/main/PDFtoAudio.exe) (28 MB) |

### Uruchomienie ze źródeł

```bash
git clone https://github.com/pi0trdotsys/PDF-to-Audio-Exe.git
cd PDF-to-Audio-Exe
pip install -r requirements.txt
python PDFtoAudioGUI/PDFtoAudioGUI.py   # wersja okienkowa
python PDFtoAudio/PDFtoAudio.py         # wersja konsolowa
```

## Obsługa

**Wersja okienkowa:** kliknij **Wybierz PDF i zamień na dźwięk** i wybierz plik. Gdy nagranie będzie gotowe, pojawi się komunikat.

**Wersja konsolowa:** połóż PDF w tym samym folderze co program, otwórz tam terminal i uruchom:

```bash
./PDFtoAudio.exe
```

Wpisz nazwę PDF-a bez rozszerzenia. Nagranie zapisze się obok niego.

## Technologie

- Python 3
- PyPDF2 (czyta tekst z PDF-a)
- pyttsx3 (zamienia tekst na mowę bez internetu i zapisuje nagranie)
- Tkinter (wersja okienkowa)
- PyInstaller (pliki `.spec` leżą obok kodu)

## Dla deweloperów

Każda wersja to jeden plik: `PDFtoAudioGUI/PDFtoAudioGUI.py` i `PDFtoAudio/PDFtoAudio.py`. Teksty obu w języku polskim i angielskim są w `i18n.py`. GitHub Actions sprawdza składnię w każdym pull requeście (`python -m compileall`) i uruchamia testy:

```bash
python -m unittest discover -s tests
```

Testy obejmują teksty i wybór języka. Samej mowy nie sprawdzają.

## Status projektu

Stabilny, zmiany są rzadkie. Znane ograniczenia:

- **Nagranie nie jest prawdziwym MP3.** Nazwa pliku kończy się na `.mp3`, ale silnik mowy Windowsa zapisuje w nim dźwięk WAV. Jeśli odtwarzacz odrzuci plik, zmień rozszerzenie na `.wav`.
- **Gotowe pliki `.exe` są tylko po angielsku.** Powstały, zanim program dostał polski interfejs i ekran startowy. Obie nowości działają na razie w wersji ze źródeł.
- Skanów bez warstwy tekstowej nie da się przeczytać.
- Program używa domyślnego głosu systemu i stałego tempa. Najpierw ustaw głos w języku dokumentu.
- Okno nie reaguje, dopóki zamiana się nie skończy.
- Program jest przeznaczony dla Windowsa. Na macOS zamiana nigdy się nie kończy i plik nie powstaje, bo silnik mowy tego systemu nie przyjmuje nazwy pliku z końcówką `.mp3`.

## Licencja

MIT, zobacz [LICENSE](LICENSE).
