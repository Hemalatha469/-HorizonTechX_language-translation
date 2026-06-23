from tkinter import *
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyttsx3

# ---------------------------
# Text To Speech Engine
# ---------------------------

engine = pyttsx3.init()

# ---------------------------
# Language Dictionary
# ---------------------------

language_codes = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh-CN",
    "Arabic": "ar"
}

# ---------------------------
# Functions
# ---------------------------

def translate_text():
    try:
        text = input_text.get("1.0", END).strip()

        if text == "":
            messagebox.showwarning(
                "Warning",
                "Please enter some text."
            )
            return

        target_lang = language_codes[
            language_combo.get()
        ]

        translated = GoogleTranslator(
            source='auto',
            target=target_lang
        ).translate(text)

        output_text.delete("1.0", END)
        output_text.insert(END, translated)

    except Exception as e:
        messagebox.showerror(
            "Translation Error",
            str(e)
        )




def copy_text():
    text = output_text.get("1.0", END)

    root.clipboard_clear()
    root.clipboard_append(text)

    messagebox.showinfo(
        "Copied",
        "Translated text copied successfully."
    )


def clear_text():
    input_text.delete("1.0", END)
    output_text.delete("1.0", END)


# ---------------------------
# Main Window
# ---------------------------

root = Tk()

root.title("Language Translation Tool")
root.geometry("900x700")
root.configure(bg="#f0f4f7")

# ---------------------------
# Heading
# ---------------------------

title = Label(
    root,
    text="🌍 Language Translation Tool",
    font=("Arial", 24, "bold"),
    bg="#f0f4f7",
    fg="navy"
)

title.pack(pady=15)

# ---------------------------
# Input Section
# ---------------------------

input_label = Label(
    root,
    text="Enter Text",
    font=("Arial", 14, "bold"),
    bg="#f0f4f7"
)

input_label.pack()

input_frame = Frame(root)
input_frame.pack(pady=10)

input_scroll = Scrollbar(input_frame)

input_scroll.pack(
    side=RIGHT,
    fill=Y
)

input_text = Text(
    input_frame,
    height=10,
    width=90,
    font=("Arial", 12),
    yscrollcommand=input_scroll.set
)

input_text.pack(side=LEFT)

input_scroll.config(
    command=input_text.yview
)

# ---------------------------
# Language Selection
# ---------------------------

language_label = Label(
    root,
    text="Select Language",
    font=("Arial", 14, "bold"),
    bg="#f0f4f7"
)

language_label.pack(pady=10)

language_combo = ttk.Combobox(
    root,
    values=list(language_codes.keys()),
    state="readonly",
    width=30
)

language_combo.pack()
language_combo.set("Hindi")

# ---------------------------
# Buttons
# ---------------------------

button_frame = Frame(
    root,
    bg="#f0f4f7"
)

button_frame.pack(pady=20)

translate_btn = Button(
    button_frame,
    text="Translate",
    font=("Arial", 12, "bold"),
    bg="green",
    fg="white",
    width=12,
    command=translate_text
)

translate_btn.grid(
    row=0,
    column=0,
    padx=10
)



copy_btn = Button(
    button_frame,
    text="Copy",
    font=("Arial", 12, "bold"),
    bg="orange",
    fg="white",
    width=12,
    command=copy_text
)

copy_btn.grid(
    row=0,
    column=2,
    padx=10
)

clear_btn = Button(
    button_frame,
    text="Clear",
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
    width=12,
    command=clear_text
)

clear_btn.grid(
    row=0,
    column=3,
    padx=10
)

# ---------------------------
# Output Section
# ---------------------------

output_label = Label(
    root,
    text="Translated Text",
    font=("Arial", 14, "bold"),
    bg="#f0f4f7"
)

output_label.pack()

output_frame = Frame(root)
output_frame.pack(pady=10)

output_scroll = Scrollbar(output_frame)

output_scroll.pack(
    side=RIGHT,
    fill=Y
)

output_text = Text(
    output_frame,
    height=10,
    width=90,
    font=("Arial", 12),
    yscrollcommand=output_scroll.set
)

output_text.pack(side=LEFT)

output_scroll.config(
    command=output_text.yview
)

# ---------------------------
# Footer
# ---------------------------

footer = Label(
    root,
    text="Python Language Translator with Text-To-Speech",
    font=("Arial", 10),
    bg="#f0f4f7",
    fg="gray"
)

footer.pack(pady=15)

root.mainloop()