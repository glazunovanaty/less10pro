"""
    Обработка ошибок:
В основной функции программы:
Пробуйте добавить несколько пользователей с одинаковыми именами и обрабатывайте
Попробуйте удалить пользователей, которых нет в словаре, и обрабатывайте исключения.
Попробуйте найти пользователя по имени и обрабатывайте исключения, если пользователь не
    """
    
from classes.users import User, UserManager
from classes.exceptions import UserAlreadyExistsError, UserNotFoundError

user_manager = UserManager()

users = [User("Nataly", "a@a.ru",30), User("John","j@j.ru",15), User("Nataly", "a@a.ru",30)]

for i in users:
    try:
        user_manager.add_user(i)
        print(f"Пользователь {i.username} добавлен.")
    except UserAlreadyExistsError as e:
        print(e)


for func in [user_manager.find_user, user_manager.remove_user,user_manager.find_user,]:
    for name in ["Alice", "John"]:
        try:
            result = func(name)
            if result:
                print(result)
        except UserNotFoundError as e:
            print(e)

    
    