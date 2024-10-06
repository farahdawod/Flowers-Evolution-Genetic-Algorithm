import numpy as np
import random;
from flower import Flower;
import tkinter as tk
import copy
#from main2 import Main
#from main2 import Main
class Generation:


    def selection(fitness, population):

        fittest=0
        index=0
        selected=[0]* (len(population)//2)
        duplicated=[0]* len(population)
        for i in range(len(population)//2):
            fittest=0
            for j in range(len(population)):
                if fitness[j]>fittest:
                    fittest=fitness[j]
                    index=j

            selected[i]=index
            fitness[index]=0

        for i in range(0,len(selected)*2,2):
            duplicated[i]=population[selected[i//2]]
            duplicated[i+1]=duplicated[i]  

        return duplicated   

    def crossover(population):
        crossoverPoint= random.randint(0,7)
        print(crossoverPoint)
        crossover=[0]* len(population)
        for i in range(len(crossover)):
            crossover[i]=Flower(population[i].centerSize,population[i].centerR,
                                population[i].centerG,population[i].centerB,
                                population[i].petalR, population[i].petalG,
                                population[i].petalB,population[i].numberPetals)
            
       # crossover=copy.deepcopy(population)

        for c in range(crossoverPoint, len(crossover[0].chromosome)):
            for i in range(0,len(crossover)//2):
                temp=crossover[i].chromosome[c]
                crossover[i].chromosome[c]=crossover[len(crossover)-i-1].chromosome[c]
                crossover[len(crossover)-i-1].chromosome[c]=temp

                match c:
                    case 0:
                        crossover[i].centerSize=crossover[i].chromosome[c]
                        crossover[len(crossover)-i-1].centerSize=temp
                    case 1:
                        crossover[i].centerR=crossover[i].chromosome[c]
                        crossover[len(crossover)-i-1].centerR=temp
                    case 2:
                        crossover[i].centerG=crossover[i].chromosome[c]
                        crossover[len(crossover)-i-1].centerG=temp
                    case 3:
                        crossover[i].centerB=crossover[i].chromosome[c]
                        crossover[len(crossover)-i-1].centerB=temp
                    case 4:
                        crossover[i].petalR=crossover[i].chromosome[c]
                        crossover[len(crossover)-i-1].petalR=temp
                    case 5:
                        crossover[i].petalG=crossover[i].chromosome[c]
                        crossover[len(crossover)-i-1].petalG=temp
                    case 6:
                        crossover[i].petalB=crossover[i].chromosome[c]
                        crossover[len(crossover)-i-1].petalB=temp
                    case 7:
                        crossover[i].numberPetals=crossover[i].chromosome[c]
                        crossover[len(crossover)-i-1].numberPetals=temp
                    



        #    temp=population[i].chromosome[crossoverPoint]
        #    population[i].chromosome[crossoverPoint]=population[len(population)-i-1].chromosome[crossoverPoint]
        #    population[i].numberPetals= population[i].chromosome[crossoverPoint]
        #    population[len(population)-i-1].chromosome[crossoverPoint]=temp
        #    population[len(population)-i-1].numberPetals=temp
        Generation.printpopulation(crossover)
        return crossover



    def regenerate(population, fitness, generationNumber, populationSize):
        
        generationNumber+=1
        duplicated= Generation.selection(fitness,population)
        Generation.printpopulation(duplicated)
        crossover= Generation.crossover(duplicated)
        return crossover, populationSize, generationNumber
    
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

     


        

        

        


    