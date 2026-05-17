import random
import speech_recognition as sr
WORDS = [
        ('яблоко', 'apple'),
        ('кошка', 'cat'),
        ('собака', 'dog'),
        ('дом', 'house'),
        ('рыба', 'fish'),
        ('молоко', 'milk'),
        ("школа","school"),
        ("семья","family")
    ]

recognizer = sr.Recognizer()
lives = 1

def get_speech_input(prompt='Say something...'):
    with sr.Microphone() as source:
        print(prompt)
        audio = recognizer.listen(source)
        try:
            result = recognizer.recognize_google(audio, language='en-US')
            print(f"Вы произнесли: {result}😎😎😎")
            return result.lower()
        except sr.UnknownValueError:
            print("Не удалось распознать речь.")
            return ""
        except sr.RequestError as e:
            print("Ошибка сервиса распознавания речи; {0}".format(e))
            return ""

def main():
    global lives
    random.shuffle(WORDS)

    for rus, eng in WORDS:
        if lives <= 0:
            print("У вас закончились жизни. Игра окончена!")
            break
        print(f"\nПереведите слово: {rus}🙂🙂🙂")

        user_text = get_speech_input("Произнесите перевод по-английски")
        if user_text == eng.lower():
            print("Правильно!")
        else:
            lives -= 1
            print(f"Неверно! Правильный ответ: {eng}. Осталось жизней: {lives}")

    if lives > 0:
        print("Поздравляем! Вы прошли игру!")

if __name__ == "__main__":
    main()