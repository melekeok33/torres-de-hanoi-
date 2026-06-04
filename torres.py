from time import sleep

class clase_torres ():
    def __init__(self, v:App, px:int):

        self.v=v #la ventana junto a todos sus atributos
        self.sp=0 #stack pointer
        self.data=[None]*10 #stack 
        self.pos=px #posición en el eje x
        self.v.canva.create_line(px-75, 650, px+75, 650, fill="SaddleBrown", width=10) #genera la base de la torre
        self.v.canva.create_line(px, 650, px, 300, fill="SaddleBrown", width=5) #genera la torre 


    def hanoi (self, n, a, b, c): #funcion recursiva de hanoi: love u
        if n == 1:
            anillo=a.pop()
            a.paso_pop(anillo)
            a.paso(anillo,c.pos)
            c.push(anillo)
            #return n
        else:
            self.hanoi(n-1, a, c, b)
            self.hanoi(1, a,b,c )
            self.hanoi(n-1, b,a,c)

    def push (self, ani):
        self.data[self.sp]=ani
        self.sp+=1
        for y in range (100, 650-self.sp*30, 5): #push es equivalente a meter un anillo en la torre
            ani.place(x=self.pos-ani.winfo_width()//2, y=y)
            self.v.canva.update()
            #sleep(0.01)
        
        #self.hanoi(n, self.v.torre1, self.v.torre2, self.v.torre3 )
        
    def pop (self): #solamente saca el número del stack
        self.sp-=1
        return self.data[self.sp]

    def paso(self, ani,destino=600):
        var=ani.winfo_x() 
        paso = 5 if var < destino else -5 #operador ternario para determinar si el anillo debe de moverse a la izquierda o a la derecha
        for px in range(var, destino, paso):
            ani.place(x=px-ani.winfo_width()//2, y=150)
            self.v.canva.update()
            #sleep(0.01)
        return
    
    def paso_pop(self, ani): #pop es equivalente a sacar un anillo de la torre, hace el movimiento de sacar
        for y in range (500-self.sp*30, 200, -5):
            ani.place(x=self.pos-ani.winfo_width()//2, y=y)
            self.v.canva.update()
            #sleep(0.01)

                        
        

    

    
    


