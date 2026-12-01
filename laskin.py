def laskin():
    while True:
        laskutyyppi = input("kerto, jako, plus, miinus:") 
        
        if laskutyyppi == "kerto":
            luku1 = input("Syötä ensimmäinen luku")
            luku2 = input("Syötä toinen luku")
            try:
                tulo = float(luku1) * float(luku2)
                print(f"Lukujen {luku1} ja {luku2} tulo on {tulo}")
            except ValueError:
                print("Syötä luvut muodossa 12.64")
            
    
        elif laskutyyppi == "jako":
            luku1 = input("Syötä ensimmäinen luku")
            luku2 = input("Syötä toinen luku")
            try:
                jako = float(luku1) / float(luku2)
                print(f"Lukujen {luku1} ja {luku2} osamäärä on {jako}")
            except ValueError:
                print("Syötä luvut muodossa 12.64")
            
        
        elif laskutyyppi == "miinus":
            luku1 = input("Syötä ensimmäinen luku")
            luku2 = input("Syötä toinen luku")
            try:
                erotus = float(luku1) * float(luku2)
                print(f"Lukujen {luku1} ja {luku2} erotus on {erotus}")
            except ValueError:
                print("Syötä luvut muodossa 12.64")
                laskin()

        elif laskutyyppi == "plus":
            luku1 = input("Syötä ensimmäinen luku")
            luku2 = input("Syötä toinen luku")
            try:
                summa = float(luku1) * float(luku2)
                print(f"Lukujen {luku1} ja {luku2} summa on {summa}")
            except ValueError:
                print("Syötä luvut muodossa 12.64")
            
        elif laskutyyppi == "Exit":
            break