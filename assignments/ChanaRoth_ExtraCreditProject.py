#Chana Roth
#MCON 141 - Extra Credit:The Community Event Planner
'''
Psuedocode:
How menu will operate: main function, activities list,  show display menu with while loop and if else statments for choices that point to other functions:
Listed functions:
1) Regular plain functions - no mutating or new lists:
 - display_menu()
 - display_schedule(schedule)
2) Mutating functions:
 - add_activity(schedule, new_activity)
 - remove_activity(schedule, target_actitvity)
3) Non-mutating functions; new lists:
 - search_activities(schedule, search_term)
 - preview_abc(schedule)

'''
#function 1
def display_menu():
    print("\n==============================")
    print("COMMUNITY EVENT PLANNER")
    print("==============================")
    print("1. Display current schedule")
    print("2. Add an activity")
    print("3. Remove an activity")
    print("4. Search for activities")
    print("5. Preview alphabetical schedule")
    print("6. Exit")

#function 2
def display_schedule(schedule):
    print("\nCURRENT EVENT SCHEDULE:")
    if len(schedule) == 0:
        print("The schedule is empty.")
        return
    else:
        for i in range(len(schedule)):
            print(f"{i + 1}. {schedule[i]}")

        print(f"Total activities: {len(schedule)}")

#function 3
def add_activity(schedule, new_activity):
    cleaned_activity = new_activity.strip()
    if cleaned_activity == "":
        print("Error: You must write an activity, it cannot be left empty.")
        return False

    for existing in schedule:
        if existing.lower() == cleaned_activity.lower():
            print(f"Error: {cleaned_activity} is already on the schedule.")
            return False
    schedule.append(cleaned_activity)
    print("Your activity was added to the schedule.")
    return True

#function 4
def remove_activity(schedule, target_activity):
    cleaned_target = target_activity.strip()
    if cleaned_target == "":
        print("Error: You must write an activity, it cannot be left empty.")
        return False

    for i in range(len(schedule)):
        if schedule[i].lower() == cleaned_target.lower():
            removed_item = schedule.pop(i)
            print(f"{removed_item} has been removed")
            return True

    print(f"Error: {cleaned_target} was not found in the schedule.")
    return False

#function 5
def search_activities(schedule, search_term):
    matches =[]
    cleaned_term = search_term.strip()

    if cleaned_term == "":
        return matches

    term_lower = cleaned_term.lower()
    for activity in schedule:
        if term_lower in activity.lower():
            matches.append(activity)

    return matches

#function 6
def preview_abc(schedule):
    sorted_copy = sorted(schedule)
    return sorted_copy

#main function
def main():
    activities = [
        "Welcome Breakfast",
        "Candy Menorah Workshop",
        "Community Lunch",
        "Paper Crafts",
        "Music and Games",
        "Gift Exchange"
    ]

    while True:
        display_menu()
        try:
            choice = int(input("Enter one of the above numbers as your choice:"))
            if choice < 1 or choice > 6:
                raise ValueError("Choice must only be a number between options 1-6.")
        except ValueError as e:
            print(f"Error, {e}")
            continue

        if choice == 1:
            display_schedule(activities)

        elif choice == 2:
            new_activity = input("Enter a new activity.")
            add_activity(activities, new_activity)

        elif choice == 3:
            target_activity = input("Enter the activity you want to remove.")
            remove_activity(activities, target_activity)

        elif choice == 4:
            search_term = input("Enter a search term")
            if search_term.strip() == "":
                print("Error: You did not submit a search term.")
            else:
                results = search_activities(activities, search_term)
                print("\nSEARCH RESULTS:")
                if len(results) == 0:
                    print("No matching activities found.")
                else:
                    for i in range(len(results)):
                        print(f"{i +1}. {results[i]}")

        elif choice == 5:
            sorted_list = preview_abc(activities)
            print("\nALPHABETICAL PREVIEW:")
            if len(sorted_list) == 0:
                print("The schedule is empty.")
            else:
                for i in range(len(sorted_list)):
                    print(f"{i + 1}. {sorted_list[i]}")
            display_schedule(activities)

        else:
            print("Thank you for using Community Event Planner. Good bye!")
            break


main()




'''
**I was running low on time so i was unable t do the asserts adn tests but i wrote a bugging obseravtion below.**

Bugging Obseravtion:
I placed a breakpoint on the return line inside preview_abc and ran option 5 in debgger. When it paused, I checked teh variables and saw that schedule stayed in its original order while sorted_copy was a different list that was sorted in alphabetical order. Showing that the original list did not change.

Unfortanetly I did not have enoug time to include id and asserts, if i did i would pass over 2 hours.
'''





