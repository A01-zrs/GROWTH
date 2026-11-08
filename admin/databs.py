import sqlite3 as sql

connected = sql.connect("data.db")

curser = connected.cursor()
try:
    curser.execute("""
    
    CREATE TABLE IF NOT EXISTS user(
    id INT,
    firstname TEXT
    ) 
    """)

    curser.execute('''insert  into  user(id,firstname)values(?,?)
    ''',(1,'ahura'))



except:
    print(sep="\n",*list(f"{i}fuck u" for i in range(5)))




finally:
    connected.commit()
    curser.execute("select * from user")
    users=curser.fetchall()
    print(users)
    curser.execute('drop table user')
    connected.close()
