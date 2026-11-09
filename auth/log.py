from tkinter import *
from .verify import main
from .triger import backend
from time import *
from sqlite3 import *


                




class cn_cp:
    def __init__(self , window,login):
        self.window=window
        self.back_login=login
        self.show_change_menu()



    def clear_root(self):
        for widget in self.window.winfo_children():
            widget.destroy()

    def check(self, witch, on):
        if on.get():
            witch.config(show="")
        else:
            witch.config(show="*")


    def back_to(self):
        self.clear_root()
        self.back_login()

    def CP(self):
        self.clear_root()
        self.showerror_Cp=Label(self.window,text="")
        self.showerror_Cp.pack()
        #idw
        labeluseless=Label(self.window,text="Change Password")
        labeluseless.pack()
        #frame
        frame=Frame(self.window)
        frame.pack()
        #username
        self.CPusername = Entry(frame)
        self.CPusername.insert(0, "Username")
        self.CPusername.bind(
            "<FocusIn>",
            lambda e: self.CPusername.delete(0, END)
        )
        self.CPusername.grid(row=0, column=0)
        #current password
        self.currentpass = Entry(
            frame,
            show="*"
        )
        self.currentpass.insert(0, "Password")
        self.currentpass.bind(
            "<FocusIn>",
            lambda e: self.currentpass.delete(0, END)
        )
        self.currentpass.grid(
            row=1,
            column=0,
            pady=5
        )
        #new passworld
        self.C_pass = Entry(
            frame,
            show="*"
        )
        self.C_pass.insert(0, "Password")
        self.C_pass.bind(
            "<FocusIn>",
            lambda e: self.C_pass.delete(0, END)
        )
        self.C_pass.grid(
            row=2,
            column=0,
            pady=5
        )
        #confirmed password
        self.confirm_pass = Entry(
            frame,
            show="*"
        )
        self.confirm_pass.insert(0, "Password")
        self.confirm_pass.bind(
            "<FocusIn>",
            lambda e: self.confirm_pass.delete(0, END)
        )
        self.confirm_pass.grid(
            row=3,
            column=0,
            pady=5
        )
        #checkbuttons
        self.name_var = BooleanVar()

        Checkbutton(
            frame,
            text="Show",
            variable=self.name_var,
            command=lambda: self.check(
                self.currentpass,
                self.name_var
            )
        ).grid(
            row=1,
            column=1
        )
        self.name2_var = BooleanVar()

        Checkbutton(
            frame,
            text="Show",
            variable=self.name2_var,
            command=lambda: self.check(
                self.C_pass,
                self.name2_var
            )
        ).grid(
            row=2,
            column=1
        )
        self.name3_var = BooleanVar()

        Checkbutton(
            frame,
            text="Show",
            variable=self.name3_var,
            command=lambda: self.check(
                self.confirm_pass,
                self.name3_var
            )
        ).grid(
            row=3,
            column=1
        )
        #submit
        self.submit_CP=Button(self.window,
                              text="submit",
                              command=lambda :backend(self.window).change_pass(
                                  username=self.CPusername.get(),
                                  password=self.currentpass.get(),
                                  newpassword=self.C_pass.get(),
                                  con_newpassword=self.confirm_pass.get(),
                                  label=self.showerror_Cp,
                                  rturn=self.back_login))
        self.submit_CP.pack()
        Button(
            self.window,
            text="Back to login",
            command=self.back_login
            ).pack()

    def CN(self):
        self.clear_root()
        #idw
        self.showerror_CN=Label(self.window,text="")
        self.showerror_CN.pack()
        #label
        labeluseless=Label(self.window,text="Change name")
        labeluseless.pack()
        #frame
        frame=Frame(self.window)
        frame.pack()
        #usename change
        self.username_CN = Entry(frame)
        self.username_CN.insert(0, "Username")
        self.username_CN.bind(
            "<FocusIn>",
            lambda e: self.username_CN.delete(0, END)
        )
        
        self.username_CN.grid(row=0, column=0)
        #current password
        self.currentpass_CN = Entry(
            frame,
            show="*"
        )
        self.currentpass_CN.insert(0, "Password")
        self.currentpass_CN.bind(
            "<FocusIn>",
            lambda e: self.currentpass_CN.delete(0, END)
        )
        self.currentpass_CN.grid(
            row=1,
            column=0,
            pady=5
        )
        #new password
        self.newusername = Entry(frame)
        self.newusername.insert(0, "newUsername")
        self.newusername.bind(
            "<FocusIn>",
            lambda e: self.newusername.delete(0, END)
        )
        self.newusername.grid(
            row=2,
            column=0,
            pady=5
        )
        #checkButtons
        self.name_var = BooleanVar()

        Checkbutton(
            frame,
            text="Show",
            variable=self.name_var,
            command=lambda: self.check(
                self.currentpass_CN,
                self.name_var
            )
        ).grid(
            row=1,
            column=1
        )
        #submit
        self.submit_CN=Button(self.window,text="submit",
                              command=lambda: backend(self.window).change_name(
            username=self.username_CN.get() ,
            password=self.currentpass_CN.get(),
            newusername=self.newusername.get(),label=self.showerror_CN,rturn=self.back_login
        ))
        self.submit_CN.pack()
        Button(
            self.window,
            text="Back to login",
            command=self.back_login
            ).pack()

    def show_change_menu(self):
        changename=Button(self.window,text="ChangeName",command=self.CN)
        changename.pack(pady=20)
        changename=Button(self.window,text="ChangePassworld",command=self.CP)
        changename.pack(pady=20)
        changename=Button(
            self.window,
            text="back to login",
            command=self.back_to
            )
        changename.pack(pady=20)




