# mainMenu()
# howtoPlay()
# playGame()
# loadLibrary
#   easy
#   medium
#   hard

import time
program = True


def mainMenu():
    introduction_animation = [
        r'''
        .----------------.  .----------------.  .----------------. 
        | .--------------. || .--------------. || .--------------. |
        | |  _________   | || | _____  _____ | || |    ______    | |
        | | |  _   _  |  | || ||_   _||_   _|| || |  .' ___  |   | |
        | | |_/ | | \_|  | || |  | |    | |  | || | / .'   \_|   | |
        | |     | |      | || |  | '    ' |  | || | | |    ____  | |
        | |    _| |_     | || |   \ `--' /   | || | \ `.___]  _| | |
        | |   |_____|    | || |    `.__.'    | || |  `._____.'   | |
        | |              | || |              | || |              | |
        | '--------------' || '--------------' || '--------------' |
        '----------------'  '----------------'  '----------------' 
        ''',
        r'''
        .----------------.  .----------------. 
        | .--------------. || .--------------. |
        | |     ____     | || |  _________   | |
        | |   .'    `.   | || | |_   ___  |  | |
        | |  /  .--.  \  | || |   | |_  \_|  | |
        | |  | |    | |  | || |   |  _|      | |
        | |  \  `--'  /  | || |  _| |_       | |
        | |   `.____.'   | || | |_____|      | |
        | |              | || |              | |
        | '--------------' || '--------------' |
        '----------------'  '----------------' 
        ''',
        r'''
        .----------------.  .----------------.  .----------------.  .----------------.  .----------------. 
        | .--------------. || .--------------. || .--------------. || .--------------. || .--------------. |
        | | _____  _____ | || |     ____     | || |  _______     | || |  ________    | || |    _______   | |
        | ||_   _||_   _|| || |   .'    `.   | || | |_   __ \    | || | |_   ___ `.  | || |   /  ___  |  | |
        | |  | | /\ | |  | || |  /  .--.  \  | || |   | |__) |   | || |   | |   `. \ | || |  |  (__ \_|  | |
        | |  | |/  \| |  | || |  | |    | |  | || |   |  __ /    | || |   | |    | | | || |   '.___`-.   | |
        | |  |   /\   |  | || |  \  `--'  /  | || |  _| |  \ \_  | || |  _| |___.' / | || |  |`\____) |  | |
        | |  |__/  \__|  | || |   `.____.'   | || | |____| |___| | || | |________.'  | || |  |_______.'  | |
        | |              | || |              | || |              | || |              | || |              | |
        | '--------------' || '--------------' || '--------------' || '--------------' || '--------------' |
        '----------------'  '----------------'  '----------------'  '----------------'  '----------------' 
        ''',
        r'''
                         ,---.
                        / /"`.\.--"""--./,'"\ \
                        \ \    _       _    / /
                         `./  / __   __ \  \,' 
                          /    /_O)_(_O\    \
                          |  .-'  ___  `-.  |
                       .--|       \_/       |--.
                     ,'    \   \   |   /   /    `.
                    /       `.  `--^--'  ,'       \
                 .-"""""-.    `--.___.--'     .-"""""-.
        .-----------/         \------------------/         \--------------.
        | .---------\         /----------------- \         /------------. |
        | |          `-`--`--'                    `--'--'-'             | |
        | |                                                             | |
        |  ___ ___   ____  ____  ____       ___ ___    ___  ____   __ __  |
        | |   |   | /    ||    ||    \     |   |   |  /  _]|    \ |  |  | |
        | | _   _ ||  o  | |  | |  _  |    | _   _ | /  [_ |  _  ||  |  | |
        | |  \_/  ||     | |  | |  |  |    |  \_/  ||    _]|  |  ||  |  | |
        | |   |   ||  _  | |  | |  |  |    |   |   ||   [_ |  |  ||  :  | |
        | |   |   ||  |  | |  | |  |  |    |   |   ||     ||  |  ||     | |
        | |___|___||__|__||____||__|__|    |___|___||_____||__|__| \__,_| |
        | |                                                             | |
        | |                                                             | |
        | |        ┌───┐                                                | |
        | |        │ 1 │ Play Game                                      | |
        | |        └───┘                                                | |
        | |        ┌───┐                                                | |
        | |        │ 2 │ Instructions                                   | |
        | |        └───┘                                                | |
        | |        ┌───┐                                                | |
        | |        │ 3 │ Exit                                           | |
        | |        └───┘                                                | |
        | |                                                             | |
        | |_____________________________________________________________| |
        |_________________________________________________________________|
                       )__________|__|__________(
                      |            ||            |
                      |____________||____________|
                        ),-----.(      ),-----.(
                      ,'   ==.   \    /  .==    `.
                     /            )  (            \
                     `==========='    `==========='
        '''
    ]

    for word in introduction_animation:
        print(word)
        time.sleep(0.5)

    choice = int(input("Enter your choice ==> :"))
    return choice


