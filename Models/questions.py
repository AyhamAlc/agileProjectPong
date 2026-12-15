#Prompt questions for international students in Gothenburg. Questions are short and easy to start the conversation nothing about politics, religion, money, grades or relationships.
import random

QUESTIONS = [
    #Home and Culture#
    "Teach a tongue twister in your mother language.",
    "Name a weird home dish—like lakrits—to try!",
    "Favorite traditional dish from your country.",
    "Best or Grand festival in your country.",
    "Name one famous animal from your country.",

    #Life in Gothenburg
    "One thing you regret about packing after arrived Gothenburg.",
    "Fika: Coffee, tea or hot chocolate?",
    "Haga bullar or kanelbullar?",
    "GU has a Nobel prize winner-guess the field",
    "Strangest thing you have experienced in Gothenburg so far.",   

    #Student Life
    "Morning person or night owl?",
    "Who is your favorite youtube creator?",
    "Your favorite study tool.",
    "Favorite way to relax after class?",
    "Name a skill you want to learn."
    
    # Leisure
    "Background of your computer or phone."
    "Story of your name.",
    "The last movie you watched.",
    "Current song on repeat.",
    "Hidden talent you have but never told anyone."

]

def get_random_question(last_question=None):
    questions = random.choice(QUESTIONS)
    while questions == last_question:
        questions = random.choice(QUESTIONS)
    return questions