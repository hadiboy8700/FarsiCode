# -*- coding: utf-8 -*-
import os
import io
import contextlib
import traceback

from kivy.app import App
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup

try:
    import arabic_reshaper
    from bidi.algorithm import get_display
    def fa(text):
        return get_display(arabic_reshaper.reshape(str(text)))
except Exception:
    def fa(text):
        return str(text)

def translate(source):
    """Translate a small set of Persian programming keywords to Python."""
    replacements = [
        ("وگرنه_اگر", "elif"),
        ("وگرنه", "else"),
        ("بازگردان", "return"),
        ("تابع", "def"),
        ("چاپ", "print"),
        ("اگر", "if"),
        ("برای", "for"),
        ("در", "in"),
        ("و", "and"),
        ("یا", "or"),
        ("نه", "not"),
        ("درست", "True"),
        ("نادرست", "False"),
        ("عبور", "pass"),
    ]
    lines = []
    for line in source.splitlines():
        # Replace longest words first; keep the rest of the line unchanged.
        for old, new in replacements:
            import re
            line = re.sub(r'(?<![\w])' + re.escape(old) + r'(?![\w])', new, line)
        lines.append(line)
    return "\n".join(lines)

class FarsiCodeApp(App):
    title = "فارسی‌کُد"

    def build(self):
        self.theme_cls = None
        root = BoxLayout(orientation="vertical", padding=dp(10), spacing=dp(8))
        root.canvas.before.clear()

        header = Label(
            text=fa("فارسی‌کُد | محیط برنامه‌نویسی فارسی"),
            size_hint_y=None, height=dp(48), font_size="19sp",
            color=(0.35, 0.85, 0.75, 1), bold=True
        )
        root.add_widget(header)

        self.editor = TextInput(
            hint_text="کد فارسی خود را اینجا بنویسید...\nمثال:\nچاپ('سلام دنیا')",
            multiline=True, font_size="17sp",
            size_hint_y=0.58, background_color=(0.08, 0.10, 0.14, 1),
            foreground_color=(0.94, 0.96, 1, 1),
            cursor_color=(0.35, 0.85, 0.75, 1),
            padding=[dp(12), dp(12), dp(12), dp(12)]
        )
        root.add_widget(self.editor)

        row1 = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(6))
        for label, callback in [
            ("▶ اجرا", self.run_code),
            ("ترجمه", self.show_translation),
            ("نمونه", self.insert_sample),
        ]:
            btn = Button(text=label, font_size="15sp",
                         background_normal="", background_color=(0.10, 0.48, 0.43, 1))
            btn.bind(on_release=callback)
            row1.add_widget(btn)
        root.add_widget(row1)

        row2 = BoxLayout(size_hint_y=None, height=dp(44), spacing=dp(6))
        for label, callback in [
            ("ذخیره", self.save_code),
            ("بازکردن", self.open_code),
            ("پاک‌کردن", self.clear_code),
        ]:
            btn = Button(text=label, font_size="14sp",
                         background_normal="", background_color=(0.20, 0.25, 0.34, 1))
            btn.bind(on_release=callback)
            row2.add_widget(btn)
        root.add_widget(row2)

        root.add_widget(Label(text="خروجی و پیام‌ها", size_hint_y=None,
                              height=dp(28), color=(0.7, 0.85, 0.85, 1)))
        self.output = TextInput(
            text="", readonly=True, multiline=True, font_size="15sp",
            size_hint_y=0.30, background_color=(0.05, 0.07, 0.10, 1),
            foreground_color=(0.85, 0.92, 0.88, 1),
            padding=[dp(10), dp(8), dp(10), dp(8)]
        )
        root.add_widget(self.output)
        return root

    def show_message(self, title, message):
        box = BoxLayout(orientation="vertical", padding=dp(10), spacing=dp(8))
        box.add_widget(Label(text=str(message)))
        close = Button(text="باشه", size_hint_y=None, height=dp(42))
        box.add_widget(close)
        popup = Popup(title=title, content=box, size_hint=(0.88, 0.45))
        close.bind(on_release=popup.dismiss)
        popup.open()

    def run_code(self, *_):
        code = translate(self.editor.text)
        stream = io.StringIO()
        try:
            with contextlib.redirect_stdout(stream):
                exec(code, {"__name__": "__main__"})
            result = stream.getvalue() or "کد بدون خطا اجرا شد."
            self.output.text = result
        except Exception:
            self.output.text = traceback.format_exc()

    def show_translation(self, *_):
        self.output.text = translate(self.editor.text)

    def insert_sample(self, *_):
        self.editor.text = "نام = 'ایران'\nچاپ('سلام ' + نام)\nاگر درست:\n    چاپ('به فارسی‌کُد خوش آمدید')"

    def save_code(self, *_):
        path = os.path.join(self.user_data_dir, "my_code.fa")
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(self.editor.text)
            self.output.text = "فایل ذخیره شد:\n" + path
        except Exception as e:
            self.output.text = "خطا در ذخیره: " + str(e)

    def open_code(self, *_):
        path = os.path.join(self.user_data_dir, "my_code.fa")
        try:
            with open(path, "r", encoding="utf-8") as f:
                self.editor.text = f.read()
            self.output.text = "فایل باز شد."
        except FileNotFoundError:
            self.output.text = "هنوز فایلی ذخیره نشده است."
        except Exception as e:
            self.output.text = "خطا در بازکردن: " + str(e)

    def clear_code(self, *_):
        self.editor.text = ""
        self.output.text = ""

if __name__ == "__main__":
    FarsiCodeApp().run()
