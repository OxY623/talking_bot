# -*- coding: utf-8 -*-
"""
Полнофункциональный переводчик с голосовым вводом и вводом с клавиатуры
В стиле Windows XP
Поддерживает работу с микрофоном и аудио файлами
"""
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import speech_recognition as sr
import pyttsx3
from translate import Translator
import sounddevice as sd
import numpy as np
import threading
import wave
import os
from datetime import datetime
try:
    from pydub import AudioSegment
    from pydub.playback import play
    PYDUB_AVAILABLE = True
except ImportError:
    PYDUB_AVAILABLE = False
    print("Предупреждение: pydub не установлен. Работа с аудио файлами будет ограничена.")


class TranslatorApp:
    def __init__(self, root):
        try:
            self.root = root
            self.root.title("Переводчик v2.0")
            self.root.geometry("600x500")
            self.root.resizable(False, False)
            
            # Настройка стиля Windows XP
            self.setup_xp_style()
            
            # Инициализация компонентов с обработкой ошибок
            try:
                self.r = sr.Recognizer()
            except Exception as e:
                print(f"Предупреждение: не удалось инициализировать Recognizer: {e}")
                self.r = None
            
            try:
                self.engine = pyttsx3.init()
            except Exception as e:
                print(f"Предупреждение: не удалось инициализировать pyttsx3: {e}")
                self.engine = None
            
            # Настройка голосового движка
            if self.engine:
                try:
                    self.setup_voice_engine()
                except Exception as e:
                    print(f"Предупреждение: не удалось настроить голосовой движок: {e}")
            
            # Направление перевода (по умолчанию RU->EN)
            self.translation_direction = tk.StringVar(value="ru_en")
            
            # Переменные для работы с аудио
            self.recorded_audio_data = None
            self.recorded_samplerate = None
            
            # Создание интерфейса
            self.create_widgets()
            
        except Exception as e:
            import traceback
            error_msg = f"Ошибка при инициализации приложения:\n\n{str(e)}\n\n{traceback.format_exc()}"
            print(error_msg)
            try:
                messagebox.showerror("Ошибка инициализации", error_msg)
            except:
                pass
            raise
        
    def setup_xp_style(self):
        """Настройка стиля Windows XP"""
        style = ttk.Style()
        style.theme_use('winnative')  # Классический стиль Windows
        
        # Настройка цветов в стиле XP
        self.root.configure(bg='#ECE9D8')
        
    def setup_voice_engine(self):
        """Настройка голосового движка"""
        try:
            voices = self.engine.getProperty('voices')
            # Пытаемся найти английский голос
            for voice in voices:
                if 'en' in voice.id.lower() or 'english' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
            # Скорость речи
            self.engine.setProperty('rate', 150)
            # Громкость
            self.engine.setProperty('volume', 0.8)
        except Exception as e:
            print(f"Ошибка настройки голоса: {e}")
    
    def create_widgets(self):
        """Создание элементов интерфейса"""
        # Заголовок
        title_frame = tk.Frame(self.root, bg='#ECE9D8')
        title_frame.pack(pady=10)
        
        title_label = tk.Label(
            title_frame,
            text="Переводчик",
            font=('Tahoma', 16, 'bold'),
            bg='#ECE9D8',
            fg='#003366'
        )
        title_label.pack()
        
        # Выбор направления перевода
        direction_frame = tk.Frame(self.root, bg='#ECE9D8')
        direction_frame.pack(pady=10)
        
        tk.Label(
            direction_frame,
            text="Направление перевода:",
            font=('Tahoma', 10),
            bg='#ECE9D8'
        ).pack(side=tk.LEFT, padx=5)
        
        ru_en_radio = tk.Radiobutton(
            direction_frame,
            text="Русский → Английский",
            variable=self.translation_direction,
            value="ru_en",
            font=('Tahoma', 9),
            bg='#ECE9D8',
            activebackground='#ECE9D8',
            selectcolor='white',
            command=self.on_direction_change
        )
        ru_en_radio.pack(side=tk.LEFT, padx=5)
        
        en_ru_radio = tk.Radiobutton(
            direction_frame,
            text="Английский → Русский",
            variable=self.translation_direction,
            value="en_ru",
            font=('Tahoma', 9),
            bg='#ECE9D8',
            activebackground='#ECE9D8',
            selectcolor='white',
            command=self.on_direction_change
        )
        en_ru_radio.pack(side=tk.LEFT, padx=5)
        
        # Поле ввода текста
        input_frame = tk.Frame(self.root, bg='#ECE9D8')
        input_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        tk.Label(
            input_frame,
            text="Введите текст для перевода:",
            font=('Tahoma', 9),
            bg='#ECE9D8'
        ).pack(anchor=tk.W)
        
        self.input_text = scrolledtext.ScrolledText(
            input_frame,
            height=6,
            width=60,
            font=('Tahoma', 10),
            wrap=tk.WORD,
            relief=tk.SUNKEN,
            borderwidth=2
        )
        self.input_text.pack(pady=5, fill=tk.BOTH, expand=True)
        
        # Кнопки управления
        buttons_frame = tk.Frame(self.root, bg='#ECE9D8')
        buttons_frame.pack(pady=10)
        
        self.translate_button = tk.Button(
            buttons_frame,
            text="Перевести",
            command=self.translate_text,
            font=('Tahoma', 10),
            width=15,
            height=2,
            relief=tk.RAISED,
            borderwidth=2,
            bg='#D4D0C8',
            activebackground='#C0C0C0',
            cursor='hand2'
        )
        self.translate_button.pack(side=tk.LEFT, padx=5)
        
        self.voice_button = tk.Button(
            buttons_frame,
            text="Голосовой ввод",
            command=self.start_voice_input,
            font=('Tahoma', 10),
            width=15,
            height=2,
            relief=tk.RAISED,
            borderwidth=2,
            bg='#D4D0C8',
            activebackground='#C0C0C0',
            cursor='hand2'
        )
        self.voice_button.pack(side=tk.LEFT, padx=5)
        
        self.speak_button = tk.Button(
            buttons_frame,
            text="Произнести",
            command=self.speak_translation,
            font=('Tahoma', 10),
            width=15,
            height=2,
            relief=tk.RAISED,
            borderwidth=2,
            bg='#D4D0C8',
            activebackground='#C0C0C0',
            cursor='hand2'
        )
        self.speak_button.pack(side=tk.LEFT, padx=5)
        
        # Вторая строка кнопок для работы с аудио файлами
        audio_buttons_frame = tk.Frame(self.root, bg='#ECE9D8')
        audio_buttons_frame.pack(pady=5)
        
        self.load_audio_button = tk.Button(
            audio_buttons_frame,
            text="Загрузить аудио",
            command=self.load_audio_file,
            font=('Tahoma', 9),
            width=15,
            height=1,
            relief=tk.RAISED,
            borderwidth=2,
            bg='#D4D0C8',
            activebackground='#C0C0C0',
            cursor='hand2'
        )
        self.load_audio_button.pack(side=tk.LEFT, padx=5)
        
        self.save_audio_button = tk.Button(
            audio_buttons_frame,
            text="Сохранить запись",
            command=self.save_recorded_audio,
            font=('Tahoma', 9),
            width=15,
            height=1,
            relief=tk.RAISED,
            borderwidth=2,
            bg='#D4D0C8',
            activebackground='#C0C0C0',
            cursor='hand2'
        )
        self.save_audio_button.pack(side=tk.LEFT, padx=5)
        
        self.play_audio_button = tk.Button(
            audio_buttons_frame,
            text="Воспроизвести",
            command=self.play_audio_file,
            font=('Tahoma', 9),
            width=15,
            height=1,
            relief=tk.RAISED,
            borderwidth=2,
            bg='#D4D0C8',
            activebackground='#C0C0C0',
            cursor='hand2'
        )
        self.play_audio_button.pack(side=tk.LEFT, padx=5)
        
        # Путь к загруженному аудио файлу
        self.loaded_audio_path = None
        
        # Поле вывода перевода
        output_frame = tk.Frame(self.root, bg='#ECE9D8')
        output_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        tk.Label(
            output_frame,
            text="Перевод:",
            font=('Tahoma', 9),
            bg='#ECE9D8'
        ).pack(anchor=tk.W)
        
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            height=6,
            width=60,
            font=('Tahoma', 10),
            wrap=tk.WORD,
            relief=tk.SUNKEN,
            borderwidth=2,
            state=tk.DISABLED
        )
        self.output_text.pack(pady=5, fill=tk.BOTH, expand=True)
        
        # Сохранение переведенного текста
        self.translated_text = ""
        
        # Строка спонсорства (заглушка)
        sponsor_frame = tk.Frame(self.root, bg='#ECE9D8', relief=tk.SUNKEN, borderwidth=1)
        sponsor_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=5)
        
        sponsor_label = tk.Label(
            sponsor_frame,
            text="Спонсор: [Место для рекламы]",
            font=('Tahoma', 8),
            bg='#ECE9D8',
            fg='#666666'
        )
        sponsor_label.pack(pady=3)
        
        # Статусная строка
        self.status_label = tk.Label(
            self.root,
            text="Готов к работе",
            font=('Tahoma', 8),
            bg='#ECE9D8',
            fg='#666666',
            anchor=tk.W,
            relief=tk.SUNKEN,
            borderwidth=1
        )
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X, before=sponsor_frame)
        
    def on_direction_change(self):
        """Обработчик изменения направления перевода"""
        direction = self.translation_direction.get()
        if direction == "ru_en":
            self.status_label.config(text="Режим: Русский → Английский")
        else:
            self.status_label.config(text="Режим: Английский → Русский")
    
    def translate_text(self):
        """Перевод текста из поля ввода"""
        text = self.input_text.get("1.0", tk.END).strip()
        
        if not text:
            messagebox.showwarning("Предупреждение", "Введите текст для перевода!")
            return
        
        self.status_label.config(text="Перевожу...")
        self.root.update()
        
        try:
            direction = self.translation_direction.get()
            if direction == "ru_en":
                translator = Translator(from_lang="ru", to_lang="en")
            else:
                translator = Translator(from_lang="en", to_lang="ru")
            
            translated = translator.translate(text)
            self.translated_text = translated
            
            # Вывод результата
            self.output_text.config(state=tk.NORMAL)
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", translated)
            self.output_text.config(state=tk.DISABLED)
            
            self.status_label.config(text="Перевод выполнен успешно")
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка перевода: {str(e)}")
            self.status_label.config(text="Ошибка перевода")
    
    def recognize_speech(self, audio_data=None, samplerate=None):
        """Распознавание речи с микрофона или из аудио данных"""
        try:
            if not self.r:
                raise Exception("Распознаватель речи не инициализирован")
            
            if audio_data is None:
                # Запись с микрофона
                duration = 5  # секунд записи
                samplerate = 16000
                
                self.status_label.config(text="Говорите... (5 секунд)")
                self.root.update()
                
                # Записываем звук
                audio_data = sd.rec(
                    int(duration * samplerate),
                    samplerate=samplerate,
                    channels=1,
                    dtype="int16"
                )
                sd.wait()
                
                # Сохраняем записанные данные для возможного сохранения
                self.recorded_audio_data = audio_data
                self.recorded_samplerate = samplerate
            
            # Преобразуем в AudioData
            audio = sr.AudioData(audio_data.tobytes(), samplerate, 2)
            
            # Определяем язык для распознавания
            direction = self.translation_direction.get()
            language = "ru-RU" if direction == "ru_en" else "en-US"
            
            # Распознаем речь
            text = self.r.recognize_google(audio, language=language)
            return text
            
        except sr.UnknownValueError:
            return None
        except sr.RequestError as e:
            raise Exception(f"Ошибка сервиса распознавания речи: {e}")
        except Exception as e:
            raise Exception(f"Ошибка записи звука: {e}")
    
    def start_voice_input(self):
        """Запуск голосового ввода в отдельном потоке"""
        self.voice_button.config(state=tk.DISABLED)
        self.status_label.config(text="Подготовка к записи...")
        
        def voice_thread():
            try:
                recognized_text = self.recognize_speech()
                
                if recognized_text:
                    # Вставляем текст в поле ввода
                    self.root.after(0, lambda: self.input_text.insert(tk.END, recognized_text + " "))
                    self.root.after(0, lambda: self.status_label.config(text=f"Распознано: {recognized_text}"))
                else:
                    self.root.after(0, lambda: messagebox.showwarning(
                        "Предупреждение",
                        "Не удалось распознать речь. Попробуйте еще раз."
                    ))
                    self.root.after(0, lambda: self.status_label.config(text="Речь не распознана"))
                    
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Ошибка", str(e)))
                self.root.after(0, lambda: self.status_label.config(text="Ошибка распознавания"))
            finally:
                self.root.after(0, lambda: self.voice_button.config(state=tk.NORMAL))
        
        thread = threading.Thread(target=voice_thread, daemon=True)
        thread.start()
    
    def speak_translation(self):
        """Произнесение переведенного текста"""
        if not self.translated_text:
            messagebox.showwarning("Предупреждение", "Сначала выполните перевод!")
            return
        
        if not self.engine:
            messagebox.showwarning("Предупреждение", "Голосовой движок не инициализирован!")
            return
        
        self.status_label.config(text="Произношение...")
        
        def speak_thread():
            try:
                self.engine.say(self.translated_text)
                self.engine.runAndWait()
                self.root.after(0, lambda: self.status_label.config(text="Произношение завершено"))
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Ошибка", f"Ошибка произношения: {str(e)}"))
                self.root.after(0, lambda: self.status_label.config(text="Ошибка произношения"))
        
        thread = threading.Thread(target=speak_thread, daemon=True)
        thread.start()
    
    def load_audio_file(self):
        """Загрузка аудио файла для перевода"""
        file_path = filedialog.askopenfilename(
            title="Выберите аудио файл",
            filetypes=[
                ("Аудио файлы", "*.wav *.mp3 *.flac *.ogg *.m4a"),
                ("WAV файлы", "*.wav"),
                ("MP3 файлы", "*.mp3"),
                ("Все файлы", "*.*")
            ]
        )
        
        if not file_path:
            return
        
        self.loaded_audio_path = file_path
        self.status_label.config(text=f"Загружен файл: {os.path.basename(file_path)}")
        
        # Распознавание речи из файла
        def recognize_thread():
            try:
                self.status_label.config(text="Распознавание речи из файла...")
                
                if PYDUB_AVAILABLE:
                    # Используем pydub для конвертации в WAV
                    audio_segment = AudioSegment.from_file(file_path)
                    # Конвертируем в моно, 16kHz
                    audio_segment = audio_segment.set_channels(1).set_frame_rate(16000)
                    # Конвертируем в numpy array
                    samples = audio_segment.get_array_of_samples()
                    audio_data = np.array(samples, dtype=np.int16)
                    samplerate = 16000
                else:
                    # Пытаемся загрузить как WAV
                    if not file_path.lower().endswith('.wav'):
                        self.root.after(0, lambda: messagebox.showerror(
                            "Ошибка",
                            "Для работы с MP3 и другими форматами установите pydub:\npip install pydub"
                        ))
                        return
                    
                    with wave.open(file_path, 'rb') as wav_file:
                        samplerate = wav_file.getframerate()
                        frames = wav_file.readframes(wav_file.getnframes())
                        audio_data = np.frombuffer(frames, dtype=np.int16)
                
                # Распознаем речь
                recognized_text = self.recognize_speech(audio_data, samplerate)
                
                if recognized_text:
                    self.root.after(0, lambda: self.input_text.insert(tk.END, recognized_text + " "))
                    self.root.after(0, lambda: self.status_label.config(
                        text=f"Распознано из файла: {recognized_text}"
                    ))
                else:
                    self.root.after(0, lambda: messagebox.showwarning(
                        "Предупреждение",
                        "Не удалось распознать речь в файле."
                    ))
                    self.root.after(0, lambda: self.status_label.config(text="Речь не распознана"))
                    
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Ошибка", f"Ошибка обработки файла: {str(e)}"))
                self.root.after(0, lambda: self.status_label.config(text="Ошибка обработки файла"))
        
        thread = threading.Thread(target=recognize_thread, daemon=True)
        thread.start()
    
    def save_recorded_audio(self):
        """Сохранение записанного аудио в файл"""
        if self.recorded_audio_data is None:
            messagebox.showwarning("Предупреждение", "Нет записанного аудио для сохранения!")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Сохранить аудио запись",
            defaultextension=".wav",
            filetypes=[
                ("WAV файлы", "*.wav"),
                ("Все файлы", "*.*")
            ],
            initialname=f"recording_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
        )
        
        if not file_path:
            return
        
        try:
            self.status_label.config(text="Сохранение аудио...")
            
            # Сохраняем как WAV
            with wave.open(file_path, 'wb') as wav_file:
                wav_file.setnchannels(1)  # Моно
                wav_file.setsampwidth(2)  # 16-bit
                wav_file.setframerate(self.recorded_samplerate)
                wav_file.writeframes(self.recorded_audio_data.tobytes())
            
            self.status_label.config(text=f"Аудио сохранено: {os.path.basename(file_path)}")
            messagebox.showinfo("Успех", f"Аудио успешно сохранено:\n{file_path}")
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка сохранения: {str(e)}")
            self.status_label.config(text="Ошибка сохранения")
    
    def play_audio_file(self):
        """Воспроизведение аудио файла"""
        if not self.loaded_audio_path or not os.path.exists(self.loaded_audio_path):
            # Если нет загруженного файла, предлагаем выбрать
            file_path = filedialog.askopenfilename(
                title="Выберите аудио файл для воспроизведения",
                filetypes=[
                    ("Аудио файлы", "*.wav *.mp3 *.flac *.ogg *.m4a"),
                    ("Все файлы", "*.*")
                ]
            )
            if not file_path:
                return
            self.loaded_audio_path = file_path
        
        def play_thread():
            try:
                self.status_label.config(text="Воспроизведение...")
                
                if PYDUB_AVAILABLE:
                    audio = AudioSegment.from_file(self.loaded_audio_path)
                    play(audio)
                    self.root.after(0, lambda: self.status_label.config(text="Воспроизведение завершено"))
                else:
                    # Простое воспроизведение WAV через wave и winsound (Windows)
                    if self.loaded_audio_path.lower().endswith('.wav'):
                        import winsound
                        winsound.PlaySound(self.loaded_audio_path, winsound.SND_FILENAME)
                        self.root.after(0, lambda: self.status_label.config(text="Воспроизведение завершено"))
                    else:
                        self.root.after(0, lambda: messagebox.showwarning(
                            "Предупреждение",
                            "Для воспроизведения MP3 и других форматов установите pydub:\npip install pydub"
                        ))
                        
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Ошибка", f"Ошибка воспроизведения: {str(e)}"))
                self.root.after(0, lambda: self.status_label.config(text="Ошибка воспроизведения"))
        
        thread = threading.Thread(target=play_thread, daemon=True)
        thread.start()


def main():
    import sys
    import traceback
    
    try:
        # Проверка базовых импортов
        print("Инициализация приложения...")
        print("Проверка tkinter...")
        root = tk.Tk()
        print("Tkinter загружен успешно")
        
        print("Создание приложения...")
        app = TranslatorApp(root)
        print("Приложение создано успешно")
        
        print("Запуск главного цикла...")
        root.mainloop()
        print("Приложение завершено нормально")
        
    except KeyboardInterrupt:
        print("\nПриложение прервано пользователем")
        sys.exit(0)
    except Exception as e:
        error_msg = f"Критическая ошибка при запуске приложения:\n\n{str(e)}\n\n{traceback.format_exc()}"
        print("\n" + "="*60)
        print("ОШИБКА:")
        print("="*60)
        print(error_msg)
        print("="*60)
        
        try:
            # Пытаемся показать ошибку в окне, если tkinter работает
            root = tk.Tk()
            root.withdraw()  # Скрываем главное окно
            messagebox.showerror("Ошибка запуска", error_msg)
        except:
            # Если не получилось показать окно, просто выводим в консоль
            pass
        
        input("\nНажмите Enter для выхода...")
        sys.exit(1)


if __name__ == "__main__":
    main()

