from tkinter import Tk,Label,Frame,Button,Entry,simpledialog,messagebox
from tkinter.ttk import Combobox
import tkinter as tk
import urllib.parse
import time
import webbrowser
import generator
import tables
import sqlite3
tables.create_tables()
from PIL import Image,ImageTk
import mailing

def update_time():
    datetime=time.strftime("📅 %d-%b-%Y 🕒 %r")
    dt_lbl.configure(text=datetime)
    dt_lbl.after(1000,update_time)


def customer_screen(uacn):
    frm=Frame(root)
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.7)
    frm.configure(bg="pink",highlightbackground="black",highlightthickness=2)


    def logout():
        frm.destroy()
        main_screen()

    def show():
        ifrm=Frame(frm)
        ifrm.place(relx=.25,rely=.2,relwidth=.675,relheight=.6)
        ifrm.configure(bg="white",highlightbackground="black",highlightthickness=2)

        new_lbl=Label(ifrm,text="This is Show Details Screen",font=('Arial',20,'bold'),bg="White",fg='Purple')
        new_lbl.pack()

        conobj=sqlite3.connect(database="bank.sqlite")
        curobj=conobj.cursor()
        query="select * from accounts where acn=?"
        curobj.execute(query,(uacn,))
        tup=curobj.fetchone()
        conobj.close()

        info_lbl=Label(ifrm,text=(f"""     Account No : {tup[0]}                       

     Account Opened Date : {tup[7]}   

         Mobile No : {tup[2]}                       

         Aadhar No : {tup[3]}                       

   Account Balance : {tup[4]}                                 
"""),
                              font=('Arial',15,'bold'),bg="white",fg='black')
        info_lbl.place(relx=.3,rely=.15)

    
    def edit():

        def reset():
            name_entry.delete(0,'end')
            email_entry.delete(0,'end')
            mob_entry.delete(0,'end')
            pass_entry.delete(0,'end')

            name_entry.focus()

        def update():
            if name_entry.get()=="" or email_entry.get()=="" or mob_entry.get()=="" or pass_entry.get()=="":
                messagebox.showerror("Update","Please fill all the details")
            else:
                name=name_entry.get()
                email=email_entry.get()
                mob=mob_entry.get()
                pwd=pass_entry.get()


                conobj=sqlite3.connect(database="bank.sqlite")
                curobj=conobj.cursor()
                query="update accounts set name=?,email=?,mob=?,pass=? where acn=?"
                curobj.execute(query,(name,email,mob,pwd,uacn))
                conobj.commit()
                conobj.close()

                messagebox.showinfo("Update","Details Updated")


        ifrm=Frame(frm)
        ifrm.place(relx=.25,rely=.2,relwidth=.675,relheight=.6)
        ifrm.configure(bg="white",highlightbackground="black",highlightthickness=2)

        new_lbl=Label(ifrm,text="This is Edit Details Screen",font=('Arial',20,'bold'),bg="White",fg='Purple')
        new_lbl.pack()

        
        name_lbl=Label(ifrm,text="Name",font=('Arial',15,'bold'),bg="white") 
        name_lbl.place(relx=.13,rely=.12)

        name_entry=Entry(ifrm,font=('Arial',20),bd=5)
        name_entry.place(relx=.13,rely=.19)


        email_lbl=Label(ifrm,text="Email ID",font=('Arial',15,'bold'),bg="white") 
        email_lbl.place(relx=.58,rely=.12)

        email_entry=Entry(ifrm,font=('Arial',20),bd=5)
        email_entry.place(relx=.58,rely=.19)

        
        mob_lbl=Label(ifrm,text="Mobile No.",font=('Arial',15,'bold'),bg="white") 
        mob_lbl.place(relx=.13,rely=.35)

        mob_entry=Entry(ifrm,font=('Arial',20),bd=5)
        mob_entry.place(relx=.13,rely=.42)
     

        pass_lbl=Label(ifrm,text="Password",font=('Arial',15,'bold'),bg="white") 
        pass_lbl.place(relx=.58,rely=.35)

        pass_entry=Entry(ifrm,font=('Arial',20),bd=5)
        pass_entry.place(relx=.58,rely=.42)
        
        update_btn_lbl=Button(frm,text="Update & Save",font=('Arial',20,'bold'),bd=5,bg='purple',fg='white',command=update)
        update_btn_lbl.place(relx=.395,rely=.63)

        conobj=sqlite3.connect(database="bank.sqlite")
        curobj=conobj.cursor()
        query="select name,email,mob,pass from accounts where acn=?"
        curobj.execute(query,(uacn,))
        tup=curobj.fetchone()
        conobj.close()

        name_entry.insert(0,tup[0])
        email_entry.insert(0,tup[1])
        mob_entry.insert(0,tup[2])
        pass_entry.insert(0,tup[3])

        reset_btn_lbl=Button(frm,text="Reset",font=('Arial',20,'bold'),bd=5,bg='orange',fg='white',command=reset)
        reset_btn_lbl.place(relx=.641,rely=.63)


    def deposit():
        ifrm=Frame(frm)
        ifrm.place(relx=.25,rely=.2,relwidth=.675,relheight=.6)
        ifrm.configure(bg="white",highlightbackground="black",highlightthickness=2)

        new_lbl=Label(ifrm,text="This is Deposit Screen",font=('Arial',20,'bold'),bg="White",fg='Purple')
        new_lbl.pack()

        uamt=simpledialog.askfloat("Deposit","Amount")
        if uamt==None:
            return

        conobj=sqlite3.connect(database="bank.sqlite")
        curobj=conobj.cursor()
        query="update accounts set bal=bal+? where acn=?"
        curobj.execute(query,(uamt,uacn))
        conobj.commit()
        conobj.close()
        messagebox.showinfo("Deposit",f"{uamt} Rs. Deposited")


    def withdraw():
        ifrm=Frame(frm)
        ifrm.place(relx=.25,rely=.2,relwidth=.675,relheight=.6)
        ifrm.configure(bg="white",highlightbackground="black",highlightthickness=2)

        new_lbl=Label(ifrm,text="This is Withdraw Screen",font=('Arial',20,'bold'),bg="White",fg='Purple')
        new_lbl.pack()

        uamt=simpledialog.askfloat("Withdraw","Amount")
        if uamt==None:
            return

        conobj=sqlite3.connect(database="bank.sqlite")
        curobj=conobj.cursor()
        query="select bal from accounts where acn=?"
        curobj.execute(query,(uacn,))
        bal=curobj.fetchone()[0]
        conobj.close()

        if bal>=uamt:
            conobj=sqlite3.connect(database="bank.sqlite")
            curobj=conobj.cursor()
            query="update accounts set bal=bal-? where acn=?"
            curobj.execute(query,(uamt,uacn))
            conobj.commit()
            conobj.close()
            messagebox.showinfo("Withdraw",f"{uamt} Rs. Withdrawn")
        else:
            messagebox.showerror("Withdraw","Insufficient Balance")




    def transfer():
        ifrm=Frame(frm)
        ifrm.place(relx=.25,rely=.2,relwidth=.675,relheight=.6)
        ifrm.configure(bg="white",highlightbackground="black",highlightthickness=2)

        new_lbl=Label(ifrm,text="This is Transfer Screen",font=('Arial',20,'bold'),bg="White",fg='Purple')
        new_lbl.pack()

        toacn=simpledialog.askinteger("Transfer","To Account")
        if toacn==None:
            return

        conobj=sqlite3.connect(database="bank.sqlite")
        curobj=conobj.cursor()
        query="select * from accounts where acn=?"
        curobj.execute(query,(toacn,))
        tup=curobj.fetchone()
        conobj.close()

        if tup!=None:
            uamt=simpledialog.askfloat("Transfer","Amount")
            if uamt==None:
                return

            conobj=sqlite3.connect(database="bank.sqlite")
            curobj=conobj.cursor()
            query="select bal from accounts where acn=?"
            curobj.execute(query,(uacn,))
            bal=curobj.fetchone()[0]
            conobj.close()

            if bal>=uamt:
                conobj=sqlite3.connect(database="bank.sqlite")
                curobj=conobj.cursor()
                query1="update accounts set bal=bal-? where acn=?"
                query2="update accounts set bal=bal+? where acn=?"

                curobj.execute(query1,(uamt,uacn))
                curobj.execute(query2,(uamt,toacn))

                conobj.commit()
                conobj.close()

                messagebox.showinfo("Transfer",f"{uamt} Rs. Transferred to Account No : {toacn}")
            else:
                messagebox.showerror("Transfer","Insufficient Balance")

        else:
            messagebox.showerror("Transfer","Invalid to Account No")


    conobj=sqlite3.connect(database="bank.sqlite")
    curobj=conobj.cursor()
    query="select name from accounts where acn=?"
    curobj.execute(query,(uacn,))
    name=curobj.fetchone()[0]
    conobj.close()

    
    wel_lbl=Label(frm,text=f"Welcome {name}",font=('Arial',25,'bold','underline'),bg="pink",fg='Black')
    wel_lbl.pack(side='top')

    log_btn_lbl=Button(frm,text="Logout",font=('Arial',17,'bold'),bd=5,bg='red',fg='white',command=logout)
    log_btn_lbl.place(relx=.925,rely=.01)

    show_btn_lbl=Button(frm,text="Show Details",font=('Arial',20,'bold'),bd=5,bg='orange',fg='white',width=15,command=show)
    show_btn_lbl.place(relx=.02,rely=.07)
    
    edit_btn_lbl=Button(frm,text="Edit Details",font=('Arial',20,'bold'),bd=5,bg='purple',fg='white',width=15,command=edit)
    edit_btn_lbl.place(relx=.02,rely=.265)

    deposit_btn_lbl=Button(frm,text="Deposit",font=('Arial',20,'bold'),bd=5,bg='green',fg='white',width=15,command=deposit)
    deposit_btn_lbl.place(relx=.02,rely=.465)
    
    withdraw_btn_lbl=Button(frm,text="Withdraw",font=('Arial',20,'bold'),bd=5,bg='red',fg='white',width=15,command=withdraw)
    withdraw_btn_lbl.place(relx=.02,rely=.665)

    transfer_btn_lbl=Button(frm,text="Transfer",font=('Arial',20,'bold'),bd=5,bg='red',fg='white',width=15,command=transfer)
    transfer_btn_lbl.place(relx=.02,rely=.865)


