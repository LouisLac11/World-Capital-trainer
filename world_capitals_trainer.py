"""World Capitals Trainer.

A console geography quiz where the user types the capital of a country.
The questions are read from the file capitals.txt and are divided into
three difficulty levels (easy, medium and hard). Every finished game is
saved in history.txt, so the user can see how many games were played,
the best score and the average score of each level.

Topics used: calculations (percentages and averages), functions,
conditionals, loops, structured data (lists and matrices), strings
(normalization of answers), files (reading and writing) and libraries
(os and random).
"""

import os
import random

CAPITALS_FILE = "capitals.txt"
HISTORY_FILE = "history.txt"
QUESTIONS_PER_GAME = 10
LEVELS = ["easy", "medium", "hard"]


def normalize_text(text):
    """Return the text in lowercase, without accents or extra spaces.

    It is used to compare the user's answer with the correct capital.
    Test case: normalize_text("  Bogotá ") returns "bogota".
    """
    accented = "áéíóúüñàèç"
    plain = "aeiouunaec"
    result = ""
    for character in text.strip().lower():
        position = accented.find(character)
        if position >= 0:
            result += plain[position]
        else:
            result += character
    return result


def is_correct_answer(answer, valid_capitals):
    """Return True if the answer matches one of the valid capitals.

    Upper case, accents and extra spaces are ignored.
    Test case: is_correct_answer("brasilia", ["Brasília"]) returns True.
    Test case: is_correct_answer("Rio", ["Brasília"]) returns False.
    """
    for capital in valid_capitals:
        if normalize_text(answer) == normalize_text(capital):
            return True
    return False


def calculate_percentage(score, total):
    """Return the percentage of correct answers (0.0 if total is 0).

    Test case: calculate_percentage(7, 10) returns 70.0.
    Test case: calculate_percentage(0, 0) returns 0.0.
    """
    if total == 0:
        return 0.0
    return score * 100 / total


def read_questions(file_name, level):
    """Read the capitals file and return the questions of one level.

    Each line of the file has the format: level,country,capital1/capital2
    The result is a matrix (list of lists): [country, [valid capitals]].
    If the file does not exist, an empty list is returned.
    Test case: read_questions("capitals.txt", "easy") returns 18 rows,
    the first one is ["Mexico", ["Mexico City", "Ciudad de México"]].
    """
    questions = []
    if not os.path.exists(file_name):
        return questions
    file = open(file_name, "r", encoding="utf-8")
    for line in file:
        parts = line.strip().split(",")
        if len(parts) == 3 and parts[0] == level:
            valid_capitals = parts[2].split("/")
            questions.append([parts[1], valid_capitals])
    file.close()
    return questions


def read_history(file_name):
    """Read the history file and return it as a matrix.

    Each row is [level, score, total, percentage]. Lines with a wrong
    format are ignored. If the file does not exist, [] is returned.
    Test case: a file with the line "easy,8,10,80.0" returns
    [["easy", 8, 10, 80.0]].
    """
    history = []
    if not os.path.exists(file_name):
        return history
    file = open(file_name, "r", encoding="utf-8")
    for line in file:
        parts = line.strip().split(",")
        if len(parts) == 4 and parts[0] in LEVELS:
            history.append([parts[0], int(parts[1]), int(parts[2]),
                            float(parts[3])])
    file.close()
    return history


def summarize_level(history, level):
    """Return [games played, best percentage, average percentage].

    Only the rows of the history matrix that belong to the level are used.
    Test case: summarize_level([["easy", 8, 10, 80.0],
    ["easy", 6, 10, 60.0], ["hard", 3, 10, 30.0]], "easy")
    returns [2, 80.0, 70.0].
    Test case: summarize_level([], "medium") returns [0, 0.0, 0.0].
    """
    games = 0
    best = 0.0
    total_percentage = 0.0
    for row in history:
        if row[0] == level:
            games += 1
            total_percentage += row[3]
            if row[3] > best:
                best = row[3]
    if games == 0:
        return [0, 0.0, 0.0]
    return [games, best, round(total_percentage / games, 1)]


def get_final_message(percentage):
    """Return a closing message that depends on the percentage.

    Test case: get_final_message(95) returns the "Excellent work!" message.
    Test case: get_final_message(40) returns the "Keep studying!" message.
    """
    if percentage >= 90:
        return "Excellent work! You possess a solid understanding of " \
            "world capitals."
    elif percentage >= 70:
        return "Great job! You know many capitals, keep practicing."
    elif percentage >= 50:
        return "Not bad! With a little more practice you will improve."
    return "Keep studying! Try again and you will do better."


def show_menu():
    """Show the main menu and ask for an option until a valid one is typed.

    Returns the option as a string: "1", "2", "3" or "4".
    Test case: typing "7" shows an error and asks again; typing "2"
    returns "2".
    """
    print()
    print("===== MAIN MENU =====")
    print("1. Play the quiz")
    print("2. View statistics")
    print("3. How to play")
    print("4. Exit")
    while True:
        option = input("Choose an option (1-4): ").strip()
        if option in ["1", "2", "3", "4"]:
            return option
        print("Invalid option, please type a number from 1 to 4.")


