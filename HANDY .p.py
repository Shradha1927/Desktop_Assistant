import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser 
import pywhatkit
import os
from time import sleep
import random
import pyautogui
import requests
from bs4 import BeautifulSoup
import random

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()
    
def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!") 
        
    elif hour>=12 and hour<18:
        speak("good afternoon")
           
    else:
        speak("good evening")
    speak("I am Handy Maam. How are you ? it's good to see you . Please tell me how may i help you")
      
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...") 
        r.pause_threshold = 1 
        audio = r.listen(source)
        
    try:
        print("Recognizing...")    
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        
    except Exception as e:
        return "Some Error Occured . Sorry from Handy"   
         
    return query    

def searchGoogle(query) :
  if "google" in query:
    import wikipedia as googleScrap
    query = query.replace("handy", "")
    query = query.replace("google search", "")
    query = query.replace("google", "")
    speak("This is what I found")
    
    try:
        pywhatkit.search(query)
        result = googleScrap.summary(query, 1)
        speak(result)

    except:
      speak("No speakable output available")


def searchYoutube(query):
    if "youtube".lower() in query.lower():
      speak("This is what i found for you search")
      query = query.replace("youtube search", "")
      query = query.replace("youtube", "")
      query = query.replace("handy", "")
      web = "https://www.youtube.com/results?search_query=" + query
      webbrowser.open(web)
      pywhatkit.playonyt(query)
      speak("done ma'am")
            
            

    


def alarm(query):
  timehere = open("Alarm.txt","a")   
  timehere.write(query)
  timehere.close()
  os.startfile("alarm.py") 
  

