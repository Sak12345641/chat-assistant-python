import datetime
import time
presentHour=datetime.datetime.now().hour
name=input("Welcome,Enter Your Name:")
if 5<= presentHour <=11:
    print("Good Morning💖",name)
elif 11<= presentHour <=17:
    print("Good Afternoon🙂",name)
elif 17<=presentHour<=20:
    print("Good Evening🥰",name)
else:
    print("Good Night🤩",name)

print("Namaste!🙏Welcome to Your  ChatBot")
print("You can ask me basic question,type 'bye' to exit from the bot")
responses={
    "hello":"Hi, How can I help you? 🤷‍♂️",
    "how are you" : "I am very fine. Thank you ❤",
    "who are you": "I am smart AI chatbot 😎",
    "motivate me":"Keep going. Every bug of your project makes you a better developer😊 ",
    "happy":"Great to hear that",
    "what is python ":"python is powerful high level programing language -it can do AI,automation, and much more!",
    "sad": "Don’t worry! Even code breaks sometimes, but it alwaysruns again 😊",
    "happy": "That’s great to hear! Keep that positive energy going🎉",
    "time": f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}",
    "bye": "Goodbye! Keep learning and keep smiling 😊"

}
def getResponseOfBot(userQuestion):
    userQuestion=userQuestion.lower()
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]
    return "I am not able to tell that yet. I am still in learning mode"
while True:
    userInput=input("Please ask your question:")
    reply=getResponseOfBot(userInput)
    time.sleep(1) 
    print("Bot Responses:",reply)
    if "bye" in userInput.lower():
        print("Goodbye! Keep learning and keep smiling😃")
        break
