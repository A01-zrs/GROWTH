from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import json
from pathlib import Path

class value:
    def __init__(self):
        self.order={}
        base_dir=Path(__file__).resolve().parent.parent
        
        with open(base_dir/"goods.json", "r") as db:
            self.loaded= json.load(db)
    def stuff(self):
        print(self.loaded["goods"])
        counter=0
        for _ in range(len(self.loaded["goods"])):
            
            something=self.loaded["goods"][counter]
            self.order.update(something)
            counter+=1



class display(value):

    def __init__(self):
        super().__init__()
        self.stuff()
        self.root = Tk()
        self.root.title("my seccond app")
        self.root.config(bg=("black"))
        self.root.resizable(False, False)
        self.goods = self.order
        self.persuated = []
        self.showitem = {}

    def calculate(self):
        
        try:
            self.calculated=0
                
            
            for i,e in self.showitem.items():
                print(i,e)
                prise=self.goods[i]
                self.calculated+=prise*e
            self.total.config(text=f"total:{self.calculated}")
        except:
            self.total.config(text=f"total:{0}")

    def persuit(self):
        if self.showitem == {}:
            masage=messagebox.showwarning(title="warning:(",message="your buy list is empty:(")
        
        else:
            self.persuated=[]
            self.showitem={}
            self.orders.delete(0,END)
            self.total.config(text=f"total:{0}")
            self.calculated=0            
            messagebox.showinfo("persuited:)","thanks")
            self.root.after(3000,self.root.destroy)



    def rm(self, arg):
        if arg == ():
            error = messagebox.showwarning(
                title="Error", message="you haven't selected any thing yet:(")
        else:
            print(arg)
            key = self.persuated[int(arg[0])]
            self.persuated.pop(arg[0])

            if self.showitem[key] == 1:
                self.orders.delete(arg)
                self.showitem.pop(key)
                print(self.showitem)

            elif self.showitem[key] > 1:
                self.showitem[key] -= 1
                self.orders.delete(0, END)
                for i, e in self.showitem.items():

                    self.orders.insert(END, f"{e}__{i}")
                    self.orders.config(height=self.orders.size())

            self.orders.config(height=self.orders.size())
            self.calculate()

    def checklist(self):

        frame = Frame(self.root)
        frame.pack(side=LEFT)

        uselesslabel = Label(
            frame,
             text="____checklist____"
             )
        uselesslabel.pack(pady=10)

        self.orders = Listbox(frame)
        self.orders.pack()

        self.total = Label(
            frame,
            text=f"total:{0}"
            )
        self.total.pack()

        self.rmbutton = Button(
            frame, text='delete',
            command=lambda: self.rm(self.orders.curselection())
            )

        self.rmbutton.pack(side=LEFT)

        self.pers=Button(
            frame,text="persuit",
            command=self.persuit
        )
        self.pers.pack(pady=10)

    def add(self, items):
        if items in self.showitem:
            self.showitem[items] += 1
        else:
            self.showitem[items] = 1

        print(self.showitem)

        self.orders.delete(0, END)
        for i, e in self.showitem.items():

            self.orders.insert(END, f"{e}__{i}")
        self.orders.config(height=self.orders.size())
        self.persuated.append(items)
        self.calculate()
        print(self.persuated)

    def show(self):
        frame = Frame(self.root)
        frame.pack(side=RIGHT)

        label1 = Label(frame, text='_____menu____')
        label1.pack(side=TOP, pady=40)
        cambobox = ttk.Combobox(frame,
                                values=list(self.goods.keys()),
                                state='readonly'
                                )
        cambobox.pack()

        submit = Button(frame,
                        text='add to list',
                        command=lambda: self.add(cambobox.get())
                        )
        submit.pack(side=BOTTOM)
        self.checklist()

    def main(self):
        self.show()
        self.root.mainloop()

if __name__=="__main__":
    obj = display()
    obj.main()
