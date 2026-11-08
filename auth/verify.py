import sqlite3 as sql

class main:
    def __init__(self):
        self.connected=sql.connect("data.db")
        self.curser= sql.Cursor(self.connected)

        self.curser.execute(
            """create table if not exists users(
                id INTEGER PRIMERY KEY  ,
                username text,
                password text,
                status text
            )""")
        self.connected.commit()

    def id_check(self):
        self.curser.execute(
            """
            select coalesce(max(ID),0)+1 from users
            """)
        
        return self.curser.fetchone()[0]

    def add(self ,username,passworld,password_check,status="normal"):
        if passworld==password_check:
            self.curser.execute("""
                                insert into users (id,username,password,status)
                                values(?,?,?,?)
                                """,(self.id_check(),username,passworld,status))
            self.connected.commit()
    def end(self):
        self.connected.close()

obj=main()
obj.add("ahura","asd","asd")
obj.end()