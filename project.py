import random
print("Hello, I'm your friendly chatbot")
input()
print("what is your name?")
name = input()
print("Nice to meet you,", name)
print("How are you feeling today?")
feeling = input()

if feeling == "good":
    print("I'm glad to hear that!")

elif feeling == "sad":
    print("""Thats not good to hear, Here are some suggestions to help you cheer up:
-go outside for a walk.
-connect with friends and socialise
-do something you enjoy""")

elif feeling == "angry":
    print("""That's not good. Here are some methods to calm yourself down:
-take deep breaths
-do something mindful
-step away from the source""")
    
elif feeling == "scared" or feeling == "worried" or feeling == "anxious":
    print("""okay, thanks for sharing that with me. Here are some ways to calm down and clear your head:
-take deep breaths
-dedicate a specific time to address these worries
-focus on one of your hobbies""")
    
else:
    print("I'm not quite sure how to help you with that feeling, but im hear to listen.")
    
print("What are your hobbies?")
hobby = input()

hobby_responses = [
    "That sounds like a great way to spend your time!",
    "Oh, interesting!",
    "Nice! It’s always good to have something you’re passionate about.",
    "That sounds fun! Thanks for sharing that with me."
]

bot_reply = random.choice(hobby_responses)
print(bot_reply)

print("It was nice talking to you,",name)




    

    
    

    