from tkinter import *
import time

class Dog:
    def __init__(self, name, breed, gender, age, personality):
        self.dogname = name
        self.dogbreed = breed
        self.doggender = gender
        self.dogage = age
        self.dogpersonality = personality
    
    def dogog(self):
        print("Name : " + self.dogname)
        print("Breed : " + self.dogbreed)
        print("Gender : " + self.doggender)
        print("Age : " + self.dogage)
        print("Personality : " + self.dogpersonality)
        print("")

aname = input("What is your dog's name? ")
print("Cool name.")
time.sleep(1)
abreed = input("What is your dog's breed? ")
print("Nice.")
time.sleep(1)
agender = input("What's your dog's gender? ")
print("Alright.")
time.sleep(1)
if agender == "male" or "Male":
    aage = input("So how old is he? ")
    print("Wow.")
    time.sleep(1)
    apersonality = input("And finally, how does he act? ")
elif agender == "female" or "Female":
    aage = input("So how old is she? ")
    print("Wow.")
    time.sleep(1)
    apersonality = input("And finally, how does she act? ")
else:
    aage = input("So how old is it? ")
    print("Wow.")
    time.sleep(1)
    apersonality = input("And finally, how does it act? ")
print("Calculating result.")   
time.sleep(1)
print("Calculating result..")   
time.sleep(1)
print("Calculating result...")   
time.sleep(1)
print("I lied you're not learning anything new from this.") 

pizza = Dog(aname, abreed, agender, aage, apersonality)
pizza.dogog()