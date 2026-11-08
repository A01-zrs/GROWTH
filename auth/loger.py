class log:
    def __init__(self):
        pass
    def status(self,code):
        with open("status.txt","w") as file:
            file.write(str(code))


        