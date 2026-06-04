
from tkinter import Tk, ttk, Canvas, BOTH, Button
from torres import clase_torres

class interfaz_torres(Tk):
    def __init__(self):
        super().__init__()
        self.geometry("700x700"); self.config(bg="skyblue"); self.title("Torres de hanoi")

        self.canva=Canvas(width=700, height=700, borderwidth="15", highlightbackground="black", background="beige"); self.canva.pack(side="bottom")
        ttk.Label(self, text="Ingrese cantidad de anillos: ", font=("Arial", 12, "bold"), background="beige").place(x=10, y=10)
        self.e1=ttk.Spinbox(self, from_=1, to=10, background="beige"); self.e1.place(x=240, y=10)
        ttk.Button(self, text="Generar anillos", command=self.chalan).place(x=50, y=35)

        self.torre1=clase_torres(self, 100)
        self.torre2=clase_torres(self, 350)
        self.torre3=clase_torres(self, 600)

    def chalan (self):
        n=int(self.e1.get())
        if n>10:
            raise "MUCHOS DISCOS!!!"
        if n in range (0, 11):       
            for i in range (n):
                anillo=Button (self, width=20-i*2, background="goldenrod", text=f"{i+1}", font=("Arial", 12, "bold")) #genera los botones que simulan  los discos
                self.torre1.push(anillo)   
            self.torre1.hanoi(n, self.torre1, self.torre2, self.torre3) #invoca la función de hanoi
            ttk.Button(self, text="Reiniciar anillos", command=self.reiniciar).place(x=170, y=35)
        else:
            raise Exception ("error")

    def reiniciar (self):
        n=int(self.e1.get())
        self.torre3.hanoi(n, self.torre3, self.torre2, self.torre1) #pasa al inverso el orden de las torres para ordenarlos al revés
            
interfaz_torres().mainloop()