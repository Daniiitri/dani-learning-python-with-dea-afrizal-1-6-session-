import random
import main

def start():
    while True:
        bentuk_goa = "|_|"
        goa_kosong = [bentuk_goa] *4
        goa = goa_kosong.copy()

        cuypuy_position = random.randint(1, 4)
        goa[cuypuy_position -1] ="|0_0|"

        goa_kosong = ' '.join(goa_kosong)
        goa = ' '.join(goa)
        print (f'coba perhatikan goa di bawah ini  {goa_kosong} ')
        
        pilihan_user = int(input("menurut kamu di manakah \ncupuy berada [1 / 2/ 3/ 4]: "))
            
        if pilihan_user == cuypuy_position:
                print(f"\n {goa} \n \nselamat kamu menang, posisi ada di {cuypuy_position} dan pilihan mu adalah {pilihan_user}")
        else :
                print(f"\n \npilihanmu salah bukan berada di situ, tapi berada di {goa} \n, kamu memilih {pilihan_user}")
        play_again = input("\n \n apakah ingin melanjutkan permainan lagi ? [y/n]")
        if play_again == "n":
            main.menu()

if __name__ == '__main__':
    start()