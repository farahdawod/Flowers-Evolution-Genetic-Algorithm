import tkinter as tk
import time
from generation import Generation
import math

class ShapeHoverApp:
    def __init__(self, root, populationSize: int, population):
        self.root = root
        self.root.title("Flower Generation")
        self.flowers= population

       # self.generation=Generation()
        self.generationNumber= 0
        self.populationSize=populationSize

        self.rects=[0]* populationSize
        self.hover_starts=[None]*populationSize
        self.total_hover_times = [0] * 8 
        self.population=population

        self.canvas = tk.Canvas(self.root, width=1500, height=400)
        self.canvas.pack()

        self.update_button = tk.Button(
            self.root, 
            text="Update & Redraw", 
            command=self.update_and_redraw,
            width=20,
            height=5
        )
        self.update_button.pack(pady=20)

        # Label to show hover time
        self.hover_time_label = tk.Label(self.root, text="Hover time: 0.00s", font=("Helvetica", 14))
        self.hover_time_label.pack(pady=20)
        self.draw()


    def update_and_redraw(self):
        print("button clicked")
        population,populationSize,generationNumber= Generation.regenerate(self.population, self.total_hover_times,self.generationNumber,self.populationSize)
        self.population=population
        self.populationSize=populationSize
        self.generationNumber=generationNumber
        self.total_hover_times = [0] * 8 
        self.update_hover_time_label()
        self.draw()


    def draw(self):

         # draw a rectangle
        self.canvas.delete("all")
        self.canvas.create_text(250, 350, text=f"Generation: {self.generationNumber}", font=("Helvetica", 14), fill="blue")
        x1=10
        y1=10
        x2=150
        y2=225
        width= x2-x1

        for i in range(8):
            rect_id= self.canvas.create_rectangle(x1, y1, x2, y2, fill="white", outline="black", width=1)
            self.drawFlower(x1, y1, x2, y2, radius=self.population[i].centerSize, index=i)
            self.rects.append(rect_id)
            self.canvas.tag_bind(rect_id, '<Enter>', self.on_enter(i))  # Pass index i
            self.canvas.tag_bind(rect_id, '<Leave>', self.on_leave(i)) 
            x1= x2+20
            x2= x1+width
         



    def rgb_to_hex(self, r, g, b):
        return f'#{r:02x}{g:02x}{b:02x}'
    
    def drawFlower(self, x1, y1, x2, y2, radius, index):
        center_x = (x1 + x2) / 2
        center_y = (y1 + y2) / 2
        petalRadius = 12
        petalDistance = radius + petalRadius 
        stem_height = 100

        centerColour= self.rgb_to_hex(self.population[index].centerR,self.population[index].centerG, self.population[index].centerB)
        petalColour= self.rgb_to_hex(self.population[index].petalR,self.population[index].petalG, self.population[index].petalB)

        stem_start_y = center_y  # stem start
        stem_end_y = stem_start_y + stem_height  # stem end


        self.canvas.create_line(center_x, stem_start_y, center_x, stem_end_y, fill="green", width=2)  # Draw stem
          # drawing petals
        for i in range(self.population[index].numberPetals):
            # angle for each petal
            angle = 2 * math.pi * (i / self.population[index].numberPetals)  # in radians
            
            # position of each petal
            petal_x = center_x + petalDistance * math.cos(angle)
            petal_y = center_y + petalDistance * math.sin(angle)
            
            # drawing each petal
            bounding_box = (petal_x - petalRadius, petal_y - petalRadius, petal_x + petalRadius, petal_y + petalRadius)
            self.canvas.create_oval(bounding_box, fill=petalColour, outline=petalColour)

        # bounding box for flower center
        bounding_box = (center_x - radius, center_y - radius, center_x + radius, center_y + radius)
        
        # drawing flower center
        self.canvas.create_oval(bounding_box, fill=centerColour, outline=centerColour)
       
      






    def on_enter(self, index):

        def enter(event):
            self.hover_starts[index] = time.time()

        return enter

    def on_leave(self, index):

        def leave(event):
            if self.hover_starts[index] is not None:
                hover_duration = time.time() - self.hover_starts[index]
                self.total_hover_times[index] += hover_duration
                self.hover_starts[index] = None
                self.update_hover_time_label()
        
        return leave
    
    def update_hover_time_label(self):
        hover_time_text = ", ".join([f"{t:.2f}s" for t in self.total_hover_times])
        self.hover_time_label.config(text=f"Hover times: {hover_time_text}")

#if __name__ == "__main__":
#    root = tk.Tk()

#    app = ShapeHoverApp(root, , [])
#    root.mainloop()
