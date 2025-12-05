import openai
import pyttsx3
import speech_recognition as sr

# Initialize OpenAI API
openai.api_key = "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"
# Initialize the text to speech engine
engine = pyttsx3.init()

def transcribe_audio_to_text(filename):
    recognizer = sr.Recognizer()
    with sr.AudioFile(filename) as source:
        audio = recognizer.record(source)
    try:
        return recognizer.recognize_google(audio)
    except sr.UnknownValueError:
        print("Could not understand audio")
    except sr.RequestError as e:
        print(f"Could not request results from Genius Speech Recognition service; {e}")


def generate_response(prompt):
    response = openai.Completion.create(
        engine="gpt-3.5-turbo-instruct",   # Update the models here
        prompt=prompt,
        max_tokens=400,
        n=1,
        stop=None,
        temperature=0.5,
    )
    return response["choices"][0]["text"]


def speak_text(text):
    engine.say(text)
    engine.runAndWait()


def main():
    while True:
        # Wait for user to say "genius"
        print("Say 'Genius' to start recording your question")
        with sr.Microphone() as source:
            recognizer = sr.Recognizer()
            audio = recognizer.listen(source)
            try:
                transcription = recognizer.recognize_google(audio)
                if transcription.lower() == "genius":
                    # Record audio
                    filename = "input.wav"
                    print("Say your question to me...")
                    with sr.Microphone() as source:
                        recognizer = sr.Recognizer()
                        recognizer.pause_threshold = 1
                        audio = recognizer.listen(source)
                        with open(filename, "wb") as f:
                            f.write(audio.get_wav_data())
                            
                    # Transcribe audio to text
                    text = transcribe_audio_to_text(filename) # function calling
                    if text.lower() == 'exit':
                        exit()
                        break
                    if text:
                        print(f"You said: {text}")

                        # Generate the response
                        response = generate_response(text)
                        print(f"AI says: {response}")

                        # Read response using GPT-3
                        speak_text(response)

                    
                if transcription.lower() == "exit":
                    break
            except sr.RequestError as e:
                print(f"Could not request results; {e}")
            except sr.UnknownValueError:
                print("An unknown error occurred.")


if __name__ == "__main__":
    main()
