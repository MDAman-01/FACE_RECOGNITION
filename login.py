from pyclbr import Class
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import random
import mysql.connector
import time
import datetime
from main import face_recognition


def main():
    win = Tk()
    app = Login_Window(win)
    win.mainloop()
    
    
class Login_Window:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Login Window")
        
        img = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\nature.jpeg")
        img = img.resize((1530, 790), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(img)

        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, width=1530, height=790)
        
        
      # frame
        frame = Frame(self.root, bg="black")
        frame.place(x=610, y=170, width=340, height=450)

        img1 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\login2.jpeg")
        img1 = img1.resize((100, 100), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        lbl_img1 = Label(frame, image=self.photoimg1, bg="black", borderwidth=0)
        lbl_img1.place(x=120, y=5, width=100, height=100)
        
        get_str = Label(frame, text="Get Started", font=("times new roman", 20, "bold"), fg="white", bg="black")
        get_str.place(x=95, y=100)
        
        # Username icon + label parallel
        img2 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\login5.jpeg")
        img2 = img2.resize((25, 25), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        user_icon = Button(frame, image=self.photoimg2, borderwidth=0, cursor="hand2", bg="black", activebackground="black")
        user_icon.place(x=40, y=155, width=25, height=25)

        username_lbl = Label(frame, text="Username", font=("times new roman", 15, "bold"), fg="white", bg="black")
        username_lbl.place(x=75, y=155)

        self.txtuser = ttk.Entry(frame, font=("times new roman", 15, "bold"))
        self.txtuser.place(x=40, y=185, width=270)


        # Password icon + label parallel
        img3 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\login6.png")
        img3 = img3.resize((25, 25), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        pass_icon = Button(frame, image=self.photoimg3, borderwidth=0, cursor="hand2", bg="black", activebackground="black")
        pass_icon.place(x=40, y=235, width=25, height=25)

        password_lbl = Label(frame, text="Password", font=("times new roman", 15, "bold"), fg="white", bg="black")
        password_lbl.place(x=75, y=235)

        self.txtpass = ttk.Entry(frame, font=("times new roman", 15, "bold"), show="*")
        self.txtpass.place(x=40, y=265, width=270)
        
      # ================= Buttons =================
        login_btn = Button(frame, text="Login", command=self.login, font=("times new roman", 15, "bold"), fg="white", bg="red", cursor="hand2")
        login_btn.place(x=40, y=320, width=130, height=35)
        
        #register button
        register_btn = Button(frame, text="Register", command=self.register_window, font=("times new roman", 15, "bold"), fg="white", bg="red", cursor="hand2")
        register_btn.place(x=180, y=320, width=130, height=35)
        
        # forgot password button
        forgot_btn = Button(frame, text="Forgot Password?", command=self.forgot_password_window, font=("times new roman", 15, "bold"), fg="white", bg="black", cursor="hand2")
        forgot_btn.place(x=40, y=370, width=270, height=35)
    

    # function for login
    def login(self):
        if self.txtuser.get() == "" or self.txtpass.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)

        elif self.txtuser.get() == "admin" and self.txtpass.get() == "admin":
            from main import face_recognition   # Yaha add karo

            messagebox.showinfo("Success", "Welcome to Face Recognition System", parent=self.root)
            self.new_window = Toplevel(self.root)
            self.app = face_recognition(self.new_window)

        else:
            try:
                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="Aman@123",
                    database="face_recognition"
                )

                my_cursor = conn.cursor()

                my_cursor.execute(
                    "SELECT * FROM register WHERE email=%s AND password=%s",
                    (
                        self.txtuser.get(),
                        self.txtpass.get()
                    )
                )

                row = my_cursor.fetchone()

                if row is None:
                    messagebox.showerror("Error", "Invalid Username or Password", parent=self.root)

                else:
                    from main import face_recognition   # Yaha bhi add karo

                    messagebox.showinfo("Success", "Login Successful", parent=self.root)
                    self.new_window = Toplevel(self.root)
                    self.app = face_recognition(self.new_window)

                conn.close()

            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)


