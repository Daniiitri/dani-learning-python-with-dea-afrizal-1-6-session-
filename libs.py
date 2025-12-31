import socket
from time import sleep
PC_name = socket.gethostname()

def welcome_massage():
    style = "*" * (len (PC_name) + 6)
    print (style)
    print (f"** {PC_name} **")
    print (style)
    
def exit_program():
    print('program di hentikan')
    sleep(1)
    print('3..')
    sleep(1)
    print('2..')
    sleep(1)
    print('1..')
    sleep(1)
    print('program berhenti')
    
if __name__  == '__main__':
    welcome_massage()
    exit_program()
