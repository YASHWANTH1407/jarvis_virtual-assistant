import pyttsx3
import speech_recognition as sr 
import datetime 
import wikipedia 
import webbrowser 
import os
import threading
import smtplib   
import pyautogui
import requests

class Jarvis:
    def __init__(self):
        self.engine = pyttsx3.init('sapi5')
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[0].id)

    def speak(self, audio):
        def run_speech():
            try:
                self.engine.say(audio)
                self.engine.runAndWait()
            except RuntimeError as e:
                print(f"Voice Error: {e}")
        threading.Thread(target=run_speech).start()

    def take_command(self):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            r.pause_threshold = 0.5
            audio = r.listen(source)
        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}")
        except Exception:
            print("Say that again, please...")
            return "None"
        return query

    def wish(self):
        hour = int(datetime.datetime.now().hour)
        if 0 <= hour < 12:
            self.speak("Good morning, sir.")
        elif 12 <= hour < 18:
            self.speak("Good afternoon, sir.")
        else:
            self.speak("Good evening, sir.")

    def open_website(self, name):
        webbrowser.open(f"https://www.{name}.com/")

    def search_youtube(self, topic):
        url = f"https://www.youtube.com/results?search_query={topic.replace(' ', '+')}"
        webbrowser.open(url)
        self.speak(f"Searching YouTube for {topic}")

    def take_screenshot(self):
        screenshot = pyautogui.screenshot()
        path = "screenshot.png"
        screenshot.save(path)
        self.speak("Screenshot taken and saved.")

    def send_email(self, to, subject, content):
        try:
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login("your_email@gmail.com", "your_password")
            email_body = f"Subject: {subject}\n\n{content}"
            server.sendmail("your_email@gmail.com", to, email_body)
            server.quit()
            self.speak("Email sent successfully.")
        except Exception as e:
            self.speak(f"Error: {e}")

    def search_files(self, filename, folder):
        for root, dirs, files in os.walk(folder):
            if filename in files:
                file_path = os.path.join(root, filename)
                self.speak(f"Found {filename}")
                os.startfile(file_path)
                return
        self.speak("File not found.")


    def handle_query(self, query):
        query = query.lower()
        response = ""

        if 'open wikipedia' in query:
            self.speak(f"Searching {query} in Wikipedia...")
            query = query.replace("wikipedia", "")
            try:
                result = wikipedia.summary(query, sentences=2)
                response = f"According to Wikipedia: {result}"
                self.speak(response)
            except:
                response = "Sorry, I couldn't find information."
                self.speak(response)

        elif 'open youtube' in query:
            response = "Opening YouTube."
            self.speak(response)
            webbrowser.open("https://www.youtube.com/")

        elif 'search youtube' in query:
            self.speak("Tell me what to search on YouTube.")
            topic = self.take_command().lower()
            if topic != "None":
                self.search_youtube(topic)

        elif 'take screenshot' in query:
            self.take_screenshot()

        elif 'open this website' in query:
            self.speak("Tell me the website to open.")
            site = self.take_command().lower()
            if site != "None":
                response = f"Opening {site}"
                self.speak(response)
                self.open_website(site)
            else:
                response = "No valid site given."

        elif 'google' in query:
            response = "Opening Google."
            self.speak(response)
            webbrowser.open("https://www.google.com/")

        elif 'current time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            response = f"The time is {strTime}"
            self.speak(response)

        elif 'open vs code' in query:
            path = r"C:\\Users\\GAJAWADAYASHWANTH\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            response = "Opening your coding world."
            self.speak(response)
            os.startfile(path)

        elif 'show my attendance' in query:
            response = "Showing your attendance."
            self.speak(response)
            webbrowser.open("http://ngit-sanjaya.teleuniv.in/parent")

        elif 'stop the action' in query:
            response = "Have a good day, sir."
            self.speak(response)
            return response, False

        elif 'What  is your name' in query:
            response = "My name is Jarvis."
            self.speak(response)

        elif 'who created you' in query:
            response = "I was created by Gajawada Yashwanth."
            self.speak(response)

        else:
            response = "Sorry, I didn't understand that."
            self.speak(response)

        return response, True