def howToPlay():
    print(
        r'''
   __________________________________________________________
 / \                                                          \.
|   |                                                         |.
 \_ |                                                         |.
    |                                                         |.
    |   _   _                 _          ____  _              |.
    |  | | | | _____      __ | |_ ___   |  _ \| | __ _ _   _  |.
    |  | |_| |/ _ \ \ /\ / / | __/ _ \  | |_) | |/ _` | | | | |.
    |  |  _  | (_) \ V  V /  | || (_) | |  __/| | (_| | |_| | |.
    | |_| |_|\___/ \_/\_/    \__\___/  |_|   |_|\__,_|\__, |  |.
    |                                                 |___/   |.
    |                                                         |.                  
    |  ┌───────────────────────────────────────────────────┐  |.
    |  │ Tug of Words is a game that lets user guess words │  |.
    |  │ in sequence by changing one or two letters at a   │  |.
    |  │ time, within a specific time                      │  |.
    |  └───────────────────────────────────────────────────┘  |.
    |   ┌───┐                                                 |.
    |   │ 1 │ An initial word is given                        |.
    |   └───┘                                                 |.
    |   ┌───┐                                                 |.
    |   │ 2 │ A description of the new next word is provided  |.
    |   └───┘                                                 |.
    |   ┌───┐                                                 |.
    |   │ 3 │ Players will have to guess the word given at    |.
    |   │   │ the description                                 |.
    |   └───┘                                                 |.
    |        CLUE: The new word only has one or two           |.
    |              letters different from the previous word   |.
    |   ______________________________________________________|___
    |  /                                                         /.
    \_/_________________________________________________________/.
    '''
    )
    backToMenu = int(input("Press [0] to go back to main menu: "))
    if backToMenu == 0:
        print(mainMenu())

