import os
import pygame


TEXT = {
    # english
    "en": {
        # menu.py
        "game_title": "Pong Game",
        "play": "Play",
        "tutorial": "Tutorial",
        "one_player": "1 player",
        "two_player": "2 players",
        "high_scores": "High Scores",
        "quit": "Quit",
        "back": "Back",
        "select_mode": "Select mode",

        # game.py
        "enter_names": "Enter player names",
        "player_1": "Player 1",
        "player_2": "Player 2",

        # game_over.py
        "game_over": "GAME OVER - MATCH ENDED",
        "winner_title": "{name} Wins!",
        "winner_message": "Congratulations {name} reached the target!",
        "missed_ball": "You missed the ball",
        "survived_time": "You survived {seconds} s",
        "replay": "Replay",
        "main_menu": "Main Menu",

        # high_score.py
        "top_results": "Top match results",
        "choose_mode": "Choose a game mode",
        "single_player_mode": "Single Player",
        "two_player_mode": "Two Player",
        "leaderboard": "Leaderboard",
        "beat_record": "Beat the best record!",
        "rank": "Rank",
        "player": "Player",
        "points": "Points",
        "wins": "Wins",
        "losses": "Losses",
        "win_rate": "Win Rate",
        "best_streak": "Best Streak",
        "best_time": "Best Time",
        "no_players": "No players yet",
        "unknown_player": "Unknown",
        "return_to_menu": "Return to Menu",

        # hud.py
        "paused": "GAME PAUSED",
        "click_esc": "Press ESC or click > to resume",

        #rally.py
        "rally": "Rally: {count}",
        "question_title": "Talk about it!", 
        "best_rally": "Best Rally: {count}",
        "rally_nice": "Nice Rally!",
        "rally_amazing": "Amazing Rally!",
        "rally_close": "Close to win!",

        # main.py
        "window_title": "Pong",

        # settings
        "settings": "Settings",
        "language": "Language",
        "ball_color": "Ball color",
        "paddle_color": "Paddle color",
        "table_color": "Table color",

        # instruction.py
        "how_to_play": "How to Play",
        "instructions": "Instructions",
        "instructions_sub": "Controls and rules for each game mode",
        "single_player_section": "Single Player Mode",
        "two_player_section": "Two Player Mode",
        "sp_controls": "Controls: Use the 'W' and 'S' keys to move your paddle.",
        "sp_objective": "Objective: Keep the ball in play against the far wall.",
        "sp_game_over": "Game Over: The game ends as soon as a goal is scored.",
        "sp_scoring": "Scoring: Your total survival time is calculated at the end.",
        "tp_controls": "Controls: Left paddle uses 'W' and 'S'; right paddle uses 'Up' and 'Down' keys.",
        "tp_serving": "Serving: After a goal, the ball oscillates along the serving paddle.",
        "tp_throwing": "Throwing: Press 'SPACE' to throw the ball at an angle based on its position.",
        "tp_game_over": "Game Over: The first player to reach 8 goals wins the match.",
        "pu_appearence": "Power-ups appear at random spots every 5-15 seconds.",
        "pu_pickup": "Hit one with the ball to pick it up.",
        "pu_paddle_increment": "Big Paddle: your paddle is 50% longer for 10 seconds.",
        "pu_ball_decrease": "Small Ball: the ball is 50% smaller for 10 seconds.",
        "start_game": "Start Game",

        # GameState.py
        "spacebar_serve": "Press Spacebar to Serve!",

        # card.py
        "icebreaker_ques": "Icebreaker Question",
        "question_controls": "N - New question | Enter - Continue",
    },

    # swedish
    "sv": {
        # menu.py
        "game_title": "Pong Game",
        "play": "Spela",
        "tutorial": "Instruktioner",
        "one_player": "1 spelare",
        "two_player": "2 spelare",
        "high_scores": "Topplista",
        "quit": "Avsluta",
        "back": "Tillbaka",
        "select_mode": "Välj läge",

        # game.py
        "enter_names": "Ange spelarnamn",
        "player_1": "Spelare 1",
        "player_2": "Spelare 2",

        # game_over.py
        "game_over": "SPELET ÄR SLUT - MATCHEN AVSLUTAD",
        "winner_title": "{name} vinner!",
        "winner_message": "Grattis {name}, du nådde målet!",
        "missed_ball": "Du missade bollen",
        "survived_time": "Du klarade dig i {seconds} s",
        "replay": "Spela igen",
        "main_menu": "Huvudmeny",

        # high_score.py
        "top_results": "Bästa matchresultat",
        "choose_mode": "Välj spelläge",
        "single_player_mode": "En spelare",
        "two_player_mode": "Två spelare",
        "leaderboard": "Resultattavla",
        "beat_record": "Slå rekordet!",
        "rank": "Placering",
        "player": "Spelare",
        "points": "Poäng",
        "wins": "Vinster",
        "losses": "Förluster",
        "win_rate": "Vinstandel",
        "best_streak": "Bästa svit",
        "best_time": "Bästa tid",
        "no_players": "Inga spelare än",
        "unknown_player": "Okänd",
        "return_to_menu": "Tillbaka till menyn",

        # hud.py
        "paused": "SPELET PAUSAT",
        "click_esc": "Tryck ESC eller klicka på > för att fortsätta",

        # rally.py
        "rally": "Bollduell: {count}",
        "question_title": "Prata om det!",
        "best_rally": "Bästa bollduell: {count}",
        "rally_nice": "Snyggt!",
        "rally_amazing": "Grym bollduell!",
        "rally_close": "Nära vinsten!",
        
        # main.py
        "window_title": "Pong",

        # settings
        "settings": "Inställningar",
        "language": "Språk",
        "ball_color": "Bollfärg",
        "paddle_color": "Racketfärg",
        "table_color": "Bordsfärg",

        # instruction.py
        "how_to_play": "Så spelar du",
        "instructions": "Instruktioner",
        "instructions_sub": "Kontroller och regler för varje spelläge",
        "single_player_section": "Enspelarläge",
        "two_player_section": "Tvåspelarläge",
        "sp_controls": "Kontroller: Använd tangenterna 'W' och 'S' för att flytta din racket.",
        "sp_objective": "Mål: Håll bollen i spel mot den bortre väggen.",
        "sp_game_over": "Slut: Spelet tar slut så fort ett mål görs.",
        "sp_scoring": "Poäng: Din totala tid räknas ut i slutet.",
        "tp_controls": "Kontroller: Vänster racket använder 'W' och 'S'; höger racket använder piltangenterna upp och ner.",
        "tp_serving": "Serve: Efter ett mål glider bollen fram och tillbaka längs den servande racketen.",
        "tp_throwing": "Kast: Tryck på MELLANSLAG för att kasta bollen i en vinkel som beror på dess position.",
        "tp_game_over": "Slut: Den första spelaren som gör 8 mål vinner matchen.",
        "pu_appearence": "Power-ups dyker upp på slumpmässiga platser var 5-15:e sekund.",
        "pu_pickup": "Träffa en med bollen för att ta upp den.",
        "pu_paddle_increment": "Stor racket: din racket blir 50 % längre i 10 sekunder.",
        "pu_ball_decrease": "Liten boll: bollen blir 50 % mindre i 10 sekunder.",
        "start_game": "Starta spelet",

        # GameState.py
        "spacebar_serve": "Tryck på mellanslag för att serva!",

        # card.py
        "icebreaker_ques": "Lära känna-fråga",
        "question_controls": "N - Ny fråga | Enter - Fortsätt",
    },

    # ukrainian
    "uk": {
        # menu.py
        "game_title": "Pong Game",
        "play": "Грати",
        "tutorial": "Інструкція",
        "one_player": "1 гравець",
        "two_player": "2 гравці",
        "high_scores": "Рекорди",
        "quit": "Вийти",
        "back": "Назад",
        "select_mode": "Оберіть режим",

        # game.py
        "enter_names": "Введіть імена гравців",
        "player_1": "Гравець 1",
        "player_2": "Гравець 2",

        # game_over.py
        "game_over": "ГРУ ЗАВЕРШЕНО - МАТЧ ЗАКІНЧЕНО",
        "winner_title": "{name} перемагає!",
        "winner_message": "Вітаємо, {name}! Мету досягнуто!",
        "missed_ball": "М'яч пропущено",
        "survived_time": "Час у грі: {seconds} с",
        "replay": "Грати знову",
        "main_menu": "Головне меню",

        # high_score.py
        "top_results": "Найкращі результати матчів",
        "choose_mode": "Оберіть режим гри",
        "single_player_mode": "Один гравець",
        "two_player_mode": "Два гравці",
        "leaderboard": "Таблиця лідерів",
        "beat_record": "Побийте найкращий рекорд!",
        "rank": "Місце",
        "player": "Гравець",
        "points": "Очки",
        "wins": "Перемоги",
        "losses": "Поразки",
        "win_rate": "Відсоток перемог",
        "best_streak": "Найкраща серія",
        "best_time": "Найкращий час",
        "no_players": "Поки що немає гравців",
        "unknown_player": "Невідомий",
        "return_to_menu": "Повернутися до меню",

        # hud.py
        "paused": "ГРУ ПРИЗУПИНЕНО",
        "click_esc": "Натисніть ESC або > щоб продовжити",

        # rally.py
        "rally": "Розіграш: {count}",
        "question_title": "Поговоріть про це!",
        "best_rally": "Найкращий розіграш: {count}",
        "rally_nice": "Чудово!",
        "rally_amazing": "Неймовірний розіграш!",
        "rally_close": "Перемога близько!",

        # main.py
        "window_title": "Pong",

        # settings
        "settings": "Налаштування",
        "language": "Мова",
        "ball_color": "Колір м'яча",
        "paddle_color": "Колір ракетки",
        "table_color": "Колір столу",

        # instruction.py
        "how_to_play": "Як грати",
        "instructions": "Інструкції",
        "instructions_sub": "Керування та правила для кожного режиму",
        "single_player_section": "Режим для одного гравця",
        "two_player_section": "Режим для двох гравців",
        "sp_controls": "Керування: клавіші 'W' і 'S' рухають вашу ракетку.",
        "sp_objective": "Мета: утримуйте м'яч у грі біля дальньої стіни.",
        "sp_game_over": "Кінець гри: гра закінчується, щойно забито гол.",
        "sp_scoring": "Рахунок: наприкінці підраховується ваш загальний час у грі.",
        "tp_controls": "Керування: ліва ракетка — 'W' і 'S'; права ракетка — стрілки вгору і вниз.",
        "tp_serving": "Подача: після гола м'яч рухається вздовж ракетки гравця, що подає.",
        "tp_throwing": "Кидок: натисніть ПРОБІЛ, щоб кинути м'яч під кутом, що залежить від його положення.",
        "tp_game_over": "Кінець гри: перемагає гравець, який першим заб'є 8 голів.",
        "pu_appearence": "Бонуси з'являються у випадкових місцях кожні 5-15 секунд.",
        "pu_pickup": "Влучіть у бонус м'ячем, щоб підібрати його.",
        "pu_paddle_increment": "Велика ракетка: ваша ракетка стає на 50% довшою на 10 секунд.",
        "pu_ball_decrease": "Малий м'яч: м'яч стає на 50% меншим на 10 секунд.",
        "start_game": "Почати гру",

        # GameState.py
        "spacebar_serve": "Натисніть пробіл для подачі!",

        # card.py
        "icebreaker_ques": "Запитання для знайомства",
        "question_controls": "N - Нове запитання | Enter - Продовжити",
    },

    # bengali
    "bn": {
        # menu.py
        "game_title": "Pong Game",
        "play": "খেলুন",
        "tutorial": "নির্দেশিকা",
        "one_player": "১ জন খেলোয়াড়",
        "two_player": "২ জন খেলোয়াড়",
        "high_scores": "সর্বোচ্চ স্কোর",
        "quit": "প্রস্থান",
        "back": "ফিরে যান",
        "select_mode": "মোড নির্বাচন করুন",

        # game.py
        "enter_names": "খেলোয়াড়দের নাম লিখুন",
        "player_1": "খেলোয়াড় ১",
        "player_2": "খেলোয়াড় ২",

        # game_over.py
        "game_over": "খেলা শেষ - ম্যাচ সমাপ্ত",
        "winner_title": "{name} জিতেছে!",
        "winner_message": "অভিনন্দন, {name}! লক্ষ্য পূরণ হয়েছে!",
        "missed_ball": "বল মিস হয়েছে",
        "survived_time": "খেলার সময়: {seconds} সেকেন্ড",
        "replay": "আবার খেলুন",
        "main_menu": "প্রধান মেনু",

        # high_score.py
        "top_results": "সেরা ম্যাচের ফলাফল",
        "choose_mode": "গেম মোড বেছে নিন",
        "single_player_mode": "এক খেলোয়াড়",
        "two_player_mode": "দুই খেলোয়াড়",
        "leaderboard": "লিডারবোর্ড",
        "beat_record": "সেরা রেকর্ড ভাঙুন!",
        "rank": "স্থান",
        "player": "খেলোয়াড়",
        "points": "পয়েন্ট",
        "wins": "জয়",
        "losses": "পরাজয়",
        "win_rate": "জয়ের হার",
        "best_streak": "সেরা ধারা",
        "best_time": "সেরা সময়",
        "no_players": "এখনও কোনো খেলোয়াড় নেই",
        "unknown_player": "অজানা",
        "return_to_menu": "মেনুতে ফিরে যান",

        # hud.py
        "paused": "খেলা বিরতিতে",
        "click_esc": "আবার শুরু করতে ESC চাপুন বা > ক্লিক করুন",

        # rally.py
        "rally": "র‍্যালি: {count}",
        "question_title": "এটা নিয়ে কথা বলো!",
        "best_rally": "সেরা র‍্যালি: {count}",
        "rally_nice": "দারুণ!",
        "rally_amazing": "অসাধারণ র‍্যালি!",
        "rally_close": "জয় খুব কাছে!",

        # main.py
        "window_title": "Pong",

        # settings
        "settings": "সেটিংস",
        "language": "ভাষা",
        "ball_color": "বলের রং",
        "paddle_color": "প্যাডেলের রং",
        "table_color": "টেবিলের রং",

        # instruction.py
        "how_to_play": "কীভাবে খেলবেন",
        "instructions": "নির্দেশাবলী",
        "instructions_sub": "প্রতিটি গেম মোডের নিয়ন্ত্রণ ও নিয়ম",
        "single_player_section": "এক খেলোয়াড় মোড",
        "two_player_section": "দুই খেলোয়াড় মোড",
        "sp_controls": "নিয়ন্ত্রণ: প্যাডেল সরাতে 'W' ও 'S' কী ব্যবহার করুন।",
        "sp_objective": "লক্ষ্য: দূরের দেয়ালের দিকে বল খেলায় রাখুন।",
        "sp_game_over": "খেলা শেষ: গোল হলেই খেলা শেষ হয়ে যায়।",
        "sp_scoring": "স্কোর: শেষে আপনার মোট খেলার সময় হিসাব করা হয়।",
        "tp_controls": "নিয়ন্ত্রণ: বাম প্যাডেল 'W' ও 'S'; ডান প্যাডেল উপর ও নিচের তীর কী ব্যবহার করে।",
        "tp_serving": "সার্ভ: গোলের পর বলটি সার্ভকারী প্যাডেল বরাবর দুলতে থাকে।",
        "tp_throwing": "ছোড়া: বলের অবস্থান অনুযায়ী কোণে ছুড়তে SPACE চাপুন।",
        "tp_game_over": "খেলা শেষ: যে খেলোয়াড় প্রথমে ৮টি গোল করবে সে ম্যাচ জিতবে।",
        "pu_appearence": "প্রতি ৫-১৫ সেকেন্ডে মাঠের এলোমেলো জায়গায় পাওয়ার-আপ দেখা যায়।",
        "pu_pickup": "পাওয়ার-আপ তুলতে বল দিয়ে সেটিতে আঘাত করুন।",
        "pu_paddle_increment": "বড় প্যাডেল: আপনার প্যাডেল ১০ সেকেন্ডের জন্য ৫০% লম্বা হয়।",
        "pu_ball_decrease": "ছোট বল: বলটি ১০ সেকেন্ডের জন্য ৫০% ছোট হয়।",
        "start_game": "খেলা শুরু করুন",

        # GameState.py
        "spacebar_serve": "সার্ভ করতে স্পেসবার চাপুন!",

        # card.py
        "icebreaker_ques": "পরিচিত হওয়ার প্রশ্ন",
        "question_controls": "N - নতুন প্রশ্ন | Enter - চালিয়ে যাও",
    },

    # mandarin
    "zh": {
        # menu.py
        "game_title": "Pong Game",
        "play": "开始游戏",
        "tutorial": "游戏教程",
        "one_player": "单人模式",
        "two_player": "双人模式",
        "high_scores": "高分榜",
        "quit": "退出",
        "back": "返回",
        "select_mode": "选择模式",

        # game.py
        "enter_names": "输入玩家名称",
        "player_1": "玩家 1",
        "player_2": "玩家 2",

        # game_over.py
        "game_over": "游戏结束 - 比赛已结束",
        "winner_title": "{name} 获胜！",
        "winner_message": "恭喜 {name} 达成目标！",
        "missed_ball": "你没接住球",
        "survived_time": "你坚持了 {seconds} 秒",
        "replay": "再玩一次",
        "main_menu": "主菜单",

        # high_score.py
        "top_results": "最佳比赛成绩",
        "choose_mode": "选择游戏模式",
        "single_player_mode": "单人模式",
        "two_player_mode": "双人模式",
        "leaderboard": "排行榜",
        "beat_record": "打破最佳纪录！",
        "rank": "排名",
        "player": "玩家",
        "points": "得分",
        "wins": "胜场",
        "losses": "负场",
        "win_rate": "胜率",
        "best_streak": "最佳连胜",
        "best_time": "最佳时间",
        "no_players": "暂无玩家",
        "unknown_player": "未知",
        "return_to_menu": "返回菜单",

        # hud.py
        "paused": "游戏已暂停",
        "click_esc": "按 ESC 或点击 > 继续",

        # rally.py
        "rally": "对打：{count}",
        "question_title": "聊一聊！",
        "best_rally": "最长对打：{count}",
        "rally_nice": "漂亮！",
        "rally_amazing": "精彩对打！",
        "rally_close": "胜利就在眼前！",

        # main.py
        "window_title": "Pong",

        # settings
        "settings": "设置",
        "language": "语言",
        "ball_color": "球的颜色",
        "paddle_color": "球拍颜色",
        "table_color": "球桌颜色",

        # instruction.py
        "how_to_play": "玩法说明",
        "instructions": "游戏说明",
        "instructions_sub": "各游戏模式的操作与规则",
        "single_player_section": "单人模式",
        "two_player_section": "双人模式",
        "sp_controls": "操作：使用 'W' 和 'S' 键移动你的球拍。",
        "sp_objective": "目标：对着远处的墙击球，让球保持在场内。",
        "sp_game_over": "游戏结束：一旦失球，游戏立即结束。",
        "sp_scoring": "计分：结束时计算你坚持的总时间。",
        "tp_controls": "操作：左侧球拍使用 'W' 和 'S'；右侧球拍使用上下方向键。",
        "tp_serving": "发球：进球后，球会沿发球方的球拍来回移动。",
        "tp_throwing": "抛球：按空格键，根据球的位置以一定角度抛出。",
        "tp_game_over": "游戏结束：先进 8 球的玩家赢得比赛。",
        "pu_appearence": "每隔5到15秒，场地上的随机位置会出现道具。",
        "pu_pickup": "用球击中道具即可拾取。",
        "pu_paddle_increment": "加长球拍：你的球拍变长50%，持续10秒。",
        "pu_ball_decrease": "缩小球：球缩小50%，持续10秒。",
        "start_game": "开始游戏",

        # GameState.py
        "spacebar_serve": "按空格键发球！",

        # card.py
        "icebreaker_ques": "破冰问题",
        "question_controls": "N - 新问题 | Enter - 继续",
    },
}

current_language = "en"

def set_language(code):
    global current_language
    current_language = code

LANGUAGES = {
    "en": "English",
    "sv": "Svenska",
    "uk": "Українська",
    "bn": "বাংলা",
    "zh": "中文",
}

def get_language():
    return current_language

def next_language():
    codes = list(LANGUAGES)
    i = codes.index(current_language)
    set_language(codes[(i + 1) % len(codes)])

def t(key, **values):
    return TEXT[current_language][key].format(**values)

font_path = os.path.join(os.path.dirname(__file__), "fonts")

other_fonts = {
    "bn": ("NotoSansBengali-Regular.ttf", 0.8),
    "zh": ("NotoSansSC-Regular.ttf", 0.8),
}

font_cache = {}

def get_font(size, original=None, bold=False):
    key = (current_language, size, original, bold)
    if key not in font_cache:
        if current_language in other_fonts:
            file, scale = other_fonts[current_language]
            font = pygame.font.Font(os.path.join(font_path, file), int(size * scale))
            if current_language == "bn":
                font.set_script("Beng")
        else:
            font = pygame.font.Font(original, size)
        font.bold = bold
        font_cache[key] = font
    return font_cache[key]