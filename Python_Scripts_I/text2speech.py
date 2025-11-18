import sys

try:
    import pyttsx3
except ImportError:
    print("This programs requires a library that is not there, install it!!!")
    sys.exit()

tts= pyttsx3.init()

print('Text-to-speech talker, created by myself')
print()
print('Enter the text to speak, or QUIT to quit')
while True:
    text = input('> ')
    if text == 'QUIT':
        print('Thanks for playing!')
        sys.exit()

    tts.say(text)
    tts.runAndWait()