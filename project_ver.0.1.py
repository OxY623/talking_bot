# -*- coding: utf-8 -*-
import random
import speech_recognition as sr
import pyttsx3
from translate import Translator
import sounddevice as sd
import numpy as np

# Создаем объекты для распознавания речи и синтеза речи
r = sr.Recognizer()
engine = pyttsx3.init()


# Функция для распознавания речи пользователя через sounddevice
def recognize_speech():
    try:
        duration = 5  # секунд записи
        samplerate = 16000
        print("Скажите что-нибудь...")

        # Записываем звук через sounddevice
        audio_data = sd.rec(
            int(duration * samplerate), samplerate=samplerate, channels=1, dtype="int16"
        )
        sd.wait()

        # Преобразуем в AudioData для speech_recognition
        audio = sr.AudioData(audio_data.tobytes(), samplerate, 2)

        # Распознаем речь
        text = r.recognize_google(audio, language="ru-RU")
        print("Вы сказали:", text)
        return text
    except sr.UnknownValueError:
        print("Извините, не удалось распознать речь.")
        return None
    except sr.RequestError as e:
        print(f"Ошибка сервиса распознавания речи: {e}")
        return None


# Функция для перевода текста с русского на английский
def translate_text(text):
    translator = Translator(from_lang="ru", to_lang="en")
    translated_text = translator.translate(text)
    return translated_text


# Функция для синтеза речи ответа
def speak(text):
    engine.say(text)
    engine.runAndWait()


# Главная функция
def main():
    while True:
        user_input = recognize_speech()
        if user_input:
            translated_text = translate_text(user_input)
            print("Перевод:", translated_text)
            speak(translated_text)
        else:
            speak("Извините, я не смогла распознать вашу речь. Пожалуйста, повторите.")


if __name__ == "__main__":
    main()
