import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "PDFtoAudioGUI")]

import i18n

try:
    import tkinter as tk
    import PDFtoAudioGUI as gui
except ImportError:  # Python built without Tk
    tk = None

CONSOLE = ROOT / "PDFtoAudio" / "PDFtoAudio.py"
PROGRAMS = CONSOLE, ROOT / "PDFtoAudioGUI" / "PDFtoAudioGUI.py"

# Small stand-ins for the two libraries, so the tests need no speech engine
PYPDF2 = """
class PdfReader:
    def __init__(self, path):
        self.pages = [self]
    def extract_text(self):
        return "Hello"
"""
PYTTSX3 = """
class init:
    def setProperty(self, name, value): pass
    def save_to_file(self, text, path): open(path, "w").close()
    def runAndWait(self): pass
"""


class TemporarySettings(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.settings = self.folder / "settings" / "settings.json"
        for name, value in (("settings_path", str(self.settings)), ("system_language", "en")):
            patcher = mock.patch.object(i18n, name, return_value=value)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.addCleanup(i18n.set_language, "en")


class DictionaryTests(unittest.TestCase):
    def test_every_text_is_complete_in_both_languages(self):
        for key, texts in i18n.TEXTS.items():
            with self.subTest(key):
                self.assertEqual(set(texts), set(i18n.LANGUAGES))
                self.assertTrue(all(text.strip() for text in texts.values()))
                fields = [sorted(re.findall(r"\{\w*\}", text)) for text in texts.values()]
                self.assertEqual(fields[0], fields[1])

    def test_every_text_is_used_and_exists(self):
        code = "".join(path.read_text(encoding="utf-8") for path in PROGRAMS)
        self.assertEqual(set(re.findall(r'\bt\("(\w+)"', code)), set(i18n.TEXTS))

    def test_no_polish_letters_outside_the_dictionary(self):
        for path in PROGRAMS:
            code = path.read_text(encoding="utf-8")
            self.assertEqual(re.findall("[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]", code), [], path.name)


class LanguageTests(TemporarySettings):
    def test_choice_is_saved_and_a_broken_file_means_the_system_language(self):
        self.assertEqual(i18n.load_choice(), "auto")
        i18n.save_choice("pl")
        self.assertEqual(i18n.load_choice(), "pl")
        for content in ("", "[]", '{"language": "de"}'):
            self.settings.write_text(content)
            self.assertEqual(i18n.load_choice(), "auto")

    def test_system_language(self):
        for lang, expected in (("pl_PL.UTF-8", "pl"), ("de_DE.UTF-8", "en"), ("C.UTF-8", "en")):
            environment = {"LANG": lang}
            code = "import sys; sys.platform = 'linux'; import i18n; print(i18n.system_language())"
            result = subprocess.run([sys.executable, "-c", code], cwd=ROOT, env=environment,
                                    capture_output=True, text=True, check=True)
            self.assertEqual(result.stdout.strip(), expected)


class ConsoleTests(TemporarySettings):
    def run_console(self, name, *options):
        for module, code in (("PyPDF2", PYPDF2), ("pyttsx3", PYTTSX3)):
            (self.folder / f"{module}.py").write_text(code)
        (self.folder / "sample.pdf").touch()
        environment = {**os.environ, "PYTHONPATH": str(self.folder), "PYTHONIOENCODING": "utf-8"}
        result = subprocess.run([sys.executable, CONSOLE, *options], input=name, cwd=self.folder,
                                env=environment, capture_output=True, encoding="utf-8", check=True)
        return result.stdout

    def test_messages_follow_the_language_option(self):
        self.assertIn("The text has been saved as sample.wav", self.run_console("sample", "--lang", "en"))
        self.assertIn("Tekst zapisano jako sample.wav", self.run_console("sample", "--lang", "pl"))
        self.assertIn("nie ma pliku „other.pdf”", self.run_console("other", "--lang", "pl"))
        self.assertTrue((self.folder / "sample.wav").exists())


@unittest.skipIf(tk is None, "tkinter is not installed")
class WindowTests(TemporarySettings):
    def setUp(self):
        super().setUp()
        try:
            self.root = tk.Tk()
        except tk.TclError as error:
            self.skipTest(f"no display: {error}")
        self.addCleanup(self.root.destroy)
        gui.build_window(self.root)

    def widget(self, kind):
        return next(w for w in self.root.winfo_children() if type(w) is kind)

    def test_switch_changes_the_window_at_once_and_is_remembered(self):
        button, switch = self.widget(tk.Button), self.widget(gui.LanguageSwitch)
        self.assertEqual(button.cget("text"), "Select PDF and Convert to Audio")
        self.root.update()
        switch.labels["pl"].event_generate("<Button-1>")
        self.assertEqual(button.cget("text"), "Wybierz PDF i zamień na dźwięk")
        self.assertEqual(self.root.title(), "Konwerter PDF na dźwięk")
        self.assertEqual(json.loads(self.settings.read_text()), {"language": "pl"})

    def test_everything_fits_in_both_languages(self):
        button, switch = self.widget(tk.Button), self.widget(gui.LanguageSwitch)
        for language in i18n.LANGUAGES:
            switch.show(language)
            self.root.update()
            self.assertLessEqual(button.winfo_reqwidth(), 300)
            self.assertLessEqual(switch.winfo_y() + switch.winfo_height(), button.winfo_y())

    def test_message_boxes_follow_the_language(self):
        i18n.set_language("pl")
        with (mock.patch.object(gui.filedialog, "askopenfilename", return_value="notes.txt") as ask,
              mock.patch.object(gui.messagebox, "showerror") as error):
            gui.convert_pdf_to_audio()
        self.assertEqual(ask.call_args.kwargs["title"], "Wybierz plik PDF")
        error.assert_called_once_with("Nieprawidłowy plik", "Wybierz prawidłowy plik PDF.")

    def test_capital_extension_is_a_pdf_and_the_audio_is_saved_as_wav(self):
        reader = mock.Mock(pages=[mock.Mock(extract_text=lambda: "Hello")])
        engine = mock.Mock()
        libraries = {"PyPDF2": mock.Mock(PdfReader=lambda _: reader), "pyttsx3": mock.Mock(init=lambda: engine)}
        with (mock.patch.dict(sys.modules, libraries),
              mock.patch.object(gui.filedialog, "askopenfilename", return_value="/x/REPORT.PDF"),
              mock.patch.object(gui.messagebox, "showerror") as error,
              mock.patch.object(gui.messagebox, "showinfo") as info):
            gui.convert_pdf_to_audio()
        error.assert_not_called()
        engine.save_to_file.assert_called_once_with("Hello", os.path.join("/x", "REPORT.wav"))
        self.assertIn("REPORT.wav", info.call_args.args[1])


if __name__ == "__main__":
    unittest.main()
