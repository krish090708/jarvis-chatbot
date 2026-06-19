import speech_recognition as sr
import webbrowser
from datetime import datetime

# ==========================
# SPEAK FUNCTION
# ==========================
def speak(text):
    print("\nJarvis:", text)

# ==========================
# LOG CONVERSATION
# ==========================
def log_conversation(user, bot):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("conversation_log.txt", "a") as file:
        file.write(f"\n[{timestamp}]\n")
        file.write(f"User: {user}\n")
        file.write(f"Jarvis: {bot}\n")

# ==========================
# VOICE INPUT
# ==========================
def take_voice_command():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source)

        command = recognizer.recognize_google(audio)
        print("You:", command)

        return command.lower()

    except Exception as e:
        print("Voice Error:", e)
        return ""

# ==========================
# RESPONSE FUNCTION
# ==========================
def get_response(command):

    if "hello" in command:
        return "Hello! How can I help you?"

    elif "time" in command:
        return datetime.now().strftime("%I:%M %p")

    elif "date" in command:
        return datetime.now().strftime("%d %B %Y")

    elif "your name" in command:
        return "My name is Jarvis."

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google"

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube"

    elif "thank you" in command:
        return "You're welcome."

    elif "bye" in command:
        return "Goodbye"

    else:
        return "Sorry, I don't understand."

# ==========================
# MAIN PROGRAM
# ==========================
print("=" * 40)
print("        JARVIS AI ASSISTANT")
print("=" * 40)

name = input("Enter your name: ")

speak(f"Hello {name}")

while True:

    print("\nChoose Input Method")
    print("T - Text Input")
    print("V - Voice Input")

    choice = input("Enter Choice: ").lower()

    if choice == "t":
        command = input("You: ").lower()

    elif choice == "v":
        command = take_voice_command()

    else:
        print("Invalid choice")
        continue

    if command == "":
        continue

    response = get_response(command)

    speak(response)

    log_conversation(command, response)

    if response == "Goodbye":
        break

print("Program Ended")