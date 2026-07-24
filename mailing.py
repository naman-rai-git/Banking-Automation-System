import gmail

email=""  #Enter your gmail id
pwd=""    #Enter your app password

def openacn_mail(to,text):
    con=gmail.GMail(email,pwd)
    msg=gmail.Message(to=to,subject="Account Opened in ABC Bank",text=text)
    con.send(msg)


def closeacn_mail(to,text):
    con=gmail.GMail(email,pwd)
    msg=gmail.Message(to=to,subject="OTP to Close Account in ABC Bank",text=text)
    con.send(msg)

def forgot_mail(to,text):
    con=gmail.GMail(email,pwd)
    msg=gmail.Message(to=to,subject="OTP to Recover Password in ABC Bank",text=text)
    con.send(msg)
