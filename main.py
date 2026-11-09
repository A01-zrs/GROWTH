import user.local_user
import auth.log
import auth.loger
import auth.verify
import admin.admin_product_MNG
import admin.admin_user_MNG


class luanch:
    def __init__(self ):
        obj=auth.log.happy()
        obj.log()
        with open("status.txt","r") as file:
            status=int(file.read())
        print(status)
        if status==11:
            pass
        elif status==502:
            user.local_user.display().main()
        elif status==501:
            admin.admin_product_MNG.display().main()
            

        auth.loger.log().status(11)
        #now you have to make it choose the access



luanch()