# function for reset password
    def reset_pass(self):
        if self.combo_security_Q.get() == "Select":
            messagebox.showerror("Error", "Select Security Question", parent=self.root2)

        elif self.txt_security.get() == "":
            messagebox.showerror("Error", "Please enter security answer", parent=self.root2)

        elif self.txt_new_pass.get() == "":
            messagebox.showerror("Error", "Please enter new password", parent=self.root2)

        else:
            try:
                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="Aman@123",
                    database="face_recognition"
                )

                my_cursor = conn.cursor()

                query = "SELECT * FROM register WHERE email=%s AND securityQ=%s AND securityA=%s"
                value = (
                    self.txtuser.get(),
                    self.combo_security_Q.get(),
                    self.txt_security.get()
                )

                my_cursor.execute(query, value)
                row = my_cursor.fetchone()

                if row is None:
                    messagebox.showerror("Error", "Incorrect Security Question or Answer", parent=self.root2)

                else:
                    update_query = "UPDATE register SET password=%s WHERE email=%s"
                    new_value = (
                        self.txt_new_pass.get(),
                        self.txtuser.get()
                    )

                    my_cursor.execute(update_query, new_value)
                    conn.commit()

                    messagebox.showinfo("Success", "Password Reset Successfully", parent=self.root2)

                    self.root2.destroy()

                conn.close()

            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root2)
                
        # forget password_window
    def forgot_password_window(self):
        if self.txtuser.get() == "":
            messagebox.showerror("Error", "Please enter the email address to reset password", parent=self.root)
        else:
            conn = mysql.connector.connect(host="localhost", username="root", password="Aman@123", database="face_recognition")
            my_cursor = conn.cursor()
            query = ("select * from register where email=%s")
            value = (self.txtuser.get(),)
            my_cursor.execute(query, value)
            row = my_cursor.fetchone()
            if row == None:
                messagebox.showerror("Error", "Please enter the valid email address to reset password", parent=self.root)
            else:
                conn.close()
                self.root2 = Toplevel()
                self.root2.title("Forgot Password")
                self.root2.geometry("340x450+610+170")

                l = Label(self.root2, text="Forgot Password", font=("times new roman", 20, "bold"), fg="red", bg="white")
                l.place(x=0, y=10, relwidth=1)
                
                    # security question
                security_Q = Label(self.root2, text="Select Security Question", font=("times new roman", 15, "bold"), fg="black", bg="white")
                security_Q.place(x=50, y=80)
                
                self.combo_security_Q = ttk.Combobox(self.root2, font=("times new roman", 15, "bold"), state="readonly")
                self.combo_security_Q["values"] = ("Select", "Your Birth Place", "Your Pet Name", "Your Best Friend Name")
                self.combo_security_Q.current(0)
                
                self.combo_security_Q.place(x=50, y=110, width=250)

                    # security answer
                security_A = Label(self.root2, text="Security Answer", font=("times new roman", 15, "bold"), fg="black", bg="white")
                security_A.place(x=50, y=150)

                self.txt_security = ttk.Entry(self.root2, font=("times new roman", 15, "bold"))
                self.txt_security.place(x=50, y=180, width=250)
                
                    # new password
                new_password = Label(self.root2, text="New Password", font=("times new roman", 15, "bold"), fg="black", bg="white")
                new_password.place(x=50, y=220)
                
                self.txt_new_pass = ttk.Entry(self.root2, font=("times new roman", 15, "bold"))
                self.txt_new_pass.place(x=50, y=250, width=250)
                
                reset_btn = Button(self.root2, text="Reset", command=self.reset_pass, font=("times new roman", 15, "bold"), fg="white", bg="red", cursor="hand2")
                reset_btn.place(x=50, y=300, width=250, height=35)
                
    
    def register_window(self):
        self.new_window = Toplevel(self.root)
        self.app = Register(self.new_window)
                