def admin_login():
        
    frm=Frame(root)
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.7)
    frm.configure(bg="pink",highlightbackground="black",highlightthickness=2)

    def logout():
        frm.destroy()
        main_screen()

    wel_lbl=Label(frm,text="Welcome Admin",font=('Arial',25,'bold','underline'),bg="pink",fg='Black')
    wel_lbl.pack(side='top')

    log_btn_lbl=Button(frm,text="Logout",font=('Arial',17,'bold'),bd=5,bg='red',fg='white',command=logout)
    log_btn_lbl.pack(side="bottom",pady=5)

    def new():

        def reset():
            name_entry.delete(0,'end')
            email_entry.delete(0,'end')
            mob_entry.delete(0,'end')
            adhar_entry.delete(0,'end')

            name_entry.focus()

        ifrm=Frame(frm)
        ifrm.place(relx=.1,rely=.25,relwidth=.795,relheight=.6)
        ifrm.configure(bg="white",highlightbackground="black",highlightthickness=2)

        def open_acn():
            name=name_entry.get()
            mob=mob_entry.get()
            adhar=adhar_entry.get()
            bal=0
            email=email_entry.get()
            pwd=generator.password()
            opendate=time.strftime("%d-%b-%Y %r")
            if name=="" or mob=="" or adhar=="" or email=="":
                messagebox.showerror("Account Open","Please fill all the details")
                return


            conobj=sqlite3.connect(database="bank.sqlite")
            curobj=conobj.cursor()
            query="insert into accounts values(null,?,?,?,?,?,?,?)"
            curobj.execute(query,(name,mob,adhar,bal,email,pwd,opendate))
            conobj.commit()
            conobj.close()

            conobj=sqlite3.connect(database="bank.sqlite")
            curobj=conobj.cursor()
            query="select max(acn) from accounts"
            curobj.execute(query)
            acn=curobj.fetchone()[0]
            curobj.close



            text=f"""Welcome {name},
We have succesfully openned your account in ABC Bank
This is your Credentials
ACN={acn}
Pass={pwd}
"""
            mailing.openacn_mail(email,text)
            messagebox.showinfo("Account Open","We have opened your account and mailed credentials")

            


        title_lbl=Label(ifrm,text="This is New Account Screen",font=('Arial',20,'bold'),bg="White",fg='Purple')
        title_lbl.pack()            
        
        name_lbl=Label(ifrm,text="Name",font=('Arial',15,'bold'),bg="white") 
        name_lbl.place(relx=.15,rely=.12)

        name_entry=Entry(ifrm,font=('Arial',20),bd=5)
        name_entry.place(relx=.15,rely=.19)
        name_entry.focus()


        email_lbl=Label(ifrm,text="Email ID",font=('Arial',15,'bold'),bg="white") 
        email_lbl.place(relx=.58,rely=.12)

        email_entry=Entry(ifrm,font=('Arial',20),bd=5)
        email_entry.place(relx=.58,rely=.19)
 

        mob_lbl=Label(ifrm,text="Mobile No.",font=('Arial',15,'bold'),bg="white") 
        mob_lbl.place(relx=.15,rely=.35)

        mob_entry=Entry(ifrm,font=('Arial',20),bd=5)
        mob_entry.place(relx=.15,rely=.42)


        adhar_lbl=Label(ifrm,text="Aadhar No.",font=('Arial',15,'bold'),bg="white") 
        adhar_lbl.place(relx=.58,rely=.35)

        adhar_entry=Entry(ifrm,font=('Arial',20),bd=5)
        adhar_entry.place(relx=.58,rely=.42)


        open_btn_lbl=Button(frm,text="Open Account",font=('Arial',20,'bold'),bd=5,bg='green',fg='white',command=open_acn)
        open_btn_lbl.place(relx=.32,rely=.63)

        reset_btn_lbl=Button(frm,text="Reset",font=('Arial',20,'bold'),bd=5,bg='orange',fg='white',command=reset) #Syntax to cap Column
        reset_btn_lbl.place(relx=.59,rely=.63)


    def view():
        ifrm=Frame(frm)
        ifrm.place(relx=.1,rely=.25,relwidth=.795,relheight=.6)
        ifrm.configure(bg="white",highlightbackground="black",highlightthickness=2)

        view_lbl=Label(ifrm,text="This is View Account Screen",font=('Arial',20,'bold'),bg="White",fg='Purple')
        view_lbl.pack()

        uacn_view=simpledialog.askinteger("View Account",'Enter Account No')
        if uacn_view==None:
            return

        conobj=sqlite3.connect(database="bank.sqlite")
        curobj=conobj.cursor()
        query="select * from accounts where acn=?"
        curobj.execute(query,(uacn_view,))
        tup=curobj.fetchone()
        curobj.close
        if tup!=None:
            details_lbl=Label(ifrm,text=(f"""     Account No : {tup[0]}                       
                   Name : {tup[1]}                     
         Mobile No : {tup[2]}                       
         Aadhar No : {tup[3]}                       
 Account Balance : {tup[4]}                        
                         Email ID : {tup[5]}
                       pwd : {tup[6]}                 
     Account Opened Date : {tup[7]}   
"""),
                              font=('Arial',15,'bold'),bg="white",fg='black')
            details_lbl.place(relx=.3,rely=.15)

        else:
            messagebox.showerror("Account Details","Account does not exist")



    def close():
        ifrm=Frame(frm)
        ifrm.place(relx=.1,rely=.25,relwidth=.795,relheight=.6)
        ifrm.configure(bg="white",highlightbackground="black",highlightthickness=2)

        close_lbl=Label(ifrm,text="This is Close Account Screen",font=('Arial',20,'bold'),bg="white",fg='Purple')
        close_lbl.pack()

        uacn_close=simpledialog.askinteger("Close Account",'Enter Account No')        
        if uacn_close==None:
            return

        conobj=sqlite3.connect(database="bank.sqlite")
        curobj=conobj.cursor()
        query="select name,email from accounts where acn=?"
        curobj.execute(query,(uacn_close,))
        tup=curobj.fetchone()
        curobj.close
        if tup!=None:
            otp=generator.closeotp() 
            text=f"Hello {tup[0]}\nOTP to close your account\nOTP : {otp}"
            mailing.closeacn_mail(tup[1],text)
            messagebox.showinfo("Close",'We have sent otp to close account')
            uotp=simpledialog.askinteger("Close OTP","OTP")
            if uotp==otp:
                conobj=sqlite3.connect(database="bank.sqlite")
                curobj=conobj.cursor()
                query="delete from accounts where acn=?"
                curobj.execute(query,(uacn_close,))
                conobj.commit()
                conobj.close()
                messagebox.showinfo("Close","Account Closed")
            else:
                messagebox.showerror("Close Account","Invalid OTP")
        else:
            messagebox.showerror("Close Account","Account does not exist")


    newacn_btn_lbl=Button(frm,text="New Account",font=('Arial',20,'bold'),width=12,bd=5,bg='Green',fg='White',command=new)
    newacn_btn_lbl.place(relx=.1,rely=.1)

    viewacn_btn_lbl=Button(frm,text="View Account",font=('Arial',20,'bold'),width=12,bd=5,bg='Blue',fg='White',command=view)
    viewacn_btn_lbl.place(relx=.425,rely=.1)

    closeacn_btn_lbl=Button(frm,text="Close Account",font=('Arial',20,'bold'),width=12,bd=5,bg='Red',fg='White',command=close)
    closeacn_btn_lbl.place(relx=.75,rely=.1)