class happy():
    def __init__(self):
        self.usern = "empty"
        self.userp = "empty"
        self.window = Tk()
        self.var = BooleanVar()
        self.var_sign = BooleanVar()
        self.var_sign2 = BooleanVar()


    def clear_root(self):
                for widget in self.window.winfo_children():
                    widget.destroy()

    def change(self):
        self.clear_root()

        self.change_page = cn_cp(
            self.window,
            self.log
        )

    def check(self, witch, on):
        if on.get():
            witch.config(show="")
        else:
            witch.config(show="*")

    def backtolog(self):
        self.clear_root()
        self.log()


    def sign_in(self):
        self.clear_root()

        self.label2 =Label(self.window ,text="")
        self.label2.pack()
        self.label1 = Label(self.window, text="SIGN IN")
        self.label1.pack()
        self.form_frame = Frame(self.window)
        self.form_frame.pack()
        self.sign_username = Entry(self.form_frame)
        self.sign_username.insert(0, "Username")
        self.sign_username.bind(
            "<FocusIn>",
            lambda e: self.sign_username.delete(0, END)
        )
        self.sign_username.grid(row=0, column=0)
        self.newpass = Entry(
            self.form_frame,
            show="*"
        )
        self.newpass.insert(0, "Password")
        self.newpass.bind(
            "<FocusIn>",
            lambda e: self.newpass.delete(0, END)
        )
        self.newpass.grid(
            row=1,
            column=0,
            pady=5
        )

        # Show password
        show_pass = Checkbutton(
            self.form_frame,
            variable=self.var_sign2,
            command=lambda: self.check(self.newpass, self.var_sign2)
        )
        show_pass.grid(
            row=1,
            column=1
        )
        self.verify_pass = Entry(
            self.form_frame,
            show="*"
        )
        self.verify_pass.insert(0, "Password")
        self.verify_pass.bind(
            "<FocusIn>",
            lambda e: self.verify_pass.delete(0, END)
        )
        self.verify_pass.grid(
            row=2,
            column=0,
            pady=5
        )

        # Show password
        show_pass = Checkbutton(
            self.form_frame,
            variable=self.var_sign,
            command=lambda: self.check(self.verify_pass, self.var_sign)
        )
        show_pass.grid(
            row=2,
            column=1
        )

        submit = Button(self.window, text="submit",
                        command=lambda:backend(self.window).sign_up(
                            self.sign_username.get(),
                            self.newpass.get()
                            ,self.verify_pass.get()
                            ,self.label2))
        submit.pack()

        back=Button(
            self.window,
            text="backto_login",
            command=self.backtolog
            )
        back.pack()




        self.window.mainloop()


    def log(self):
        """attention
        self.showerror is deign to get config from main.py
        in logic when u get an error it would also be shown on this part 
        """
        self.clear_root()
        self.showerror=Label(self.window,text="",fg="Red")
        self.showerror.pack()

        self.label = Label(
            self.window,
            text="LOG IN",
            font=("Arial", 20, "bold")
        )
        self.label.pack(pady=10)

        # Frame اصلی فرم
        form_frame = Frame(self.window)
        form_frame.pack()

        # Username
        self.username = Entry(form_frame)
        self.username.insert(0, "Username")
        self.username.bind(
            "<FocusIn>",
            lambda e: self.username.delete(0, END)
        )
        self.username.grid(
            row=0,
            column=0,
            pady=5
        )

        # Password
        self.pentry = Entry(
            form_frame,
            show="*"
        )
        self.pentry.insert(0, "Password")
        self.pentry.bind(
            "<FocusIn>",
            lambda e: self.pentry.delete(0, END)
        )
        self.pentry.grid(
            row=1,
            column=0,
            pady=5
        )

        # Show password
        show_pass = Checkbutton(
            form_frame,
            variable=self.var,
            command=lambda: self.check(self.pentry, self.var)
        )
        show_pass.grid(
            row=1,
            column=1
        )

        # Submit
        submit = Button(
            self.window,
            text="submit",
            activebackground="green",
            command=lambda :backend(self.window).log_verify(self.username.get(),self.pentry.get(),self.showerror)
        )
        submit.pack(pady=10)

        # Sign in
        sign_frame = Frame(self.window)
        sign_frame.pack()

        sign_in = Button(
            sign_frame,
            text="dont_have_account?",
            font=("Arial", 10, "underline"),
            fg="blue",
            activeforeground="black",
            bd=0,
            relief="flat",
            command=self.sign_in
        )
        sign_in.grid(
            row=0,
            column=0
        )

        sign_in = Button(
            sign_frame,
            text="cn/cp",
            font=("Arial", 10, "underline"),
            fg="blue",
            activeforeground="black",
            bd=0,
            relief="flat",
            command=self.change
        )
        sign_in.grid(
            row=0,
            column=1
        )

        self.window.mainloop()




if __name__=="__main__":
    h = happy()
    h.log()
