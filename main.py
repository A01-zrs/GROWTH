import os
import time

orders = {
    "coffee": 32,
    "chai ": 11,
    "late": 73,
    "americano": 127,
    "drink of day": 199
}


class cofee:
    def __init__(self):
        self.order = []
        self.order2 = []
        self.get = None
        while True:
            print("___menu___:")
            count2 = 0
            for i, e in zip(orders, orders.values()):
                count2 += 1
                print(f'{count2}_{i} :{e}')
            count2 = 0
            print('6 pay')

            print("7_checklist")

            print("8_exit")

            print('_'*18)
            try :
                get = int(input("your order"))
            except:
                print("invalid syntax ")
                print("idiot inter an integer")
                time.sleep(2)
                os.system("cls")
                continue
            if get in [1, 2, 3, 4, 5]:
                self.order.append(list(orders.values())[get - 1])
                self.order2.append(list(orders.keys())[get - 1])
                print('ok now it is in your shoping list')
                time.sleep(2)

            elif get == 6:
                if self.order == []:
                    print("you havent orderd anything yet")
                    time.sleep(3)
                elif sum(self.order) >= 800:
                    print("too many order")
                    self.order = []
                    self.order2 = []
                    time.sleep(3)
                else:
                    count = 0
                    for i in self.order2:
                        count += 1
                        print(f'{count}.___{i}')
                    print(sum(self.order))
                    get2 = str(
                        input("your debt do you want to pay it now?(y/n)"))
                    if get2.upper() == 'Y':
                        print("thanks")
                        time.sleep(2)
                        self.order = []
                        self.order2 = []
                    elif get2.upper() == 'N':
                        print("ok")
                        time.sleep(2)
                    else:
                        print("invalid")
                        time.sleep(2)

            elif get == 7:
                os.system("cls")
                while True:
                    print("0_Back")
                    count3 = 0
                    for i in self.order2:
                        count3 += 1
                        print(f'{count3}.___{i}')
                    print(f'total {sum(self.order)}')
                    choose = int(input("choose:"))
                    try:
                        if choose > 0:
                            self.order.pop(choose-1)
                            self.order2.pop(choose-1)
                        elif choose == 0:
                            break
                    except:
                        print("inviled")
                    count3 = 0
                    time.sleep(2)
                    os.system("cls")

            elif get == 8:
                print("thanks")
                time.sleep(2)
                break

            else:
                print("invalid")
                time.sleep(5)
            os.system("cls")


cofee()