def forgot_screen():
    frm=Frame(root)
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.7)
    frm.configure(bg="pink",highlightbackground="black",highlightthickness=2)

    def back():
        frm.destroy()
        main_screen()

    def reset():
        acn_entry.delete(0,'end')
        email_entry.delete(0,'end')
        
        acn_entry.focus()

    def send_forgot_otp():
        acn=acn_entry.get()
        email=email_entry.get()
        if len(acn)==0:
            messagebox.showerror("Forgot Password",'Please Enter Account No')
            acn_entry.focus()
            return

        if len(email)==0:
            messagebox.showerror("Forgot Password",'Please Enter Email ID')
            email_entry.focus()
            return

        conobj=sqlite3.connect(database="bank.sqlite")
        curobj=conobj.cursor()
        query="select name,pass from accounts where acn=? and email=?"
        curobj.execute(query,(acn,email))
        tup=curobj.fetchone()
        conobj.close()

        if tup!=None:
            otp=generator.forgototp()
            text=f"Hello {tup[0]}\nOTP to recover your password\nOTP : {otp}"
            mailing.forgot_mail(email,text)
            messagebox.showinfo("Forgot Password",'We have sent otp to your registered email ID')
            attempts=1
            while attempts<=3:
                attempts+=1
                count=4-attempts
                uotp=simpledialog.askinteger("Forgot OTP","OTP")
                if uotp==otp:
                    messagebox.showinfo("Forgot Password",f"Your Password is : {tup[1]}")
                    break
                else:
                    messagebox.showerror("Forgot Password",f"Invalid OTP try again {count} attempts left")
        else:
            messagebox.showerror("Forgot Password","Invalid Account No or Email ID")

    back_btn_lbl=Button(frm,text="Back",font=('Arial',20,'bold'),width=5,bd=6,command=back) #Syntax to cap Column
    back_btn_lbl.place(relx=0,rely=0)

    acn_lbl=Label(frm,text="Account No :",font=('Arial',20,'bold'),bg="pink") #Syntax to ACN Column
    acn_lbl.place(relx=.27,rely=.2)

    acn_entry=Entry(frm,font=('Arial',20),bd=3,width=21)
    acn_entry.place(relx=.4,rely=.2)
    acn_entry.focus()


    email_lbl=Label(frm,text="Email ID :",font=('Arial',20,'bold'),bg="pink") #Syntax to ACN Column
    email_lbl.place(relx=.29,rely=.3)
 
    email_entry=Entry(frm,font=('Arial',20),bd=3,width=21)
    email_entry.place(relx=.4,rely=.3)


    otp_btn_lbl=Button(frm,text="Send OTP",font=('Arial',20,'bold'),width=8,bd=5,bg='green',fg='white',command=send_forgot_otp) 
    otp_btn_lbl.place(relx=.4,rely=.4)

    reset_btn_lbl=Button(frm,text="Reset",font=('Arial',20,'bold'),bd=5,bg='orange',fg='white',command=reset) 
    reset_btn_lbl.place(relx=.545,rely=.4)
    

