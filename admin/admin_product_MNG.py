from tkinter import *
from tkinter import ttk
import json
from pathlib import Path

class goods:
    def __init__(self):
        self.base_dir=Path(__file__).resolve().parent.parent
        with open(self.base_dir/"goods.json","r" ) as goods:
            self.loaded_DB=json.load(goods)

    def commit_changes(self):
        with open(self.base_dir/"goods.json" , "w") as wrote:
            json.dump(self.loaded_DB ,wrote, indent=4)

    def add(self,name,prise):
        self.loaded_DB["goods"].append({name:prise})
        self.commit_changes()

    def delete(self , which):
        self.loaded_DB["goods"].pop(which)
        self.commit_changes()

    def change_name(self, which,newname):
        item=self.loaded_DB["goods"][which]
        old_name=list(item.keys())[0]
        prise=item[old_name]
        item.clear()
        item[newname]=prise
        self.commit_changes()

    def change_prise(self, which,price):
        item=self.loaded_DB["goods"][which]
        old_name=list(item.keys())[0]
        item[old_name]=price
        self.commit_changes()

    def combobox_refresh(self,combobo):
        combolist=[]
        combobo.delete(0,END)
        counter=0
        for i  in self.loaded_DB["goods"]:
            for name in i:
                counter+=1
                combolist.append(f"{counter}___{name}__{self.loaded_DB["goods"][counter-1][name]}")
        combobo["values"]=combolist

    def comboextractor(self ,intry):
        index=intry.current()
        return index
        

class sql_users:
    def __init__(self):
        pass


class display(goods):
    def __init__(self):
        super().__init__()
        self.root=Tk()
        self.root.geometry("500x500")
        self.root.title("ADMIN ACCESS")

    def add_popup(self):
        popup=Toplevel(self.root)
        popup.title("entry")
        popup.geometry("200x200")
        popup.resizable(False,False)
        popup.grab_set()
        label=Label(popup,text="add")
        label.pack()
        name=Entry(popup)
        name.pack()
        price=Entry(popup)
        price.pack()
        submit=Button(
            popup,text="submit",
            command=lambda:(
                print(price),
                self.add(name.get(),int(price.get())),
                self,self.listbox_reload(),
                popup.destroy()
                )
                )
        submit.pack()

    def change_name_popup(self):
        popup=Toplevel(self.root)
        popup.title("entry")
        popup.geometry("200x200")
        popup.resizable(False,False)
        popup.grab_set()
        label=Label(popup,text="Change name")
        label.pack()
        combo=ttk.Combobox(popup)
        self.combobox_refresh(combo)
        combo.pack()
        new_name=Entry(popup)
        new_name.pack()
        submit=Button(popup,
                      text="submit",
                      command=lambda:(
                          self.change_name(which= self.comboextractor(combo),newname=new_name.get()),
                          popup.destroy(),
                          self.listbox_reload()
                          )
                          )
        submit.pack()

    def change_price_popup(self):
        popup=Toplevel(self.root)
        popup.title("entry")
        popup.geometry("200x200")
        popup.resizable(False,False)
        popup.grab_set()
        label=Label(
            popup,
            text="change price"
            )
        label.pack()
        combo=ttk.Combobox(popup)
        self.combobox_refresh(combo)
        combo.pack()

        new_price=Entry(popup)
        new_price.pack()
        submit=Button(popup,
                      text="submit",
                      command=lambda:(
                          self.change_prise(which=self.comboextractor(combo),
                                            price=int(new_price.get())),
                                            popup.destroy(),
                                            self.listbox_reload()
                          )
                      )
        submit.pack()

    def show_goods(self):
        self.frame=Frame(self.root)
        self.frame.pack()
        self.listbox=Listbox(self.frame)
        self.listbox.pack()
        deletebtn=Button(
            self.frame ,
            text="delete",
            command=lambda:(
                self.delete(self.listbox.curselection()[0]),
                self.listbox_reload()
                )
                )
        deletebtn.pack()
        addbtn=Button(
            self.frame,
            text="add" ,
            command=lambda:(
                self.add_popup(),
                self.listbox_reload()
            )
            )
        addbtn.pack()

        cnbtn=Button(
            self.frame,
            text="change name" ,
            command=lambda:(
                self.change_name_popup(),
                self.listbox_reload()
            )
            )
        cnbtn.pack()

        cpbtn=Button(
            self.frame,
            text="Change price" ,
            command=lambda:(
                self.change_price_popup(),
                self.listbox_reload()
            )
            )
        cpbtn.pack()

    def listbox_reload(self):
        self.listbox.delete(0,END)
        counter=0
        for i  in self.loaded_DB["goods"]:
            for name in i:
                    counter+=1
                    self.listbox.insert(
                        END,
                        f"{counter}____{name}:{self.loaded_DB["goods"][counter-1][name]}."
                        )
    

    def main(self):
        self.show_goods()
        self.listbox_reload()
        self.root.mainloop()

        



if __name__ == "__main__":
    obj=display()
    obj.main()

