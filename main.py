import numpy as np
import random;
from flower import Flower;
from ui import ShapeHoverApp;
import tkinter as tk
class Main:
    populationSize=8
    population= [0]* populationSize

    def initialize(population):
        for i in range(8):
            centerSize= random.randint(10,40)
            centerR= random.randint(0,255)
            centerG= random.randint(0,255)
            centerB= random.randint(0,255)
            petalR= random.randint(0,255)
            petalG= random.randint(0,255)
            petalB= random.randint(0,255)
            numberPetals= random.randint(0,7)
            flower= Flower(centerSize, centerR,centerG,centerB,petalR,petalG,petalB,numberPetals)
            population[i]=flower

    def printpopulation(population):
        for i in range(len(population)):
            print(f"flower {i}, centersize: {population[i].centerSize}, "
                  f"centerR: {population[i].centerR}, "
                  f"centerG: {population[i].centerG},"
                  f"centerB: {population[i].centerB},"
                  f"petalR: {population[i].petalR},"
                  f"petalG: {population[i].petalG},"
                  f"petalB: {population[i].petalB},"
                  f"numberPetals: {population[i].numberPetals}")
            for j in range(8):
                print(f"chromosome: {population[i].chromosome[j]}")


    def create_app(populationSize,population):
        root = tk.Tk()
        app = ShapeHoverApp(root, populationSize, population)
        root.mainloop()




    initialize(population)
    printpopulation(population)
    create_app(populationSize,population)