from tkinter import *
from PIL import Image, ImageTk
from student import Student
from time import strftime
from datetime import datetime
import os
from train import Train
from face_recognition import face_recognition
from attendance import Attendance
from developer import Developer
from help import Help
from tkinter import messagebox
from main import face_recognition

class face_recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # 1st img
        img = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\rungta.jpeg")
        img = img.resize((500, 130), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=500, height=130)

        # 2nd img
        img1 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\rungta2.jpeg")
        img1 = img1.resize((500, 130), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl1 = Label(self.root, image=self.photoimg1)
        f_lbl1.place(x=500, y=0, width=510, height=130)

        # 3rd img
        img2 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\rungta1.jpeg")
        img2 = img2.resize((500, 130), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl2 = Label(self.root, image=self.photoimg2)
        f_lbl2.place(x=1000, y=0, width=550, height=130)
        
        # background img
        img3 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\bg img.jpeg")
        img3 = img3.resize((1530, 710), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, width=1530, height=710)
        
        # title showing
        title_lbl = Label(bg_img, text="FACE RECOGNITION ATTENDANCE SYSTEM", font=("times new roman", 35, "bold"), bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1530, height=45)
        
        #time showing
        def time():
            string = strftime("%H:%M:%S %p")
            lbl.config(text=string)
            lbl.after(1000, time)
        
        # Create a label to display the time
        lbl = Label(title_lbl, font=("times new roman", 14, "bold"), bg="white", fg="black")
        lbl.place(x=10, y=5, width=150, height=30)
        time()  # Call the time function to update the time initially

        # student button
        img4 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\student.jpeg")
        img4 = img4.resize((220, 220), Image.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)
        
        b1 = Button(bg_img, image=self.photoimg4, command=self.student_details, cursor="hand2")
        b1.place(x=200, y=100, width=220, height=220)

        b1_1 = Button(bg_img, text="Student Details", command=self.student_details, cursor="hand2", font=("times new roman", 15, "bold"), bg="yellow", fg="red")
        b1_1.place(x=200, y=300, width=220, height=40)

        # detect face
        img5 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\ai_face.jpeg")
        img5 = img5.resize((220, 220), Image.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)
        
        b2 = Button(bg_img, image=self.photoimg5, cursor="hand2",command=self.face_recognition)
        b2.place(x=480, y=100, width=220, height=220)

        b2_1 = Button(bg_img, text="Face Detector", cursor="hand2",command=self.face_recognition, font=("times new roman", 15, "bold"), bg="yellow", fg="red")
        b2_1.place(x=480, y=300, width=220, height=40)

        # attendance face button
        img6 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\atten.jpeg")
        img6 = img6.resize((220, 220), Image.LANCZOS)
        self.photoimg6 = ImageTk.PhotoImage(img6)
        
        b3 = Button(bg_img, image=self.photoimg6, cursor="hand2",command=self.attendance)
        b3.place(x=750, y=100, width=220, height=220)

        b3_1 = Button(bg_img, text="Attendance", cursor="hand2", command=self.attendance, font=("times new roman", 15, "bold"), bg="yellow", fg="red")
        b3_1.place(x=750, y=300, width=220, height=40)
        
        # help desk button
        img7 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\help desk.jpeg")
        img7 = img7.resize((220, 220), Image.LANCZOS)
        self.photoimg7 = ImageTk.PhotoImage(img7)
        
        b4 = Button(bg_img, image=self.photoimg7, cursor="hand2",command=self.help)
        b4.place(x=1020, y=100, width=220, height=220)

        b4_1 = Button(bg_img, text="Help Desk", cursor="hand2",command=self.help, font=("times new roman", 15, "bold"), bg="yellow", fg="red")
        b4_1.place(x=1020, y=300, width=220, height=40)
        
        # train data button
        img8 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\train data.jpeg")
        img8 = img8.resize((220, 220), Image.LANCZOS)
        self.photoimg8 = ImageTk.PhotoImage(img8)
        
        b5 = Button(bg_img, image=self.photoimg8, cursor="hand2",command=self.train_classifier)
        b5.place(x=200, y=380, width=220, height=220)

        b5_1 = Button(bg_img, text="Train Data", cursor="hand2", command=self.train_classifier, font=("times new roman", 15, "bold"), bg="yellow", fg="red")
        b5_1.place(x=200, y=580, width=220, height=40)
        
        # photos button
        img9 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\photos.jpeg")
        img9 = img9.resize((220, 220), Image.LANCZOS)
        self.photoimg9 = ImageTk.PhotoImage(img9)
        
        b6 = Button(bg_img, image=self.photoimg9, cursor="hand2",command=self.open_img)
        b6.place(x=480, y=380, width=220, height=220)

        b6_1 = Button(bg_img, text="Photos", cursor="hand2",command=self.open_img, font=("times new roman", 15, "bold"), bg="yellow", fg="red")
        b6_1.place(x=480, y=580, width=220, height=40)
        
        # developer button
        img10 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\chatbot.jpeg")
        img10 = img10.resize((220, 220), Image.LANCZOS)
        self.photoimg10 = ImageTk.PhotoImage(img10)
        
        b7 = Button(bg_img, image=self.photoimg10, cursor="hand2",command=self.developer)
        b7.place(x=750, y=380, width=220, height=220)

        b7_1 = Button(bg_img, text="Developer", cursor="hand2",command=self.developer, font=("times new roman", 15, "bold"), bg="yellow", fg="red")
        b7_1.place(x=750, y=580, width=220, height=40)
        
        # exit button
        img11 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\exit.jpeg")
        img11 = img11.resize((220, 220), Image.LANCZOS)
        self.photoimg11 = ImageTk.PhotoImage(img11)
        
        b8 = Button(bg_img, image=self.photoimg11, cursor="hand2", command=self.iExit)
        b8.place(x=1020, y=380, width=220, height=220)

        b8_1 = Button(bg_img, text="Exit", cursor="hand2", command=self.iExit, font=("times new roman", 15, "bold"), bg="yellow", fg="red")
        b8_1.place(x=1020, y=580, width=220, height=40)
        
    def open_img(self):
        os.startfile("data")  # open data folder where we save the photos of students
        
        
      # ================== function to exit =========================  
    def iExit(self):
        iExit = messagebox.askyesno("Face Recognition", "Are you sure you want to exit?", parent=self.root)
        if iExit:
            self.root.destroy()
        

    # ================= function buttons =========================
    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)
        
        
    def train_classifier(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)
        
        
    def face_recognition(self):
        self.new_window = Toplevel(self.root)
        self.app = face_recognition(self.new_window)
        
        
    def attendance(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)
        
    
    def developer(self):
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)
        
        
    def help(self):
        self.new_window = Toplevel(self.root)
        self.app = Help(self.new_window)
        
        
  
        


if __name__ == "__main__":
    root = Tk()
    obj = face_recognition(root)
    root.mainloop()