import random;
from flower import Flower;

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
        crossover=[0]* len(population)
        for i in range(len(crossover)):
            crossover[i]=Flower(population[i].centerSize,population[i].centerR,
                                population[i].centerG,population[i].centerB,
                                population[i].petalR, population[i].petalG,
                                population[i].petalB,population[i].numberPetals)
        
        index1=0
        index2=0
        
        for i in range(0,int(len(crossover)*0.75)):
            crossoverPoint= random.randint(0,7)
            index1=0
            index2=0
            while(index1==index2):
                index1=random.randint(0,len(crossover)-1)
                index2=random.randint(0,len(crossover)-1)

            for c in range(crossoverPoint, len(crossover[0].chromosome)):
                temp=crossover[index1].chromosome[c]
                crossover[index1].chromosome[c]=crossover[index2].chromosome[c]
                crossover[index2].chromosome[c]=temp

                match c:
                    case 0:
                        crossover[index1].centerSize=crossover[index1].chromosome[c]
                        crossover[index2].centerSize=temp
                    case 1:
                        crossover[index1].centerR=crossover[index1].chromosome[c]
                        crossover[index2].centerR=temp
                    case 2:
                        crossover[index1].centerG=crossover[index1].chromosome[c]
                        crossover[index2].centerG=temp
                    case 3:
                        crossover[index1].centerB=crossover[index1].chromosome[c]
                        crossover[index2].centerB=temp
                    case 4:
                        crossover[index1].petalR=crossover[index1].chromosome[c]
                        crossover[index2].petalR=temp
                    case 5:
                        crossover[index1].petalG=crossover[index1].chromosome[c]
                        crossover[index2].petalG=temp
                    case 6:
                        crossover[index1].petalB=crossover[index1].chromosome[c]
                        crossover[index2].petalB=temp
                    case 7:
                        crossover[index1].numberPetals=crossover[index1].chromosome[c]
                        crossover[index2].numberPetals=temp
                    
        return crossover

    def regenerate(population, fitness, generationNumber, populationSize):
        
        generationNumber+=1
        mutationRate=0.05
        duplicated= Generation.selection(fitness,population)
        crossover= Generation.crossover(duplicated)
        mutation=Generation.mutate(crossover,mutationRate)
        return mutation, populationSize, generationNumber
    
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

    def mutate(population, mutation_rate):
        mutation = [0] * len(population)
        for i in range(len(population)):
            mutation[i]=Flower(population[i].centerSize,population[i].centerR,
                                population[i].centerG,population[i].centerB,
                                population[i].petalR, population[i].petalG,
                                population[i].petalB,population[i].numberPetals)
        for i in range(len(population)) :
            for j in range(len(mutation[i].chromosome)):
                if random.random() < mutation_rate: 
                    flowerMutated = Generation.mutate_gene(mutation[i], j)
                    mutation[i]=flowerMutated
                
        return mutation

    
    def mutate_gene(flower, gene_index):
        result=None
        match gene_index:
            case 0:
                centerSize = random.randint(10, 40)
                result=Flower(centerSize,flower.centerR,
                                flower.centerG,flower.centerB,
                                flower.petalR, flower.petalG,
                                flower.petalB,flower.numberPetals)
            case 1:
                centerR = random.randint(0, 255)
                result=Flower(flower.centerSize,centerR,
                                flower.centerG,flower.centerB,
                                flower.petalR, flower.petalG,
                                flower.petalB,flower.numberPetals)
            case 2:
                centerG = random.randint(0, 255)
                result=Flower(flower.centerSize,flower.centerR,
                                centerG,flower.centerB,
                                flower.petalR, flower.petalG,
                                flower.petalB,flower.numberPetals)
            case 3:
                centerB = random.randint(0, 255)
                result=Flower(flower.centerSize,flower.centerR,
                                flower.centerG,centerB,
                                flower.petalR, flower.petalG,
                                flower.petalB,flower.numberPetals)
            case 4:
                petalR = random.randint(0, 255)
                result=Flower(flower.centerSize,flower.centerR,
                                flower.centerG,flower.centerB,
                                petalR, flower.petalG,
                                flower.petalB,flower.numberPetals)
            case 5:
                petalG = random.randint(0, 255)
                result=Flower(flower.centerSize,flower.centerR,
                                flower.centerG,flower.centerB,
                                flower.petalR, petalG,
                                flower.petalB,flower.numberPetals)
            case 6:
                petalB = random.randint(0, 255)
                result=Flower(flower.centerSize,flower.centerR,
                                flower.centerG,flower.centerB,
                                flower.petalR, flower.petalG,
                                petalB,flower.numberPetals)
            case 7:
                numberPetals = random.randint(0, 7)
                result=Flower(flower.centerSize,flower.centerR,
                                flower.centerG,flower.centerB,
                                flower.petalR, flower.petalG,
                                flower.petalB,numberPetals)

        return result
 


        

        

        


    