def playGame():
    difficulty_introduction = [
        r'''
         ____________________
        /                    \
        |  Choose your level  |
        |    of difficulty    |
        \____________________/
                !  !
                !  !
                L_ !
                / _)!
               / /__L
        _____/ (____)
                (____)
  _| |_______  (____)________________________________________________| |__
(__   _______________________________________________________________   __)
   | |                                                               | |
   | |            _______     ___           _______.____    ____     | |
   | |           |   ____|   /   \         /       |\   \  /   /     | |
   | |           |  |__     /  ^  \       |   (----` \   \/   /      | |
   | |           |   __|   /  /_\  \       \   \      \_    _/       | |
   | |           |  |____ /  _____  \  .----)   |       |  |         | |
   | |           |_______/__/     \__\ |_______/        |__|         | |
   | |                          1x Multiplier                        | |
   | |                            30-Seconds                         | |
   | |                            Type [1]                           | |
 __| |_______________________________________________________________| |__
(__   _______________________________________________________________   __)
   | |                                                               | |
   ''',
        r'''
   | |_______________________________________________________________| |__
(__   _______________________________________________________________   __)
   | |                                                               | |
   | |    .___  ___.  _______  _______   __   __    __  .___  ___.   | |
   | |    |   \/   | |   ____||       \ |  | |  |  |  | |   \/   |   | |
   | |    |  \  /  | |  |__   |  .--.  ||  | |  |  |  | |  \  /  |   | |
   | |    |  |\/|  | |   __|  |  |  |  ||  | |  |  |  | |  |\/|  |   | |
   | |    |  |  |  | |  |____ |  '--'  ||  | |  `--'  | |  |  |  |   | |
   | |    |__|  |__| |_______||_______/ |__|  \______/  |__|  |__|   | |
   | |                          3x Multiplier                        | |
   | |                            40-Seconds                         | |
   | |                            Type [2]                           | |      
 __| |_______________________________________________________________| |__
(__   _______________________________________________________________   __)
   | |                                                               | |
   ''',
        r'''
   | |_______________________________________________________________| |__
(__   _______________________________________________________________   __)
   | |                                                               | |
   | |           __    __       ___      .______       _______       | | 
   | |          |  |  |  |     /   \     |   _  \     |       \      | |
   | |          |  |__|  |    /  ^  \    |  |_)  |    |  .--.  |     | |
   | |          |   __   |   /  /_\  \   |      /     |  |  |  |     | |
   | |          |  |  |  |  /  _____  \  |  |\  \----.|  '--'  |     | |
   | |          |__|  |__| /__/     \__\ | _| `._____||_______/      | |
   | |                          5x Multiplier                        | |
   | |                            50-Seconds                         | |
   | |                            Type [3]                           | |        
 __| |_______________________________________________________________| |__
(__   _______________________________________________________________   __)
   | |                                                               | |
   '''
    ]

    for word in difficulty_introduction:
        print(word)
        time.sleep(0.7)

    difficulty = int(input("Choose level of difficulty: "))
    if difficulty == 1:
        print(easyLevel())
    elif difficulty == 2:
        print(mediumLevel())
    elif difficulty == 3:
        print(hardLevel())
    else:
        print("Inavlid input! Please try again.")


def easyLoadDictionary(file_name, selected_word):
    easyWord_dict = {}
    with open(file_name, "r") as file:
        for line in file:
            word, clue, answer = line.strip().split(",", 2)
            if word == selected_word:
                easyWord_dict[clue] = answer
    return easyWord_dict


def easyLevel():
    print(
        r'''
       __________________   __________________      .--------------------.
    .-/|                  \ /                  |\-. | Please choose your |        .--.--.
    ||||                   |       ~~*~~       |||| |   word starter..   |      .; .;|;. ;.
    ||||                   |      WORD #2      |||| `-------------.  ,---'     .;_;'   `;_;.
    ||||    --==*==--      |       ┌───┐       ||||                 \|         ; ;'       `; ;               
    ||||     WORD # 1      |       │EAR│       ||||                  \        ;;'.--.___.--.`;;
    ||||      ┌───┐        |       └───┘       ||||                           ;-(  o )=( o  )-;
    ||||      │MAD│        |     --==*==--     ||||                          (   `--' | `--'   )
    ||||      └───┘        |      WORD #3      ||||                           \|     . .     |/
    ||||    --==*==--      |       ┌───┐       ||||             ...........    .   .:::::.   .     .______
    ||||                   |       │EAR│       ||||           /                 .   '---`   .             '\
    ||||                   |       └───┘       ||||         .  '                 `.       .'                \
    ||||__________________ | __________________||||          |         ____,.- . | `.....' |    _______      |
    ||/===================\|/===================\||        |    ,-'              \        /|\''        \.--  |
    `--------------------~___~-------------------''        | |   /             \.'\     /,'.            \. - |
                                                           |  /|             `     `\  /                  \  |
                                                           | ,/      _              '/                    '\ |
                                                            ,-'     ,-.             |o                     '
                                                           /        '|              |            | |       \
                                                          /        ,/|              |o           |  \       `
                                                         |       .'  |              |.'          |. \        \
                                                ________/      .'____|___________________________||__`.       `__________
                                                       (         \                          )        /         )
                                                        '-.       '-.                      (      .-`       .-`
                                                           '-.    .-'--.__.             .-.__.--`-.    .-`
                                                             '-..'     \--'            : ~`:=,`-   `..-`
                                                                 \ ..  \\              |`-'|`-,    /
                                                                  \\\\\\\)             |   |`-'/.'/
                                                                   \)\)\\               `-' `-'
      '''
    )

    easyChoice = int(input("Enter word number: "))
    if easyChoice == 1:
        easyGame("MAD")
    elif easyChoice == 2:
        easyGame("EAR")
    elif easyChoice == 3:
        easyGame("HAY")
    else:
        print("Invalid input! Returning to menu.")