class Register:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Register Window")
        
        
    #Variable
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_contact = StringVar()
        self.var_email = StringVar()
        self.var_securityQ = StringVar()
        self.var_securityA = StringVar()
        self.var_pass = StringVar()
        self.var_confpass = StringVar()
        
    # background image
        img = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\nature.jpeg")
        img = img.resize((1530, 790), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(img)

        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, width=1530, height=790)
        
     #left image
        img1 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\eff.jpeg")
        img1 = img1.resize((470, 550), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        lbl_img1 = Label(self.root, image=self.photoimg1, bg="white", borderwidth=0)
        lbl_img1.place(x=50, y=100, width=470, height=550)
        
            # main frame
        frame = Frame(self.root, bg="white")
        frame.place(x=520, y=100, width=700, height=550)
        
             # ================= Row 1 =================
        fname = Label(frame, text="First Name", font=("times new roman", 15, "bold"), bg="white")
        fname.place(x=50, y=100)

        self.txt_fname = ttk.Entry(frame, textvariable=self.var_fname, font=("times new roman", 15, "bold"))
        self.txt_fname.place(x=50, y=130, width=250)

        l_name = Label(frame, text="Last Name", font=("times new roman", 15, "bold"), bg="white")
        l_name.place(x=370, y=100)

        self.txt_lname = ttk.Entry(frame, textvariable=self.var_lname, font=("times new roman", 15, "bold"))
        self.txt_lname.place(x=370, y=130, width=250)

        # ================= Row 2 =================
        contact = Label(frame, text="Contact No", font=("times new roman", 15, "bold"), bg="white")
        contact.place(x=50, y=170)

        self.txt_contact = ttk.Entry(frame, textvariable=self.var_contact, font=("times new roman", 15, "bold"))
        self.txt_contact.place(x=50, y=200, width=250)

        email = Label(frame, text="Email", font=("times new roman", 15, "bold"), bg="white")
        email.place(x=370, y=170)

        self.txt_email = ttk.Entry(frame, textvariable=self.var_email, font=("times new roman", 15, "bold"))
        self.txt_email.place(x=370, y=200, width=250)

        # ================= Row 3 =================
        security_Q = Label(frame, text="Select Security Question", font=("times new roman", 15, "bold"), bg="white")
        security_Q.place(x=50, y=240)

        self.combo_security_Q = ttk.Combobox(frame, textvariable=self.var_securityQ, font=("times new roman", 15, "bold"), state="readonly")
        self.combo_security_Q["values"] = ("Select", "Your Birth Place", "Your Pet Name", "Your Best Friend Name")
        self.combo_security_Q.current(0)
        self.combo_security_Q.place(x=50, y=270, width=250)

        security_A = Label(frame, text="Security Answer", font=("times new roman", 15, "bold"), bg="white")
        security_A.place(x=370, y=240)

        self.txt_security = ttk.Entry(frame, textvariable=self.var_securityA, font=("times new roman", 15, "bold"))
        self.txt_security.place(x=370, y=270, width=250)

        # ================= Row 4 =================
        pswd = Label(frame, text="Password", font=("times new roman", 15, "bold"), bg="white")
        pswd.place(x=50, y=310)

        self.txt_pass = ttk.Entry(frame, textvariable=self.var_pass, font=("times new roman", 15, "bold"), show="*")
        self.txt_pass.place(x=50, y=340, width=250)

        confirm_pswd = Label(frame, text="Confirm Password", font=("times new roman", 15, "bold"), bg="white")
        confirm_pswd.place(x=370, y=310)

        self.txt_confpass = ttk.Entry(frame, textvariable=self.var_confpass, font=("times new roman", 15, "bold"), show="*")
        self.txt_confpass.place(x=370, y=340, width=250)

        # ================= Check Button =================
        self.var_check = IntVar()
        checkbtn = Checkbutton(frame, variable=self.var_check, text="I Agree The Terms & Conditions", font=("times new roman", 12, "bold"), onvalue=1, offvalue=0, bg="white")
        checkbtn.place(x=50, y=380)
        
                # ================= Buttons =================
        register_btn = Button(frame, text="Register", command=self.register_data, font=("times new roman", 15, "bold"), fg="white", bg="red", cursor="hand2")
        register_btn.place(x=50, y=430, width=250, height=40)

        login_btn = Button(frame, text="Login Now", command=self.return_login, font=("times new roman", 15, "bold"), fg="white", bg="blue", cursor="hand2")
        login_btn.place(x=370, y=430, width=250, height=40)


    
   # Register class ke andar __init__ ke baad ye functions add karo

    def register_data(self):
        if self.var_fname.get() == "" or self.var_email.get() == "" or self.var_securityQ.get() == "Select":
            messagebox.showerror("Error", "All fields are required", parent=self.root)

        elif self.var_pass.get() != self.var_confpass.get():
            messagebox.showerror("Error", "Password & Confirm Password must be same", parent=self.root)

        elif self.var_check.get() == 0:
            messagebox.showerror("Error", "Please agree to terms & conditions", parent=self.root)

        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root", password="Aman@123", database="face_recognition")
                my_cursor = conn.cursor()

                query = "select * from register where email=%s"
                value = (self.var_email.get(),)
                my_cursor.execute(query, value)

                row = my_cursor.fetchone()

                if row != None:
                    messagebox.showerror("Error", "User already exists, please try another email", parent=self.root)

                else:
                    my_cursor.execute("insert into register values(%s,%s,%s,%s,%s,%s,%s)", (
                        self.var_fname.get(),
                        self.var_lname.get(),
                        self.var_contact.get(),
                        self.var_email.get(),
                        self.var_securityQ.get(),
                        self.var_securityA.get(),
                        self.var_pass.get()
                    ))

                    conn.commit()
                    conn.close()
                    messagebox.showinfo("Success", "Registered Successfully", parent=self.root)

            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)


    def return_login(self):
        self.root.destroy()
        


        
        
if __name__ == "__main__":
    root = Tk()
    obj = Login_Window(root)
    root.mainloop()