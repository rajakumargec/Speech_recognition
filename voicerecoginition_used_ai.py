import speech_recognition as sr
import os

def speech_to_text():
    # Create recognizer object
    recognizer = sr.Recognizer()

    # Use microphone as input source
    with sr.Microphone() as source:
        print("Say something...")
        audio = recognizer.listen(source)

    try:
        # Convert speech to text
        print("Recognizing...")
        text = recognizer.recognize_google(audio)

        # Print recognized text
        print("Transcription:", text)

        # Create output folder if not exists
        if not os.path.exists("output"):
            os.makedirs("output")

        # Save text into file
        with open("output/transcribed.txt", "w") as file:
            file.write(text)

        print("Text saved successfully in output/transcribed.txt")

    except sr.UnknownValueError:
        print("Could not understand audio")

    except sr.RequestError as e:
        print(f"Could not request results; {e}")


# Main function
if __name__ == "__main__":
    speech_to_text()