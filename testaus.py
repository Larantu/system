#----------------------------------------------------------------------------------------

#Programs
class Programs:
    pass

#-----------------------------------------------------------------------------------------
#Google

Google = Programs()

from Google import google
     
#----------------------------------------------------------------------------------------          

#Quessin game

Ques_number = Programs()

from Ques_game import Guessing

#----------------------------------------------------------------------------------------    

#Consoles

from consoles import console1

#--------------------------------------------------------------------------------------           

#Help

from help import help

#---------------------------------------------------------------------------------------

#Laskin

Laskin = Programs()

from laskin import laskin
    
#----------------------------------------------------------------------------------------

#Käyttäjän tiedot

class Käyttäjät:
    def __init__(self):
        self.salasana = None
        self.ohjelmat = [Google, Laskin]
        self.nimi = None

from Käyttäjät import *

#------------------------------------------------------------------------------------------

#Login

from login import Login

from login import Login_error

#-------------------------------------------------------------------------------------------

def start_system():
    Login()
    Login_error()

#-------------------------------------------------------------------------------------------

start_system()



    

