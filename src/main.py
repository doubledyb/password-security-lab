from password_manager import authenticate_user, register_user

def main():

    print('1. Register')
    print('2. Login')
    print('3. Exit')

    while True:

        action = input()

        if(action == '1'):

            username = input("Username: ")
            password = input("Password: ")

            ok, msg = register_user(username, password)

            print(msg)

        if(action == '2'):

            username = input("Username: ")
            password = input("Password: ")

            ok, msg = authenticate_user(username, password)

            print(msg)

        if(action == '3'):
            break

if __name__ == "__main__": main()