if __name__ == "__main__":
     wishMe()
     while True:
          query = takeCommand().lower()
          
          if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query)
            speak("According to Wikipedia...")
            print(results)
            speak(results)
          
          if 'open' in query: 
            from Dictapp import openappweb
            openappweb(query)
          if "close" in query:
            from Dictapp import closeappweb
            closeappweb(query) 
          
          #if "search on youtube" in query:
            #youtube_query = get_youtube_query()
          #if youtube_query:
            #play_youtube_video(youtube_query)
  
            
          if 'song please'.lower() in query.lower() or 'play some song'.lower() in query.lower():
            speak('maam what song should i play... ')
            webbrowser.open(f'https://open.spotify.com/search/{query}')
            sleep(13)
            pyautogui.click(x=1055 , y=617)
            speak('Playing' + query)
            
          if 'play'.lower() in query.lower() or 'can you play'.lower()in query.lower() or 'please play'.lower() in query.lower():
            speak("OK! here you go !!")
            query= query.replace("play", "")
            query= query.replace(" could you play", "")
            query= query.replace("please play", "") 
            webbrowser.open(f'https://open.spotify.com/search/{query}/play{query}') 
           
            sleep(19)
            pyautogui.click(x=1055 , y=617)
            print('Enjoy')
            speak("Enjoy ma'am !!")
          
          
            
          if 'hello' in query.lower():
            speak("hello ma'am , how are you ?") 
          
          if 'I am fine'.lower() in query.lower():
            speak("Thats Great ma'am") 
          
          if '  How are You'.lower() in query.lower():
            speak("Perfect ma'am ") 
            
          if 'Thank You'.lower() in query.lower():
            speak("You are Welcome Ma'am")  
            
          if 'What is Your Name' in query.lower():
            speak("My Name is HANDY...")                                                                                                                                                                                                                                                                                                                                                                                                                                          
            
          if 'Which Is Your Favorite Fruit ?' in query.lower():
            speak("My favourite fruit is Mango and what's your ?")         
            
          if 'Mine is Water Melon ' in query.lower():
            speak("it's great fruit maam , its juicy fruit") 
            
          elif 'Tell me one joke' in query.lower():
            speak("Sure maam , here it is...Whats a cats favorite dessert?... A bowl full of mice-cream.")   
          
          elif "tired" in query:
            speak("Playing your favourite songs, maam")
            a=(1,2,3,4,5,6,7,8,9)
            b=random.choice(a)
            if b==1:
              webbrowser.open("https://www.youtube.com/watch?v=u5lxsBjCGc0")
            elif b==2:
              webbrowser.open("https://www.youtube.com/watch?v=1j_XvebOg4c")
            elif b==3:
              webbrowser.open("https://www.youtube.com/watch?v=YyV2k8Almuk")
            elif b==4:
              webbrowser.open("https://www.youtube.com/watch?v=oyEuk8j8imI") 
            elif b==5:
              webbrowser.open("https://www.youtube.com/watch?v=rwn0Zs7ELzc")
            elif b==6:
              webbrowser.open ("https://www.youtube.com/watch?v=AJtDXIazrMo") 
            elif b==7:
              webbrowser.open("https://www.youtube.com/watch?v=VNs_cCtdbPc")  
            elif b==8:
              webbrowser.open ("https://www.youtube.com/watch?v=OAqac_vYRB0")
            elif b==9:
              webbrowser.open("https://www.youtube.com/watch?v=Cq8BaPRlE0Y")
                
          elif 'pause' in query:
            pyautogui.press("k") 
            speak("video paused")
              
          elif "play" in query:
            pyautogui.press("k")
            speak("video played") 
            
          elif "mute" in query:
            pyautogui.press("m")
            speak("video muted") 
               
          elif "volume up" in query:
            from keyboard import volumeup
            speak ("Turning volume up maam")
            volumeup()
            
          elif "volume down" in query:
            from keyboard import volumedown
            speak ("Turning volume down maam")
            volumedown()  
            
          elif 'open youtube'.lower() in query.lower():
            url ="https://www.youtube.com"
            speak("Opening YouTube Maam...")
            webbrowser.open_new_tab(url)
          
          elif 'open google'.lower() in query.lower():
            speak("Opening Google Maam...") 
            webbrowser.open("google.com")  
            
          #elif 'google' in query:
            #from Searchnow import searchGoogle
            #searchGoogle(query)
            
          #elif 'youtube' in query:
           # from Searchnow import searchYoutube
            #searchYoutube(query)  
            
          elif 'Google mail'.lower() in query.lower():
            speak("Opening Google Mail Ma'am...") 
            webbrowser.open("https://mail.google.com/mail/u/0/") 
            
          elif 'open Linkedin'.lower() in query.lower():
            speak("Opening Linked In Maam...")
            webbrowser.open("https://www.linkedin.com/feed/")
            
          elif 'what is the time'.lower() in query.lower():
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f" maam, the time is {strTime}")  
          
          elif 'open instagram'.lower() in query.lower():
            speak("Opening Instagram Maam...") 
            webbrowser.open("instagram.com")    
          
          elif 'open amazon'.lower() in query.lower():
            speak("Opening Amazon Maam...") 
            webbrowser.open("amazon.com")    

          elif 'open wikipedia'.lower() in query.lower():
            speak("Opening Wikipidia Maam...") 
            webbrowser.open("wikipedia.org")
            
          elif 'open spotify'.lower() in query.lower():
            speak("Opening Spotify Maam...") 
            webbrowser.open("spotify.com")   
             
          elif 'open facebook'.lower() in query.lower():
            speak("opening facebook ma'am...")
            webbrowser.open("https://www.facebook.com")
            
            
          elif 'temperature'.lower() in query.lower():
            search="temperature in delhi"
            url = f"https://www.google.com/search?q={search}"
            r= requests.get(url)
            data = BeautifulSoup(r.text,"html.parser")
            temp = data.find("div", class_="BNeaWE").text
            speak(f"current{search} is {temp}")
            
          elif 'weather'.lower() in query.lower():
            search="weather in delhi"
            url = f"https://www.google.com/search?q={search}"
            r= requests.get(url)
            data = BeautifulSoup(r.text,"html.parser")
            temp = data.find("div", class_="BNeawe").text
            speak(f"current{search} is {temp}")  
            
          elif "set an alarm" in query:
            print("input time example:- 10 and  10 and 10")
            speak("set the time")
            a= input("Please tell the time :-")
            alarm(a)
            speak("done, ma'am")
          
          elif 'now its time to sleep'.lower() in query.lower():
            speak("Going to sleep , ma'am")   
            exit()
            
          elif "remember that" in query:
            rememberMessage = query.replace("remember that" , "")
            rememberMessage = query.replace("handy" , "")  
            speak("You told me to "+ rememberMessage)
            remember = open("remember.txt" , "w")
            remember.write(rememberMessage)
            remember.close()
            
          elif "what do you remember" in query:
            remember=open("remember.txt" , "r") 
            speak("You told me "+ remember.read())   
          
          elif 'go to sleep' in query or 'its time to sleep' in query:
            speak("Ok ma'am , You can reach me anytime") 
            
            
             
          
        
 
         
          
          
          
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
              
    
    
    
    
    
    
    
    
    
    


















































































































  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  





































































































              