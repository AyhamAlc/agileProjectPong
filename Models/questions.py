#Prompt questions for international students in Gothenburg. Questions are short and easy to start the conversation nothing about politics, religion, money, grades or relationships.
import random
from Shared.translations import get_language

QUESTIONS = {
    "en": [
    #Home and Culture#
    "Teach a tongue twister in your mother language.",
    "Name a weird home dish—like lakrits—to try!",
    "What is your favourite dish from home?",
    "What is the biggest festival in your country?",
    "Name one famous animal from your country.",

    #Life in Gothenburg
    "What do you wish you had packed for Gothenburg?",
    "Fika: Coffee, tea or hot chocolate?",
    "Giant Haga bun or normal kanelbulle?",
    "Guess: in which field did a GU researcher win a Nobel Prize?",  # answer: medicine (Arvid Carlsson, 2000)
    "What is the strangest thing you have seen in Gothenburg?",  

    #Student Life
    "Morning person or night owl?",
    "Who is your favorite youtube creator?",
    "What is your favourite study tool?",
    "How do you relax after class?",
    "Name a skill you want to learn.",
    
    # Leisure
    "Background of your computer or phone.",
    "Story of your name.",
    "The last movie you watched.",
    "Current song on repeat.",
    "Hidden talent you have but never told anyone."],
    "sv": [
        "Lär oss en tungvrickare på ditt språk!",
        "Nämn ett konstigt godis hemifrån, som svensk lakrits!",
        "Vilken är din favoriträtt hemifrån?",
        "Vilken är den största högtiden i ditt land?",
        "Nämn ett känt djur från ditt land.",
        "Vad önskar du att du hade packat för Göteborg?",
        "Fika: kaffe, te eller varm choklad?",
        "Stor Hagabulle eller vanlig kanelbulle?",
        "Gissa: inom vilket område fick en GU-forskare Nobelpriset?",
        "Vad är det konstigaste du har sett i Göteborg?",
        "Morgonmänniska eller nattuggla?",
        "Vem är din favorit-youtuber?",
        "Vilket är ditt bästa studieverktyg?",
        "Hur kopplar du av efter lektionen?",
        "Nämn något du vill lära dig.",
        "Bakgrundsbilden på din dator eller mobil.",
        "Historien bakom ditt namn.",
        "Den senaste filmen du såg.",
        "Låten du har på repeat just nu.",
        "En dold talang du aldrig har berättat om.",
    ],
    "uk": [
        "Навчи нас скоромовки твоєю мовою!",
        "Назви дивну закуску з дому, як-от шведська лакриця!",
        "Яка твоя улюблена страва з дому?",
        "Яке найбільше свято у твоїй країні?",
        "Назви відому тварину з твоєї країни.",
        "Що варто було взяти з собою до Гетеборга?",
        "Фіка: кава, чай чи гарячий шоколад?",
        "Велика булочка Haga чи звичайна булочка з корицею?",
        "Вгадай: у якій галузі вчений з GU отримав Нобелівську премію?",
        "Що найдивніше ти бачив у Гетеборзі?",
        "Жайворонок чи сова?",
        "Хто твій улюблений ютубер?",
        "Який твій улюблений інструмент для навчання?",
        "Як ти відпочиваєш після пар?",
        "Назви навичку, якої хочеш навчитися.",
        "Заставка на твоєму комп’ютері чи телефоні.",
        "Історія твого імені.",
        "Останній фільм, який ти дивився.",
        "Пісня, яка зараз у тебе на повторі.",
        "Прихований талант, про який ти нікому не казав.",
    ],
    "bn": [
        "তোমার ভাষায় একটা টাং টুইস্টার শেখাও!",
        "বাড়ির একটা অদ্ভুত খাবারের নাম বলো, যেমন সুইডিশ লাকরিৎস!",
        "বাড়ির কোন খাবার তোমার সবচেয়ে প্রিয়?",
        "তোমার দেশের সবচেয়ে বড় উৎসব কোনটি?",
        "তোমার দেশের একটা বিখ্যাত প্রাণীর নাম বলো।",
        "গোথেনবার্গে কী নিয়ে এলে ভালো হতো?",
        "ফিকা: কফি, চা নাকি হট চকলেট?",
        "বড় হাগা বান নাকি সাধারণ দারুচিনি বান?",
        "অনুমান করো: GU-র একজন গবেষক কোন বিষয়ে নোবেল পেয়েছেন?",
        "গোথেনবার্গে দেখা সবচেয়ে অদ্ভুত জিনিস কী?",
        "সকালের মানুষ নাকি রাতজাগা পেঁচা?",
        "তোমার প্রিয় ইউটিউবার কে?",
        "পড়াশোনার জন্য তোমার প্রিয় টুল কোনটি?",
        "ক্লাসের পরে তুমি কীভাবে বিশ্রাম নাও?",
        "এমন একটা দক্ষতার নাম বলো যা তুমি শিখতে চাও।",
        "তোমার কম্পিউটার বা ফোনের ওয়ালপেপার।",
        "তোমার নামের পেছনের গল্প।",
        "শেষ যে সিনেমাটা দেখেছ।",
        "এখন যে গানটা বারবার শুনছ।",
        "এমন একটা লুকানো প্রতিভা যা কাউকে বলোনি।",
    ],
    "zh": [
        "用你的母语教大家一个绕口令！",
        "说一种家乡的奇怪零食，比如瑞典的甘草糖！",
        "你最喜欢的家乡菜是什么？",
        "你们国家最盛大的节日是什么？",
        "说一种你们国家的著名动物。",
        "来哥德堡时，你后悔没带什么？",
        "Fika：咖啡、茶还是热巧克力？",
        "Haga大肉桂卷还是普通肉桂卷？",
        "猜猜看：哥德堡大学的研究者在哪个领域获得了诺贝尔奖？",
        "你在哥德堡见过最奇怪的事是什么？",
        "早起的鸟还是夜猫子？",
        "你最喜欢的YouTube博主是谁？",
        "你最喜欢的学习工具是什么？",
        "下课后你怎么放松？",
        "说一个你想学的技能。",
        "你的电脑或手机壁纸。",
        "你名字背后的故事。",
        "你最近看的一部电影。",
        "你最近单曲循环的歌。",
        "一个你从没告诉别人的隐藏才艺。",
    ],

}
# return a question in the user's language, if not available return in English
def get_question(language=None):
    language = get_language()
    return QUESTIONS.get(language, QUESTIONS["en"])

def get_random_question(last_question=None):
    questions = get_question()
    questions = random.choice(questions)
    while questions == last_question and len(questions) > 1:
        questions = random.choice(questions)
    return questions

# Select a random question in 2P mode
def get_multiplayer_question(last_question=None):
    questions = get_question()
    available_questions = [q for q in questions if q != last_question]
    return random.choice(available_questions or questions)