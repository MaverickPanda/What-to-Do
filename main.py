import os
import pyfiglet

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
clear()

print(pyfiglet.figlet_format("What to Do?", font="slant"))

user_1 = input("User 1, what's your name?\n").title().strip()
user_2 = input("User 2, what's your name?\n").title().strip()
user_1_activities = {}
user_2_activities = {}
mutual_activities = {}


def get_activities(user, user_activities):
    count = 0
    while count <5:
        if count == 0:
            activity = input(f"\n{user}, pick an activity\n").strip().lower()
        elif count < 4:
            activity = input("Pick another\n").strip().lower()
        else:
            activity = input("Pick one more\n").strip().lower()

        rating = input(f"{user}, rate {activity} 1-5 "
                       "(1 = worst; 5 = best)\n").strip()
        user_activities[activity] = rating
        count += 1

def compare():
    for activity in user_1_activities.keys():
        user_1_rating = activity
        user_2_rating = input(f"{user_2}, rate {activity} 1-5 "
                              "(1 = worst; 5 = best)\n").strip()
        if int(user_1_rating) + int(user_2_rating) >= 8:
            mutual_activities[activity] = user_1_rating + user_2_rating
        else:
            pass
    
    for activity in user_2_activities.keys():
        user_2_rating = activity
        user_1_rating = input(f"{user_1}, rate {activity} 1-5 "
                              "(1 = worst; 5 = best)\n").strip()
        if int(user_1_rating) + int(user_2_rating) >= 8:
            mutual_activities[activity] = user_1_rating + user_2_rating
        else:
            pass

clear()
print("\nAlright, let's find something fun to do.\n")

get_activities(user_1, user_1_activities)
clear()
get_activities(user_2, user_2_activities)
clear()

print("\nCool, now you'll rate each other's activities.\n\n")
compare()
clear()

print("Looks good!\nHere's some activities to try:\n")
for activity in set(mutual_activities):
    print(activity)