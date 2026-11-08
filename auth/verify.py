import sqlite3 as sql

class main:
    def __init__(self):
        self.connected=sql.connect("data.db")
        self.curser= sql.Cursor(self.connected)

        self.curser.execute(
            """create table if not exists users(
                id INTEGER PRIMERY KEY
                AUTOINCREMENT,
                username text,
                password text,
                status text
            )""")
        self.connected.commit()

    def faaa(self):
        self.curser.execute('''
        insert into users(username,password,status)
        values(?,?,?)
            ''',("ahura","12345","10"))
        self.connected.commit()


obj=main()
obj.faaa()