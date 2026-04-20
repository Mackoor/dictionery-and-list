from random import randint

def generate_unique_id(data: list[dict]) -> int:
    lst_id = []
    for user in data:
        lst_id.append(user.get("id"))
    new_id = randint(1, 1000000)
    while new_id in lst_id:
        new_id = randint(1, 1000000)
    return new_id

#====================================================

def is_name_taken(data: list[dict], name: str, surname: str) -> bool:
    for user in data:
        if user.get("name","") == name and user.get("surname") == surname:
            return print(f"nie zajete")
        return print(f"zajente")

#====================================================

def count_all_users(data: list[dict]) -> int:
    return print(len(data))

#====================================================

def count_users_with_missing_name(data: list[dict]) -> int:
    liczba = 0
    for user in data:
        name = user.get("name")
        if not name or name.strip() == "":
            liczba += 1
    return print(liczba)

#====================================================

def delete_user_by_id(data: list[dict], user_id: int)->bool:
    user = find_user_by_id(data,user_id)
    if not user:
        return print(False)
    data.remove(user)
    return print(True)

#====================================================

def update_user_name(data: list[dict], user_id: int, new_name: str) -> bool:
    user = find_user_by_id(data, user_id)
    if user:
        user["name"] = new_name
        return print(True)
    elif not user:
        return print(False)
    
#====================================================

def update_user_surname(data: list[dict], user_id: int, new_surname: str) -> bool:
    user = find_user_by_id(data, user_id)
    if user:
        user["surname"] = new_surname
        return print(True)
    elif not user:
        return print(False)
    
#====================================================

def update_user_date(data: list[dict], user_id: int, new_date: str) -> bool:
    user = find_user_by_id(data, user_id)
    if user:
        user["date of birth"] = new_date
        return print(True)
    elif not user:
        return print(False)

#====================================================

def add_grades(data: list[dict])->list:
    lst_grades = []
    raw_input = input(f"Grades: ")
    for user in data:
        lst_grades.append(user.get(input))
    new_grades = [int(x.strip()) for x in raw_input.split(',')]
    while new_grades in lst_grades:
        new_grades = [int(x.strip()) for x in raw_input.split(',')]
    return new_grades

def add_grades_v2(data: list[dict])->None:
    for user in data:
        print("==="*20)
        print(f"Name:{user.get("name")}")
        print("==="*20)
    name = input("Podaj Name usera: ").strip().lower()
    user = find_users_by_name(data,name)
    if not user:
        print('Nie ma usera: ')
        return
    print("==="*20)
    print("Przedmoity: ")
    print("==="*20)
    print("1 - Matematyka")
    print("2 - Polski")
    print("3 - Angielski")
    print("==="*20)
    co = input("wybierasz przedmiot: ")
    print("==="*20)
    if co == "1":
        przedmiot = "grades mathematics"
    elif co == "2":
        przedmiot = "grades polish"
    elif co == "3":
        przedmiot = "grades english"
    else:
        print("Nuh uh")
        return
    print(f'Co ma: {user[przedmiot]}')
    ocena = int(input("Co chczesz dodac: "))
    if przedmiot not in user or user[przedmiot] is None:
        user[przedmiot] = []
    user[przedmiot].append(ocena)
    print(f"dodano ocene: {ocena}")

#====================================================

def average_math_for_user(data: list[dict],user_id) -> float | None:
    user = find_user_by_id(data,user_id)
    if not user:
        return None
    oceny = user.get("grades mathematics",[])
    if not oceny:
        return None
    return print(sum(oceny)/len(oceny))


def average_polish_for_user(data: list[dict],user_id) -> float | None:
    user = find_user_by_id(data,user_id)
    if not user:
        return None
    oceny = user.get("grades polish",[])
    if not oceny:
        return None
    return print(sum(oceny)/len(oceny))



def average_english_for_user(data: list[dict],user_id) -> float | None:
    user = find_user_by_id(data,user_id)
    if not user:
        return None
    oceny = user.get("grades english",[])
    if not oceny:
        return None
    return print(sum(oceny)/len(oceny))


def  overall_average_for_user(data: list[dict], user_id) -> float | None:
    user = find_user_by_id(data,user_id)
    if not user:
        return None
    average = []
    average += user.get("grades mathematics",[])
    average += user.get("grades polish",[])
    average += user.get("grades english",[])
    if len(average) == 0:
        return None
    return print(sum(average)/len(average))

#====================================================

