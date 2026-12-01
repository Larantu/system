def console1():
    print("Opening console")
    prosent1 = 0 
    for i in range(100):
            
        prosent1 = prosent1 + 1
        print(f"{prosent1}%")
        time.sleep(0.01)
    print("Console opened")
    
    while True:
            console = input("Console/")
            if console == "Google":
                if Google in Vilho.ohjelmat:
                    google()
            elif console == "Calculator":
                if Laskin in Vilho.ohjelmat:
                        laskin()
                else:
                    print("You have to download calculator to open this app")
            elif console == "Ques_game":
                if Ques_number in Vilho.ohjelmat:
                    Guessing()
                else:
                    print("You have to download Ques_game to open this app")
            elif console == "Help":
                help()
            elif console == "apps":
                print(f"This is not working")
            elif console == "Exit":
                break
    Login()

