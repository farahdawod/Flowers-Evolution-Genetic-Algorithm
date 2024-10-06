class Flower:
    def __init__(self, centerSize:int, centerR:int, centerG:int, centerB:int, petalR:int, petalG:int, petalB:int,numberPetals:int):
    
        self.centerSize= centerSize
        self.centerR= centerR
        self.centerG= centerG
        self.centerB= centerB
        self.petalR= petalR
        self.petalG= petalG
        self.petalB= petalB
        self.numberPetals=numberPetals
        self.chromosome=[0]*8
        self.chromosome[0]=centerSize
        self.chromosome[1]=centerR
        self.chromosome[2]=centerG
        self.chromosome[3]=centerB
        self.chromosome[4]=petalR
        self.chromosome[5]=petalG
        self.chromosome[6]=petalB
        self.chromosome[7]=numberPetals






      