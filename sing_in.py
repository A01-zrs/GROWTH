import json
import time
import os




class main:
    def __init__(self):
        print("_"*22)
        self.username = input("username")
        self.passworld = input("passworld")

    def check(self , name ):
        with open("database.json", "r") as read:
            loaded= json.load(read)

            for i in loaded["user"]:
                if name == i["name"]:
                    print("existing one :)")
                    time.sleep(3)
                    os.system("clear")
                    return True
                    break
                
                

    def adduser(self ,name , passw):
        with open("database.json" , "r") as read:
            loaded = json.load(read)

        newuser={"name":name,"password":passw}
        loaded["user"].append(newuser)

        with open("database.json" ,"w" ) as write:
            json.dump(loaded ,write ,indent=5)

    def main(self):
        if self.check(self.username):
            pass

        else:
            self.adduser(self.username,self.passworld)        
            

if __name__== "__main__":
    obj=main()
    obj.main()