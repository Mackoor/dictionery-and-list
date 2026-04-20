from functions import data
from functions import users
import os
import time 

def program_menu()->None:
        print(
    """
    ================================================
    \n
    e - exsit
    w - add user
    r - data inf
    t - dodaj ocene
    y - usun ocene
    u - usun usera id
    i - zmiana imienia
    o - zmiana nazwiska
    p - zmiana daty
    g - sprawdzanie nazwy
    n - liczba userow
    v - liczba userow bez imienia
    a - average 
    1 - one user by id
    2 - one user by name
    \n
    ================================================
    """)


def main(): 
    loaded_data:list[dict] = data.read_data()
    while True:
        program_menu()
        inp = input("- ").lower().strip()
        if inp == "e":
            print("The program has finished running")
            data.save_data(loaded_data)
            break
        elif inp == "w":
            new_user = users.add_new_user(loaded_data)
            loaded_data.append(new_user)
            data.save_data(loaded_data)
        elif inp == "r":
            data.print_all_data(loaded_data)
        elif inp == "t":
            users.add_grades_v2(loaded_data)
        elif inp == "y":
            users.remove_grades(loaded_data)
        elif inp == "u":
            users.show_all_users_id(loaded_data)
            user_id = int(input("Podaj Id usera do usnieca: "))
            users.delete_user_by_id(loaded_data,user_id)
            data.save_data(loaded_data)
        elif inp == "i":
            users.show_all_users_id(loaded_data)
            user_id = int(input("Podaj Id usera do zmiany imienia: "))
            new_name = input("Nowe imie: ").strip()
            users.update_user_name(loaded_data, user_id,new_name)
            data.save_data(loaded_data)
        elif inp == "o":
            users.show_all_users_id(loaded_data)
            user_id = int(input("Podaj Id usera do zmiany nazwiska: "))
            new_surname = input("Nowe nazwiska: ").strip()
            users.update_user_surname(loaded_data, user_id,new_surname)
            data.save_data(loaded_data)
        elif inp == "p":
            users.show_all_users_id(loaded_data)
            user_id = int(input("Podaj Id usera do zmiany nazwiska: "))
            new_date = input("Nowe nazwiska: ").strip()
            users.update_user_date(loaded_data, user_id,new_date)
            data.save_data(loaded_data)
        elif inp == "g":
            name = input("Podaj imie: ")
            surname = input("Podaj nazwisko: ")
            users.is_name_taken(loaded_data,surname,name)
        elif inp == "n":
            users.count_all_users(loaded_data)
        elif inp == "v":
            users.count_users_with_missing_name(loaded_data)
        elif inp == "a":
            print(
                    """
                    =======================
                    \n
                    e - exit
                    m - math average
                    p - polish average
                    a - english average
                    o - overall average for a user
                    b - best student in subject
                    s - subcject average for all 
                    \n
                    =======================
                    """)
            while True:
                inp = input("- ").lower().strip()
                if inp == "e":
                    print("The program has finished running")
                    data.save_data(loaded_data)
                    break
                elif inp == "m":
                    users.show_all_users_id(loaded_data)
                    user_id = int(input("Podaj Id usera do sprawdzenia sredniej: "))
                    users.average_math_for_user(loaded_data,user_id)
                elif inp == "p":
                    users.show_all_users_id(loaded_data)
                    user_id = int(input("Podaj Id usera do sprawdzenia sredniej: "))
                    users.average_polish_for_user(loaded_data,user_id)
                elif inp == "a":
                    users.show_all_users_id(loaded_data)
                    user_id = int(input("Podaj Id usera do sprawdzenia sredniej: "))
                    users.average_english_for_user(loaded_data,user_id)
                elif inp == "o":
                    users.show_all_users_id(loaded_data)
                    user_id = int(input("Podaj Id usera do sprawdzenia sredniej: "))
                    users.overall_average_for_user(loaded_data,user_id)
                elif inp == "b":
                    subject = 0
                    users.best_student_in_subject(loaded_data,subject)
                elif inp == "s":
                    subject = 0
                    users.subject_average_for_all_users(loaded_data,subject)
                else:
                    os.system("cls" if os.name == "nt" else "clear")
                    print("There is no such command")
                    time.sleep(2)
        elif inp == "1":
            users.chose_user_by_id(loaded_data)
        elif inp == "2":
            users.chose_user_by_Name(loaded_data)
        else:
            os.system("cls" if os.name == "nt" else "clear")
            print("There is no such command")
            time.sleep(2)

if __name__ == '__main__':
    main()

