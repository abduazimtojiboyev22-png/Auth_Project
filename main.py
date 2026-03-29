import json
import random
import smtplib
import ssl
import time

from colorama import Fore, Style


class DB:
    file = "database.json"

    def create(self, **kwargs):
        data = self.get()
        data.append(kwargs)

        with open(self.file, "w") as f:
            json.dump(data, f, indent=4)

    def update(self, data):
        with open("database.json", "w")as f:
            json.dump(data, f, indent=4)

    def get(self):
        try:
            with open(self.file, "r") as f:
                return json.load(f)
        except:
            return []


class User:
    db = DB()

    def __init__(self):
        self.users = self.db.get()

    def send_verification_code(self, reciver: str):
        code = random.randint(10_000, 99_000)
        smtp_server = "smtp.gmail.com"
        port = 587
        sender_email = "jasurbekbekmirzayev2004@gmail.com"
        receiver_email = reciver
        message = f"""\

        Subject: Verification code
        Sizning tasdiqlash kodingiz : {code}"""
        password = "pkga knoh djtg dtct"
        context = ssl.create_default_context()
        try:
            server = smtplib.SMTP(smtp_server, port)
            server.ehlo()
            server.starttls(context=context)
            server.ehlo()
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, message)
            send_time = time.time()
            return [code, send_time]
        except Exception as e:
            print(e)
        finally:
            server.quit()
        return

    def register(self, fullname, password, email):
        self.users = self.db.get()
        for user in self.users:
            if user["email"] == email:
                return "Bunday foydalanuvchi allaqachon mavjud!"
        if "@" not in email:
            return Fore.RED + Style.BRIGHT + "Emailda xatolik!" + Style.RESET_ALL
        if code_detail:= self.send_verification_code(email):
            code, send_time = code_detail
            verification_code = int(input(f"{email} ga tasdiqlash kodi yuborildi uni kiriting:"))
            current_time = time.time()
            if code != verification_code:
                return Fore.RED + Style.BRIGHT + "Tasdiqlash kodi xato" + Style.RESET_ALL

            if current_time - send_time > 60:
                return Fore.RED + Style.BRIGHT + "Tadiqlash kodini muddati o'tgan" + Style.RESET_ALL

            data = {
                "fullname": fullname,
                "password": password,
                "email": email,
            }
            self.db.create(**data)
        return f"Siz muvofaqiyatliy ro'yxatdan o'tdingiz {fullname}🥳"

    def login(self, email: str, password: str):
        for user in self.users:
            if user["password"] == password and user["email"] == email:
                return f"Assalomu aleykum {user['fullname']} xush kelibsiz!"
        return Fore.RED + Style.BRIGHT + "Bunday foydalanuvchi mavjud emas!😒" + Style.RESET_ALL

    def reset_password(self, email: str ):
        user_email = [user['email'] for user in self.db.get()]
        if email not in user_email:
            return Fore.RED + Style.BRIGHT + "Parollar mos kelmadi" + Style.BRIGHT_ALL
        users = self.db.get()
        for user in users:
            if user["email"] == email:
                user ['password'] = new_password
                break
        self.db.update(users)
        return f"{email} sizning parolingiz muvoffaqiyatli o'zgartirildi"






    def show_users(self):
        data = ""
        for user in self.users:
            data += f"""
    Fullname: {user['fullname']}
    Email: {user['email']}
    Password: ************\n
    """
        return data

    def ui(self):
        while True:
            menu = input("""
    1.📒 Register
    2.🚶 Login
    3.👁 Show users
    0.❌ Exit

>>> """)

            if menu == "1":
                fullname = input("Fullname:")
                email = input("Email:")
                password = input("Password:")
                print(self.register(fullname=fullname, email=email, password=password))
                self.ui()
            elif menu == "2":
                email = input("Email: ")
                password_option = input("[1] - [arol kiriting | [2] - parol yangilash: ")
                if password_option == "1":
                    password = input("password: ")
                    print(self.login(email, password))
                    self.ui()
                elif password_option == "2":
                    email = input("EMAIL adress ni kiriting")
                    print(self.reset_password(email))
                    self.ui()
            elif menu == "3":
                user_data = self.show_users()
                if not user_data:
                    print("Hali foydalanuvchilar mavjud emas!")
                else:
                    print(user_data)

            elif menu == "0":
                print("Chaooooo!👋")
                return


User().ui()