def main_screen():


    def refresh_cap():
        global gen_cap
        gen_cap=generator.captcha()
        cap_lbl.configure(text=gen_cap)

    def forgot():
        frm.destroy()
        forgot_screen()

    def login():
        utype=user_combo.get()
        uacn=acn_entry.get()
        upass=pass_entry.get()
        ucap=cap_entry.get()

        if len(uacn)==0:
            messagebox.showerror("Login",'Please Enter Account No')
            acn_entry.focus()
            return
        if len(upass)==0:
            messagebox.showerror("Login",'Please Enter Password')
            pass_entry.focus()
            return
        if len(ucap)==0:
            messagebox.showerror("Login",'Please Enter Captcha')
            cap_entry.focus()
            return


        global gen_cap
        gen_cap=gen_cap.replace(" ","")
        if ucap!=gen_cap:
            messagebox.showerror("Login",'Invalid Captcha')
            refresh_cap()
            cap_entry.delete(0,'end')
            cap_entry.focus()
            return
        
        if utype=="Admin":
            if uacn=="0" and upass=="admin":
                frm.destroy()
                admin_login()
            else:
                messagebox.showerror("Login",'Invalid Credentials')
        elif utype=="Customer":
            conobj=sqlite3.connect(database="bank.sqlite")
            curobj=conobj.cursor()
            query="select * from accounts where acn=? and pass=?"
            curobj.execute(query,(uacn,upass))
            tup=curobj.fetchone()
            curobj.close()
            if tup!=None:
                frm.destroy()
                customer_screen(uacn)
            else:
                messagebox.showerror("Login",'Invalid Credentials')
        else:
            messagebox.showerror("Login",'Please Select User Type')

    def reset():
        user_combo.current(0)
        acn_entry.delete(0,'end')
        pass_entry.delete(0,'end')
        cap_entry.delete(0,'end')

        user_combo.focus()


    frm=Frame(root)
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.7)
    frm.configure(bg="pink",highlightbackground="black",highlightthickness=2)


    user_lbl=Label(frm,text="User :",font=('Arial',20,'bold'),bg="pink")  #Syntax to select user column
    user_lbl.place(relx=.33,rely=.1)

    user_combo=Combobox(frm,values=["    ---- Select User ----","Admin","Customer"],
                        state='readonly',font=('Arial',20,'bold'))   #Syntax to select user column dropdown box
    user_combo.place(relx=.4,rely=.1)
    user_combo.current(0)
    user_combo.focus()
    
    acn_lbl=Label(frm,text="Account No :",font=('Arial',20,'bold'),bg="pink") #Syntax to ACN Column
    acn_lbl.place(relx=.27,rely=.2)

    acn_entry=Entry(frm,font=('Arial',20),bd=3,width=21)
    acn_entry.place(relx=.4,rely=.2)


    pass_lbl=Label(frm,text="Password :",font=('Arial',20,'bold'),bg="pink") #Syntax to Pass Column
    pass_lbl.place(relx=.286,rely=.3)

    pass_entry=Entry(frm,font=('Arial',20),bd=3,width=21,show="*")
    pass_entry.place(relx=.4,rely=.3)

    capt_lbl=Label(frm,text="Captcha :",font=('Arial',20),bg="pink") #Syntax to Pass Column
    capt_lbl.place(relx=.3,rely=.4)

    global gen_cap
    gen_cap=generator.captcha()
    cap_lbl=Label(frm,text=gen_cap,font=('Comic Sans MS',20,'bold'),width=15) #Syntax to cap Column
    cap_lbl.place(relx=.4,rely=.4)

    cap_entry=Entry(frm,font=('Arial',20),bd=3,width=21)
    cap_entry.place(relx=.4,rely=.5)


    cap_btn_lbl=Button(frm,text="🔄",font=20,command=refresh_cap) #Syntax to cap Column
    cap_btn_lbl.place(relx=.585,rely=.404)

    refresh_lbl=Label(frm,text="Click here to refresh\nthe captcha code",font=('Calibri',13),bg="pink") #Syntax to cap Column
    refresh_lbl.place(relx=.615,rely=.4)

    login_btn_lbl=Button(frm,text="Login",font=('Arial',20,'bold'),width=8,bd=5,command=login) #Syntax to cap Column
    login_btn_lbl.place(relx=.4,rely=.63)

    reset_btn_lbl=Button(frm,text="Reset",font=('Arial',20,'bold'),width=8,bd=5,command=reset) #Syntax to cap Column
    reset_btn_lbl.place(relx=.515,rely=.63)

    forgot_btn_lbl=Button(frm,text="Forgot Password",font=('Arial',20,'bold'),width=18,bd=6,command=forgot) #Syntax to cap Column
    forgot_btn_lbl.place(relx=.4,rely=.77)



