# -*- coding: utf-8 -*-
import tkinter as tk
import speech_recognition as sr
import pyttsx3
from translate import Translator
import sounddevice as sd
import numpy as np

# Создаем объекты для распознавания речи и синтеза речи
r = sr.Recognizer()
engine = pyttsx3.init()
output_text = None  # Define output_text as a global variable


# Функция для распознавания речи пользователя через sounddevice
def recognize_speech():
    try:
        # Записываем звук через sounddevice
        duration = 5  # секунд записи
        samplerate = 16000
        print("Говорите...")
        audio_data = sd.rec(
            int(duration * samplerate), samplerate=samplerate, channels=1, dtype="int16"
        )
        sd.wait()

        # Преобразуем в AudioData для speech_recognition
        audio = sr.AudioData(audio_data.tobytes(), samplerate, 2)

        # Распознаем речь
        text = r.recognize_google(audio, language="ru-RU")
        return text
    except sr.UnknownValueError:
        return "Извините, не удалось распознать речь."
    except sr.RequestError as e:
        return f"Ошибка сервиса распознавания речи: {e}"


# Функция для перевода текста с русского на английский
def translate_text(text):
    translator = Translator(from_lang="ru", to_lang="en")
    translated_text = translator.translate(text)
    return translated_text


# Функция для синтеза речи ответа
def speak(text):
    engine.say(text)
    engine.runAndWait()


# Функция, вызываемая при нажатии на кнопку "Сказать"
def say_button_click():
    global output_text
    user_input = recognize_speech()
    if user_input:
        translated_text = translate_text(user_input)
        output_text.set("Перевод: " + translated_text)
        speak(translated_text)
    else:
        output_text.set("Извините, не удалось распознать вашу речь")


def main():
    global output_text
    root = tk.Tk()
    root.title("Речевой переводчик")

    input_text = tk.StringVar()
    input_entry = tk.Entry(root, textvariable=input_text, width=40)
    input_entry.pack()

    say_button = tk.Button(root, text="Сказать", command=say_button_click)
    say_button.pack()

    output_text = tk.StringVar()
    output_label = tk.Label(root, textvariable=output_text)
    output_label.pack()

    root.mainloop()


if __name__ == "__main__":
    main()