def choose_level():
    """Ask the user for a difficulty level until a valid one is typed.

    Returns the level as a string: "easy", "medium" or "hard".
    Test case: typing "2" or "Medium" returns "medium"; typing "x"
    shows an error and asks again.
    """
    print()
    print("Choose a difficulty level:")
    print("1. Easy   (well-known countries)")
    print("2. Medium (less familiar countries)")
    print("3. Hard   (challenging countries)")
    while True:
        option = input("Your choice (1, 2 or 3): ").strip().lower()
        if option == "1" or option == "easy":
            return "easy"
        elif option == "2" or option == "medium":
            return "medium"
        elif option == "3" or option == "hard":
            return "hard"
        print("Invalid option, please try again.")


def ask_question(country, valid_capitals):
    """Ask for the capital of a country and check the user's answer.

    An empty answer is not accepted and the question is asked again.
    Returns True if the answer is correct, otherwise it returns False.
    Test case: ask_question("Peru", ["Lima"]) with the answer " LIMA "
    prints "Correct!" and returns True.
    """
    answer = ""
    while answer.strip() == "":
        answer = input("What is the capital of " + country + "? ")
        if answer.strip() == "":
            print("Please type an answer.")
    if is_correct_answer(answer, valid_capitals):
        print("Correct!")
        return True
    print("Wrong. The correct answer is " + valid_capitals[0] + ".")
    return False


def play_quiz(questions):
    """Run the quiz with a random selection of questions.

    Returns the number of correct answers.
    Test case: with 18 questions, 10 random questions are asked and
    answering 7 of them correctly returns 7.
    """
    random.shuffle(questions)
    total = min(QUESTIONS_PER_GAME, len(questions))
    score = 0
    for i in range(total):
        print()
        print("Question " + str(i + 1) + " of " + str(total))
        if ask_question(questions[i][0], questions[i][1]):
            score += 1
    return score


def save_result(level, score, total):
    """Add the result of a game to the history file.

    Each line has the format: level,score,total,percentage
    Test case: save_result("easy", 8, 10) adds the line "easy,8,10,80.0".
    """
    percentage = calculate_percentage(score, total)
    file = open(HISTORY_FILE, "a", encoding="utf-8")
    file.write(level + "," + str(score) + "," + str(total) + ","
               + str(round(percentage, 1)) + "\n")
    file.close()


def show_level_history(level):
    """Show the games played and the best score of a level before playing.

    Test case: with no games saved for "hard" it prints
    "This is your first game in this level. Good luck!".
    """
    summary = summarize_level(read_history(HISTORY_FILE), level)
    if summary[0] == 0:
        print("This is your first game in this level. Good luck!")
    else:
        print("Games played in this level: " + str(summary[0]))
        print("Your best score: " + str(summary[1]) + "%")


def show_statistics():
    """Show a table with the games, best and average score of each level.

    Test case: with the history rows easy 80.0 and easy 60.0 the easy
    row shows 2 games, best 80.0% and average 70.0%.
    """
    history = read_history(HISTORY_FILE)
    print()
    print("===== STATISTICS =====")
    if len(history) == 0:
        print("No games have been played yet.")
        return
    print("Level".ljust(10) + "Games".ljust(8) + "Best".ljust(10)
          + "Average")
    for level in LEVELS:
        summary = summarize_level(history, level)
        print(level.ljust(10) + str(summary[0]).ljust(8)
              + (str(summary[1]) + "%").ljust(10) + str(summary[2]) + "%")
    print("Total games: " + str(len(history)))


def show_instructions():
    """Explain the rules of the quiz.

    Test case: choosing option 3 in the menu prints the rules.
    """
    print()
    print("===== HOW TO PLAY =====")
    print("1. Choose a difficulty level: easy, medium or hard.")
    print("2. You will get up to " + str(QUESTIONS_PER_GAME)
          + " random countries.")
    print("3. Type the capital of each country and press Enter.")
    print("4. Upper case and accents do not matter (Bogota = Bogotá).")
    print("5. Some countries accept more than one answer.")
    print("6. Your result is saved so you can see your progress.")


def show_results(score, total):
    """Show the final score, the percentage and a closing message.

    Test case: show_results(8, 10) prints "Final Score: 8/10 - 80%"
    and the "Great job!" message.
    """
    percentage = calculate_percentage(score, total)
    print()
    print("Quiz finished!")
    print("Correct answers: " + str(score))
    print("Total questions: " + str(total))
    print("Final Score: " + str(score) + "/" + str(total) + " - "
          + str(round(percentage)) + "%")
    print(get_final_message(percentage))


def play_game():
    """Play one complete game: level, questions, results and saving.

    If there are no questions for the level (for example, the capitals
    file is missing), an error is shown and the user returns to the menu.
    Test case: if capitals.txt does not exist it prints an error message
    and nothing is saved in the history.
    """
    level = choose_level()
    questions = read_questions(CAPITALS_FILE, level)
    if len(questions) == 0:
        print("Error: no questions were found in " + CAPITALS_FILE + ".")
        return
    show_level_history(level)
    score = play_quiz(questions)
    total = min(QUESTIONS_PER_GAME, len(questions))
    show_results(score, total)
    save_result(level, score, total)


def main():
    """Show the welcome message and control the program with the menu."""
    print("=== WORLD CAPITALS TRAINER ===")
    print("Test your knowledge of countries and their capitals.")
    while True:
        option = show_menu()
        if option == "1":
            play_game()
        elif option == "2":
            show_statistics()
        elif option == "3":
            show_instructions()
        else:
            print("Thanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()