def open_linkedin(event):
    webbrowser.open_new_tab("https://www.linkedin.com/in/naman--rai")

def open_gmail(event):
    email = "naman.rai.31586@gmail.com"
    gmail_url = f"https://mail.google.com/mail/?view=cm&fs=1&to={email}"
    webbrowser.open_new_tab(gmail_url)

root=Tk()
root.state("zoomed")
root.configure(bg="powder blue")


title_lbl=Label(root,text="Bank Automation System",font=('Arial',50,'bold','underline'),bg="powderblue")
title_lbl.pack()

datetime=time.strftime("%d-%b-%Y %r")
dt_lbl=Label(root,text=datetime,font=('Arial',20,'bold'),bg="powderblue",fg='blue')
dt_lbl.pack()
update_time()

img = Image.open("logo.jpg").resize((170, 120))
tkimg=ImageTk.PhotoImage(img,master=root)

logo_lbl=Label(root,image=tkimg)
logo_lbl.place(relx=0,rely=0)

linkedin_label=Label(root,text="🔗:www.linkedin.com/in/naman--rai",fg="blue",cursor="hand2",bg='powder blue',
                     font=("arial", 20,"underline"))
linkedin_label.pack(side="bottom",pady=5)
linkedin_label.bind("<Button-1>", open_linkedin)

email_label=Label(root,text= "📧:naman.rai.31586@gmail.com",fg="blue",cursor="hand2",bg='powder blue',
                  font=("arial", 20,"underline"))
email_label.pack(side="bottom")
email_label.bind("<Button-1>", open_gmail)

footer_lbl=Label(root,text="👨‍💼:Naman Rai",font=('Arial',20,"underline"),bg="powderblue")
footer_lbl.pack(side="bottom")



main_screen()
root.mainloop()