def easyGame(selected_word):
    print("WORD:", selected_word)
    dictionary = easyLoadDictionary("easy.txt", selected_word)
    points = 0
    start_time = time.time() #timer
    time_limit = 30 #timer
    for clue, answer in dictionary.items():
        elapsed_time = time.time() - start_time
        if elapsed_time> time_limit:
            print("TIMES UP!!!")
            break

        print(clue)
        user_answer = input("Enter your answer here ==> ").upper()
        correct_answer = answer.replace("[", "").replace("]", "")
        if user_answer == correct_answer:
            points += 1
            print("Correct!\n")
        else:
            print("Incorrect!\n")
        print("Word:", answer)
    print("Game over! You scored ", points, "points.")


def mediumLoadDictionary(file_name, selected_word):
    mediumWord_dict = {}
    with open(file_name, "r") as file:
        for line in file:
            word, clue, answer = line.strip().split(",", 2)
            if word == selected_word:
                mediumWord_dict[clue] = answer
    return mediumWord_dict


def mediumLevel():
    print(
        r'''
                   __________________   __________________      .--------------------.
                .-/|                  \ /                  |\-. | Please choose your |        .--.--.
                ||||                   |       ~~*~~       |||| |   word starter..   |      .; .;|;. ;.
                ||||                   |      WORD #2      |||| `-------------.  ,---'     .;_;'   `;_;.
                ||||    --==*==--      |      ┌─────┐      ||||                 \|         ; ;'       `; ;               
                ||||     WORD # 1      |      │SIREN│      ||||                  \        ;;'.--.___.--.`;;
                ||||     ┌─────┐       |      └─────┘      ||||                           ;-(  o )=( o  )-;
                ||||     │CHANT│       |     --==*==--     ||||                          (   `--' | `--'   )
                ||||     └─────┘       |      WORD #3      ||||                           \|     . .     |/
                ||||    --==*==--      |      ┌─────┐      ||||             ...........    .   .:::::.   .     .______
                ||||                   |      │PANTS│      ||||           /                 .   '---`   .             '\
                ||||                   |      └─────┘      ||||         .  '                 `.       .'                \
                ||||__________________ | __________________||||          |         ____,.- . | `.....' |    _______      |
                ||/===================\|/===================\||        |    ,-'              \        /|\''        \.--  |
                `--------------------~___~-------------------''        | |   /             \.'\     /,'.            \. - |
                                                                       |  /|             `     `\  /                  \  |
                                                                       | ,/      _              '/                    '\ |
                                                                        ,-'     ,-.             |o                     '
                                                                       /        '|              |            | |       \
                                                                      /        ,/|              |o           |  \       `
                                                                     |       .'  |              |.'          |. \        \
                                                            ________/      .'____|___________________________||__`.       `__________
                                                                   (         \                          )        /         )
                                                                    '-.       '-.                      (      .-`       .-`
                                                                       '-.    .-'--.__.             .-.__.--`-.    .-`
                                                                         '-..'     \--'            : ~`:=,`-   `..-`
                                                                             \ ..  \\              |`-'|`-,    /
                                                                              \\\\\\\)             |   |`-'/.'/
                                                                               \)\)\\               `-' `-'
                  '''
    )
    mediumChoice = int(input("Enter your number of choice: "))
    if mediumChoice == 1:
        mediumGame("CHANT")
    elif mediumChoice == 2:
        mediumGame("SIREN")
    elif mediumChoice == 3:
        mediumGame("PANTS")
    else:
        print("Invalid input! Returning to menu.")


