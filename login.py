from Käyttäjät import *
from testaus import Käyttäjät
import time
from consoles import console1



def Login():    
    for i in range(3):
        login = str(input("user:"))
        if login == Vilho.nimi:
            salasana = input("pasword:")
            if  salasana == Vilho.salasana:
                console1()
            else:
                print("Wrong Pasword")
        elif login == Nooa.nimi:
            salasana = input("pasword:")
            if  salasana == Nooa.salasana:
                console1()
            else:
                print("Wrong Pasword")
        elif login == Noel.nimi:
            salasana = input("pasword:")
            if  salasana == Noel.salasana:
                console1()
            else:
                print("Wrong Pasword")
        elif login == "Exit":
            exit()                   
        else:
            print(f"No user named {login} found")

def Login_error():
    print("Your system has lockked for 30 secounds")
    lockedsystemtime = 30
    for i in range(30):
        print(f"You have to wait {lockedsystemtime}s")
        lockedsystemtime = lockedsystemtime - 1
        time.sleep(1)
    Login()