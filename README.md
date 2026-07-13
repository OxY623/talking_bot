# Project "Voice Translator"
#### Video Demo:  <https://youtu.be/z1YJuI5KaQY>
#### Description:
The Voice Translator is a software application that allows users to input text by speaking it aloud and then translates that text from Russian to English. It also pronounces the translated text. The main features of the software include voice input, automatic translation, and a user-friendly interface.

#####Features of my software include:


Your project, the "Voice Translator," sounds like a useful and practical application. Here's a description of the project, as requested:

Voice Translator
Description:

The Voice Translator is a software application that allows users to input text by speaking it aloud and then translates that text from Russian to English. It also pronounces the translated text. The main features of the software include voice input, automatic translation, and a user-friendly interface.

Features:

1.Voice Introduction: Users can input text by pronouncing it aloud, making the process more natural and convenient.

2.Automatic Translation: The software translates text from Russian to English automatically.

How to Use the Program:

1.Ensure you have the required libraries installed. You can install them using pip:

"pip install tkinter speech_recognition pyttsx3 translate" 

2.Run the code, and the graphical user interface will appear.

3.Enter a phrase in Russian in the input text field.

4.Click the "Say" button to have the phrase spoken aloud.

5.The program will attempt to recognize your speech, translate it into English, and pronounce the translation.

6.The translation result will be displayed below the button.

Description of Functions:

1.recognize_speech(): Recognizes the user's speech using the microphone, utilizing the SpeechRecognition library. It returns the recognized text or an error message.

2.translate_text(text): Translates text from Russian to English using the Translate library. It returns the translated text.

3.speak(text): Synthesizes speech using pyttsx3 to pronounce the given text in English.

4.say_button_click(): Called when the "Say" button is pressed, it utilizes recognize_speech() to recognize the input, translate_text() to translate it, and speak() to pronounce the translation.

Graphical User Interface:

The program opens a window with the title "Voice Translator."
Input Text Field: Users input the text they want to pronounce.
"Say" Button: Initiates speech recognition, translation, and pronunciation.
Result Label: Displays the translated phrase.

Note: Proper microphone and internet connectivity are required for accurate speech recognition, as the program uses Google's speech recognition service.

My Voice Translator project combines speech recognition, translation, and speech synthesis, making it a valuable tool for users who need to communicate in multiple languages. This project can be further improved by expanding language support and enhancing the user interface.

Author: OxY623
Date: 03.11.2023