def best_student_in_subject(data: list[dict], subject: str) -> dict | None:
    najlepszy_user = None
    najlepsza_srednia = None
    print("==="*20)
    print("Przedmoity: ")
    print("==="*20)
    print("1 - Matematyka")
    print("2 - Polski")
    print("3 - Angielski")
    print("==="*20)
    co = input("wybierasz przedmiot: ")
    print("==="*20)
    if co == "1":
        subject = "grades mathematics"
    elif co == "2":
        subject = "grades polish"
    elif co == "3":
        subject = "grades english"
    else:
        print("Nuh uh")
        return
    for user in data:
        oceny = user.get(subject,[])
        if not oceny:
            continue
        srednia = sum(oceny)/len(oceny)
        if najlepsza_srednia is None or srednia > najlepsza_srednia:
            najlepsza_srednia = srednia
            najlepszy_user = user
    return print(najlepszy_user)

#====================================================

def subject_average_for_all_users(data: list[dict], subject: str) -> float | None:
    razem = 0
    liczby = 0
    print("==="*20)
    print("Przedmoity: ")
    print("==="*20)
    print("1 - Matematyka")
    print("2 - Polski")
    print("3 - Angielski")
    print("==="*20)
    co = input("wybierasz przedmiot: ")
    print("==="*20)
    if co == "1":
        subject = "grades mathematics"
    elif co == "2":
        subject = "grades polish"
    elif co == "3":
        subject = "grades english"
    else:
        print("Nuh uh")
    for user in data:
        oceny = user.get(subject,[])
        for o in oceny:
            razem += o 
            liczby += 1
    if liczby == 0:
        return False
    return print(razem/liczby)

#====================================================
       
def remove_grades(data: list[dict])->None:
    for user in data:
        print("==="*20)
        print(f"Name:{user.get("name")}")
        print("==="*20)
    name = input("Podaj Name usera: ").strip().lower()
    user = find_users_by_name(data,name)
    if not user:
        print('Nie ma usera: ')
        return
    print("==="*20)
    print("Przedmoity: ")
    print("==="*20)
    print("1 - Matematyka")
    print("2 - Polski")
    print("3 - Angielski")
    print("==="*20)
    co = input("wybierasz przedmiot: ")
    print("==="*20)
    if co == "1":
        przedmiot = "grades mathematics"
    elif co == "2":
        przedmiot = "grades polish"
    elif co == "3":
        przedmiot = "grades english"
    else:
        print("Nuh uh")
        return
    if not user.get(przedmiot):
        print("Nie ma ocen")
        return
    print(f'Co ma: {user[przedmiot]}')
    ocena = int(input("Co chczesz usunac: "))
    if ocena in user[przedmiot]:
        user[przedmiot].remove(ocena)
        print(f"usunieto ocene: {ocena}")
    else:
        print(f"On takiej oceny nie ma: {ocena}")

#====================================================

def find_user_by_id(data, user_id) -> dict :
    for user in data:
        if user.get("id") == user_id:
            return user
    return None

def show_all_users_id(data):
    print("Lista uzytkowników")
    for user in data:
        print("==="*20)
        print(f"ID:{user.get("id")}")
        print("==="*20)
        

def chose_user_by_id(data):
    show_all_users_id(data)
    user_id = int(input("Podaj Id usera: "))
    user = find_user_by_id(data,user_id)
    if user:
        print("==="*20)
    for k,v in user.items():
        print(f"{k} ----- {v}")
    else:
        print("Nie znaleziono usera")

#====================================================

def find_users_by_name(data: list[dict], name: str) -> list[dict]:
    for user in data:
        if user.get("name") == name:
            return user
    return None

def show_all_users_name(data: list[dict]):
    print("Lista uzytkowników")
    for user in data:
        print(f"Name:{user.get("name")}")
        

def chose_user_by_Name(data: list[dict]):
    show_all_users_name(data)
    print("==="*20)
    name = input("Podaj Name usera: ").strip().lower()
    print("==="*20)
    user = find_users_by_name(data,name)
    if user:
        print("==="*20)
    for k,v in user.items():
        print(f"{k} ----- {v}")
    else:
        print("Nie znaleziono usera")

#====================================================

def add_new_user(data: list[dict] )-> dict:
    return {
        "id": generate_unique_id(data),
        "name": input("Enter name: ").strip().lower() or None,
        "surname":input("Enter surname: ").strip().lower() or None,
        "date of birth":input("date of birth: ").strip().lower() or None,
        "grades mathematics": add_grades(data) or None,
        "grades polish": add_grades(data) or None, 
        "grades english": add_grades(data) or None       
    }
    


