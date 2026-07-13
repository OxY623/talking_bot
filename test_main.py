# -*- coding: utf-8 -*-
import speech_recognition as sr
from translate import Translator
import pyttsx3
from  project import recognize_speech


def translate_text(text):
    translator = Translator(from_lang="ru", to_lang="en")
    translated_text = translator.translate(text)
    return translated_text

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

# Test the recognize_speech function
def test_recognize_speech():
    text = recognize_speech()
    assert isinstance(text, str)  # Check if the recognized text is a string

# Test the translate_text function
def test_translate_text():
    translated_text = translate_text("Привет, как дела?")
    assert translated_text == "Hello, how are you?"  # Check if the translation is correct

# Test the speak function
def test_speak():
    speak("Hello, this is a test.")
    # You can't easily assert this, but you can manually check if you hear the speech

def test_translate_text_plus():
    assert translate_text('привет мир') == 'Hello World!'  # Check if the translation is correct
    assert translate_text('перевод слов и выражений') == 'translation of words and expressions'
    assert translate_text('Как дела?') == 'How are you?'
    assert translate_text('dog') == 'dog'
    assert translate_text('Я вас любил, любовь еще быть может...') == 'I loved you more, perhaps'

if __name__ == '__main__':
    # Run the test functions
    test_recognize_speech()
    test_translate_text()
    test_speak()
    test_translate_text_plus()




