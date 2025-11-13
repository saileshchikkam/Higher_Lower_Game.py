import os
import random
import database_of_HLgame

print(database_of_HLgame.logo)
score = 0

def display_accountinfo(account):
    name = account["name"]
    description = account["description"]
    country = account["country"]
    return f"{name}, {description}, {country}"


def check_answer(guess, follower_1, follower_2):
    if follower_1 < follower_2:
        if guess == 1:
            return False
        else:
            return True
    else:
        if guess == 1:
            return True
        else:
            return False


account_2 = random.choice(database_of_HLgame.data)
continue_flag = True
while continue_flag:
    account_1 = account_2
    account_2 = random.choice(database_of_HLgame.data)
    while account_1 == account_2:
        account_2 = random.choice(database_of_HLgame.data)

    print(f"Compare 1: {display_accountinfo(account_1)}")
    print(database_of_HLgame.vs)
    print(f"Compare 2: {display_accountinfo(account_2)}")
    guess = int(input("Who has more followers 1 or 2: "))
    followers_count_1 = account_1["follower_count"]
    followers_count_2 = account_2["follower_count"]
    print(f"1st one's follower count is {followers_count_1}")
    print(f"2nd one's follower count is {followers_count_2}")  # no logic

    is_correct = check_answer(guess, followers_count_1, followers_count_2)
    os.system('cls')
    print(database_of_HLgame.logo)
    if is_correct:
        score += 1
        print(f"You are right. Your score is: {score}")
    else:
        print(f"You are wrong... Your score is: {score}")
        continue_flag = False
