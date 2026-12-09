import json
from os import system
from time import sleep
import usermanager

with open("database.json", "r") as read:
    reada = json.load(read)


class idk:
    def happy(self):
        while True:
            system("clear")
            print("0 exit")
            index = 0
            for i in reada["goods"]:
                for e, k in i.items():

                    index += 1
                    print(f"{index}__{e}:{k}")
            print(f"{index+1}add")
            print(f"{index+2}user management")
            entry = int(input("choise:"))
            if entry == 0:
                system("clear")

                print("thanks")
                sleep(2.5)
                break
            elif entry <= index:
                system("clear")
                choise = input("delete/change (d/c) ")
                if choise.lower() == "d":
                    reada["goods"].pop(entry-1)
                    with open("database.json", "w") as write:
                        json.dump(reada, write, indent=5)
                elif choise.lower() == "c":
                    system("clear")
                    try:
                        ent = int(input("how much"))
                    except:
                        print("invalid")
                        continue
                    key = list(reada["goods"][entry-1].keys())[0]

                    reada["goods"][entry-1][key] = ent
                    with open("database.json", "w") as write:
                        json.dump(reada, write, indent=5)

            elif entry == index+1:
                system("clear")
                name = input("name")
                prise = int(input("prise"))
                new = {name: prise}
                reada["goods"].append(new)
                with open("database.json", "w") as write:
                    json.dump(reada, write, indent=5)

            elif entry == index+2:
                usermanager.manage()
                print(":)")
                sleep(3)
                break
            else:
                print("invalid")
                continue


if __name__ == "__main__":
    obj = idk()
