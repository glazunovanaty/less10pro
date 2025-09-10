from classes.exceptions import UserAlreadyExistsError, UserNotFoundError

class User:
    users = [] # Список для хранения всех пользователей
    
    def __init__(self, username, email, age:int):
        self.username = username
        self.email = email
        self.age = age
        User.users.append(self)
        
    def __str__(self):
        return f"User(username={self.username}, email={self.email}, age={self.age})"
  
    
class UserManager:
    def __init__(self):
        self.users = {}  # Словарь для хранения пользователей по username
    
    def add_user(self, user: User):
        if user.username in self.users:
            raise UserAlreadyExistsError(f"Пользователь с именем {user.username} уже существует.")
        self.users[user.username] = user
    
    def remove_user(self, username: str):
        if username not in self.users:
            raise UserNotFoundError(f"Пользователь с именем {username} не найден.")
        print(f"Пользователь {username} удален.")
        del self.users[username]
    
    def find_user(self, username: str) -> User:
        if username not in self.users:
            raise UserNotFoundError(f"Пользователь с именем {username} не найден.")
        return self.users[username]

