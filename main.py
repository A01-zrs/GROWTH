from os import system
from time import sleep
import PR_cofe_oop
import json
import adminstrator
import sing_in

class Verifier:
    def __init__(self):
        pass

    def intry(self, name, passkode):
        with open("database.json", "r") as Vr:
            loadedjson = json.load(Vr)

        if loadedjson["user"][0]["name"] == name:
            if passkode == loadedjson["user"][0]["password"]:
                obj = adminstrator.idk()
                obj.happy()
                return "die"
            else:
                return False

        else:
            for i in loadedjson["user"]:
                eterable = i["name"]
                eterableP = i["password"]

                if eterable == name:
                    if passkode == eterableP:
                        system("clear")
                        PR_cofe_oop.good()
                        co = PR_cofe_oop.cofee()
                        co.main()
                        return "die"
                        break

                    else:
                        return False
                else:
                    continue
    

    def check(self, name,passw):
        with open("database.json", "r") as Vr:
            self.loadedjson = json.load(Vr)
        for i in self.loadedjson["user"]:
            eterable = i["name"]
            eterableP = i["password"]

            if eterable == name:
                if eterableP==passw:
                    return True        
    def count(self ,name):
        self.index=0
        for i in self.loadedjson:
            self.index+=1
            if name == i:
                return self.index
            

    def show(self):
        while True:
            print("*"*30)
            print("login:")
            print(f"\t enter")
            print("passworld:")
            print("\t *************")
            logtype=input("sign in/log in/cp/cn")
            if logtype.lower() == "sign in":
                obj=sing_in.main()
                obj.main()
                
                



            elif logtype.lower()== "log in":
                self.username = input("username")
                self.passkode = input("password")
                a = self.intry(self.username, self.passkode)
                if a == True:
                    break
                elif a == "die":
                    break
                else:
                    system("clear")
                    print("valid account")
                    sleep(3)
                    system("clear")
                    continue

            elif logtype.lower()=="cn":
                username=input("username:")
                password=input("password:")
                if self.check(username,password):
                    index=self.count(username)
                    nn=input("newname")
                    self.loadedjson["user"][self.index-1]["name"]=nn
                    with open("database.json" ,"w") as write:
                        json.dump(self.loadedjson , write , indent=5)
                else:
                    print("invalid")
                    sleep(3)

            elif logtype.lower()=="cp":
                username=input("username:")
                password=input("password:")
                if self.check(username,password):
                    index=self.count(username)
                    nn=input("newpassworld")
                    self.loadedjson["user"][self.index-1]["password"]=nn
                    with open("database.json" ,"w") as write:
                        json.dump(self.loadedjson , write , indent=5)
                else:
                    print("invald")
                    sleep(2)                    
            else:
                print("invalid")
                sleep(3)
                system("clear")

obj = Verifier()
obj.show()
