from libs import welcome_massage, exit_program
from games import cuypuy
from tools import warung

def menu():
    user_option = int (input(f'silahkan pilih program nya:\n1. games cuypuy\n2. warung mini\n3. keluar program \nsilahkan pilih:'))
    if user_option == 1:
        cuypuy.start()
    elif user_option == 2:
        warung.start()
    elif user_option == 3:
        exit_program()
    else:
        print('silahkan pilih yang ada di menu')
def main():
    welcome_massage()
    menu()

if __name__  == '__main__':
    main()

