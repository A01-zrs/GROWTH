import os
import time
import json



orders = {

}
class good:
    def __init__(self):
        with open("database.json" ,"r") as Database:
            loaded=json.load(Database)
        databasecounter=0
        for _ in range (len(loaded["goods"])):
            databasecounter+=1
            item=loaded["goods"][databasecounter-1]
            orders.update(item)




class cofee:

    def __init__(self):
        self.order = []
        self.order2 = []
        self.get = None
        self.get2 = None
        self.goodsindex = 0
    def value(self):
        print("___menu___:")
        
        count2 = 0
        for i, e in zip(orders, orders.values()):
            count2 += 1
            print(f'{count2}_{i} :{e}')
        
        print(f'{count2+1} pay')

        print(f"{count2+2}_checklist")

        print(f"{count2+3}_exit")
        

        print('_'*18)
        self.goodsindex=count2
        
        count2=0
        self.get = int(input("your order"))

    def add(self):
        self.order.append(list(orders.values())[self.get - 1])
        self.order2.append(list(orders.keys())[self.get - 1])
        print('ok now it is in your shoping list')
        time.sleep(2)

    def calculate(self):
        print("0_Back")
        mylist = list(set(self.order2))
        output = []
        count3 = 0
        for es in self.order2:
            x = self.order2.count(es)
            index = mylist.index(es)
            output.append(f"{mylist[index]}__{x}")
            output = list(set(output))
        for i in output:
            count3 += 1
            print(f'{count3}.___{i}')
        print(f'total {sum(self.order)}T')
        self.choose = int(input("choose:"))

    def payment(self):
        mylist = list(set(self.order2))
        output = []
        count = 0
        for es in self.order2:
            x = self.order2.count(es)
            index = mylist.index(es)
            output.append(f"{mylist[index]}__{x}")
            output = list(set(output))

        for i in output:
            count += 1
            print(f'{count}.___{i}')
        print(sum(self.order))
        self.get2 = str(
            input("your debt do you want to pay it now?(y/n)")
        )

    def recipe(self):
        mylist = list(set(self.order2))
        output = []
        count = 0
        file = open("recipe.txt", "w")
        file.close()
        for es in self.order2:
            x = self.order2.count(es)
            index = mylist.index(es)
            output.append(f"{mylist[index]}__{x}")
            output = list(set(output))
        file = open("recipe.txt", "a")
        for iii in output:
            file.write('\n' + iii)
        last = f'total {sum(self.order)}T'
        file.write("\n" + last)
        file.close()

    

    def main(self):
        while True:
            try:
                self.value()
            except:
                print("invalid syntax ")
                print("idiot inter an integer")
                time.sleep(2)
                os.system("clear")
                continue

            if self.get <= self.goodsindex:
                self.add()

            elif self.get == self.goodsindex+1:
                if self.order == []:
                    print("you havent orderd anything yet")
                    time.sleep(3)

                elif sum(self.order) >= 800:
                    print("too many order")
                    self.order = []
                    self.order2 = []
                    time.sleep(3)

                else:
                    self.payment()
                    value = self.get2
                    if value.upper() == 'Y':
                        print("thanks")
                        self.recipe()
                        time.sleep(2)
                        self.order = []
                        self.order2 = []

                    elif value.upper() == 'N':
                        print("ok")
                        time.sleep(2)
                    else:
                        print("invalid")
                        time.sleep(2)

            elif self.get == self.goodsindex+2:
                os.system("clear")
                while True:
                    self.calculate()
                    try:
                        if self.choose > 0:
                            self.order.pop(self.choose-1)
                            self.order2.pop(self.choose-1)
                        elif self.choose == 0:
                            break
                    except:
                        print("inviled")
                    count3 = 0
                    time.sleep(2)
                    os.system("clear")

            elif self.get == self.goodsindex+3:
                print("thanks ")
                time.sleep(2)

                break
            

            else:
                print("invalid")
                time.sleep(5)
            os.system("clear")



if __name__=="__main__":
    good()
    co = cofee()
    co.main()
