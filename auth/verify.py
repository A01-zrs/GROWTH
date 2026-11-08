import sqlite3 as sql

class main:
    def __init__(self):
        self.connected=sql.connect("data.db")
        self.curser= sql.Cursor(self.connected)

        self.curser.execute(
            """create table if not exists users(
            username text primary key,
            password TEXT,status text);""")
        self.connected.commit()



    def add(self ,username,passworld,password_check,status="normal"):
        if passworld==password_check:
            try:    
                self.curser.execute("""
                                    insert into users (username,password,status)
                                    values(?,?,?)
                                    """,(username,passworld,status))
                self.connected.commit()
                return 202
            except:
                return 204
        else:
            return 201
    def check(self,username,password):
        try:
            passw=self.curser.execute("select password from users where username =?",
                                      (username,)).fetchone()[0]
            if passw==password:
                return 101
            else:
                return 103
            
        except:
            return 102
    def cn(self ,username ,username_check,password):
        if self.check(username,password)==101:
            try:
                self.curser.execute("UPDATE users SET username=? WHERE username=?",
                                    (username_check,username))
                self.connected.commit()
                return 302
            except:     
                return 301
        else:
            return 102
    def cp(self,username,password,npassword,npassword_check):
        if npassword==npassword_check:
            if self.check(username=username,password=password):
                self.curser.execute("UPDATE users set password=? WHERE username=?"
                                    ,(npassword,username))
                self.connected.commit()
                return 402
            else:
                return 102
        else:
            return 401            

    def access(self,username,password):
        if self.check(username=username,password=password)==101:

            access_type=self.curser.execute(
                "select status from users where username=?",
                (username,)).fetchone()
            if access_type!="superuser":
                return 502
            elif access_type=="superuser":
                return 501
        else:
            return self.check(username=username,password=password)
    def end(self):
        self.connected.close()
    
print(main().access("ahura","12"))
