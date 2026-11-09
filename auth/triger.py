from .verify import main
from .loger import log
class backend(main):
    def __init__(self,root):
        super().__init__()
        self.root=root
    def log_verify(self,username,password ,label):

        if self.check(username=username,password=password)==101:
            if self.access(username=username)==501:
                log().status(501)
                

                label.config(text="Login successful", fg="green")
                self.root.after(3000, self.root.destroy)

            elif self.access(username=username)==502:
                log().status(502)
                label.config(text="Login successful", fg="green")
                self.root.after(3000, self.root.destroy)
        else:

                label.config(text="access denied", fg="red")
                self.root.after(3000 ,lambda :label.config(text="") )
    
    def sign_up(self,username,password,password_r,label):
        sign_up_method=self.add(username,password,password_r)
        if sign_up_method==202:
            log().status(11)
            label.config(text="sign up successful", fg="green")
            self.root.after(3000, self.root.destroy) 

          

        elif sign_up_method== 204:
            label.config(text="user exist", fg="red")
            self.root.after(3000 ,lambda :label.config(text="") )
        elif sign_up_method==201:
                label.config(text="please enter password correctly", fg="red")
                self.root.after(3000 ,lambda :label.config(text="") )

    def change_name(self,username,newusername,password,label,rturn):

                        if self.cn(username=username,username_check=newusername,password=password)==302:
                            label.config(text="your name changed successfuly", fg="green")
                            self.root.after(3000, rturn())
                        elif self.cn(username=username,username_check=newusername,password=password)==301:
                            label.config(text="username taken", fg="red")
                            self.root.after(3000 ,lambda :label.config(text="") )
                        else:
                            label.config(text="user exist", fg="red")
                            self.root.after(3000 ,lambda :label.config(text="") )
                             

    def change_pass(self,username,password,newpassword,con_newpassword,label,rturn):
        if self.cp(username=username,
                   password=password,
                   npassword=newpassword,
                   npassword_check=con_newpassword)==402:
            label.config(text="your password changed successfuly", fg="green")
            self.root.after(3000, rturn())
        if self.cp(username=username,
                   password=password,
                   npassword=newpassword,
                   npassword_check=con_newpassword)==401:                
            label.config(text="password autorization failed", fg="red")
            self.root.after(3000 ,lambda :label.config(text="") )  
        else:
            label.config(text="user exist", fg="red")
            self.root.after(3000 ,lambda :label.config(text="") )
                                       
                             
                 
                             



                              

                    
                              
                            