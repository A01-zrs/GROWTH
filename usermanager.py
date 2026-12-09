from os import system
from time import sleep
import json

with open("database.json", "r") as read:
    loaded = json.load(read)


class manage():
    def __init__(self):
        while True:
            system("clear")
            print("_"*22)
            print("0__EXIT")
            index = 0
            for i in loaded["user"]:
                index += 1
                print(f"{index}__{i["name"]}")
            entry = int(input('choise'))
            if entry == 0:
                print("tnx :)")
                sleep(2)
                system("clear")
                break

            elif entry==1:
                

                setp=input('set pass:')
                loaded["user"][entry-1]["password"]=setp
    
                with open("database.json","w") as write:
                    json.dump(loaded,write,indent=5)
                
            elif 1 < entry <= index:
                system("clear")
                print("change username/delete/change passworld")
                status_entry = input("D/CN/CP")
                if status_entry.lower() == "d":
                    loaded["user"].pop(entry-1) 
                    with open("database.json" ,"w") as write:
                        json.dump(loaded,write, indent=5)
                elif status_entry.lower()== "cp":
                    setpassword=input("set the password")
                    loaded["user"][entry-1]["password"]=setpassword
                    with open("database.json" ,"w") as write:
                        json.dump(loaded,write,indent=5)
                        print("password has  set successfuly")
                        sleep(3)
                        system("clear")
                elif status_entry.lower()== "cu":
                    setname=input("set the username")
                    loaded["user"][entry-1]["name"]=setname
                    with open("database.json" ,"w") as write:
                        json.dump(loaded,write,indent=5)
                        print("username has  aded successfuly")
                        sleep(3)
                        system("clear")
                else:
                    print("invalid")
                    sleep(2)
                    continue
            else:
                print("idk how but invalid")
                sleep(2)
                system("clear")
                continue

if __name__=="__main__":
    manage()