def mediumGame(selected_word):
    print("WORD:", selected_word)
    dictionary = mediumLoadDictionary("medium.txt", selected_word)
    points = 0
    start_time = time.time()  # timer
    time_limit = 30  # timer
    for clue, answer in dictionary.items():
        elapsed_time = time.time() - start_time
        if elapsed_time > time_limit:
            print("TIME'S UP!!!")
            break

        print(clue)
        user_answer = input("Enter your answer here ==> ").upper()
        correct_answer = answer.replace("[", "").replace("]", "")
        if user_answer == correct_answer:
            points += 3
            print("Correct!\n")
        else:
            print("Incorrect!\n")
        print("Word:", answer)
    print("Game over! You scored ", points, "points.")


def hardLoadDictionary(file_name, selected_word):
    hardLoad_dict = {}
    with open(file_name, "r") as file:
        for line in file:
            word, clue, answer = line.strip().split(",", 2)
            if word == selected_word:
                hardLoad_dict[clue] = answer
    return hardLoad_dict


def hardLevel():
    print(
        r'''
                   __________________   __________________      .--------------------.
                .-/|                  \ /                  |\-. | Please choose your |        .--.--.
                ||||                   |       ~~*~~       |||| |   word starter..   |      .; .;|;. ;.
                ||||                   |      WORD #2      |||| `-------------.  ,---'     .;_;'   `;_;.
                ||||    --==*==--      |      ┌──────┐     ||||                 \|         ; ;'       `; ;               
                ||||     WORD # 1      |      │SUMMER│     ||||                  \        ;;'.--.___.--.`;;
                ||||     ┌──────┐      |      └──────┘     ||||                           ;-(  o )=( o  )-;
                ||||     │BURGER│      |     --==*==--     ||||                          (   `--' | `--'   )
                ||||     └──────┘      |      WORD #3      ||||                           \|     . .     |/
                ||||    --==*==--      |      ┌──────┐      ||||             ...........    .   .:::::.   .     .______
                ||||                   |      │FLIGHT│      ||||           /                 .   '---`   .             '\
                ||||                   |      └──────┘      ||||         .  '                 `.       .'                \
                ||||__________________ | __________________||||          |         ____,.- . | `.....' |    _______      |
                ||/===================\|/===================\||        |    ,-'              \        /|\''        \.--  |
                `--------------------~___~-------------------''        | |   /             \.'\     /,'.            \. - |
                                                                       |  /|             `     `\  /                  \  |
                                                                       | ,/      _              '/                    '\ |
                                                                        ,-'     ,-.             |o                     '
                                                                       /        '|              |            | |       \
                                                                      /        ,/|              |o           |  \       `
                                                                     |       .'  |              |.'          |. \        \
                                                            ________/      .'____|___________________________||__`.       `__________
                                                                   (         \                          )        /         )
                                                                    '-.       '-.                      (      .-`       .-`
                                                                       '-.    .-'--.__.             .-.__.--`-.    .-`
                                                                         '-..'     \--'            : ~`:=,`-   `..-`
                                                                             \ ..  \\              |`-'|`-,    /
                                                                              \\\\\\\)             |   |`-'/.'/
                                                                               \)\)\\               `-' `-'
                  '''
    )
    hardChoice = int(input("Enter your number of choice: "))
    if hardChoice == 1:
        hardGame("BURGER")
    elif hardChoice == 2:
        hardGame("SUMMER")
    elif hardChoice == 3:
        hardGame("FLIGHT")
    else:
        print("Invalid input! Returning to menu.")


def hardGame(selected_word):
    print("WORD:", selected_word)
    dictionary = hardLoadDictionary("hard.txt", selected_word)
    points = 0
    start_time = time.time()
    time_limit = 55
    for clue, answer in dictionary.items():
        elapsed_time = time.time() - start_time
        if elapsed_time > time_limit:
            print("TIME'S UP!!!")
            break

        print(clue)
        user_answer = input("Enter your answer here ==> ").upper()
        correct_answer = answer.replace("[", "").replace("]", "")
        if user_answer == correct_answer:
            points += 5
            print("Correct!\n")
        else:
            print("Incorrect!\n")
        print("Word:", answer)
    print("Game over! You scored ", points, "points.")


while program:
    choice = mainMenu()
    if choice == 1:
        playGame()
    elif choice == 2:
        howToPlay()
    elif choice == 4:
        print("Good bye!")
        break
