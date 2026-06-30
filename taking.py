print("hi there this is pip your own personalised chat-bot")
responses = {
    "hi": "Hello! How are you?",
    "hey": "Hi, how are you?",
    "hello": "Hey there! How’s it going?",
    "good morning": "Good morning! Hope you have a great day ahead.",
    "good evening": "Good evening! How was your day?",
    "i am fine": "Alright, good. That’s great news!",
    "i am good": "Awesome! Glad to hear that.",
    "i'm not feeling good": "you’ll be fine i have fath in you. Take care of yourself.",
    "bye": "Goodbye! Have a nice day.",
    "see you": "See you soon!",
    "good night": "Good night! Sleep well.",
    "thank you": "You’re welcome!",
    "tell me a joke": "Why don’t programmers like nature?    Too many bugs!"
}

while True :
    a=(input()).lower()
    for key in responses:
        if key == a:
            print(responses[key])

    if a =="bye":
        break
    if a =="see you":
        break
        
