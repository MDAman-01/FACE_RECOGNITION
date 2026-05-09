from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2


class Developer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
#title
        title_lbl = Label(self.root, text="DEVELOPER", font=("times new roman", 35, "bold"), bg="yellow", fg="red")
        title_lbl.place(x=0, y=0, width=1530, height=45)
        
        #1st img
        img = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\developer3.jpeg")
        img = img.resize((1530, 720), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=55, width=1530, height=720)
        
        #frame
        main_frame = Frame(f_lbl, bd=2, bg="white") 
        main_frame.place(x=1000, y=0, width=500, height=600)
        
        img1 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\aman.jpeg")
        img1 = img1.resize((200, 200), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        
        f_lbl1 = Label(main_frame, image=self.photoimg1)
        f_lbl1.place(x=300, y=0, width=200, height=200)
        
        #developer info
        dev_label = Label(main_frame, text="Hello, I am MD Aman.", font=("times new roman", 20, "bold"), bg="yellow", fg="red")
        dev_label.place(x=0, y=210)
        dev_label1 = Label(main_frame, text="I am a full-stack Developer.", font=("times new roman", 20, "bold"), bg="yellow", fg="red")
        dev_label1.place(x=0, y=250)
        dev_label2 = Label(main_frame, text="I have experience in developing", font=("times new roman", 20, "bold"), bg="yellow", fg="red")
        dev_label2.place(x=0, y=290)
        dev_label3 = Label(main_frame, text="face recognition systems.", font=("times new roman", 20, "bold"), bg="yellow", fg="red")
        dev_label3.place(x=0, y=330)
        
        img2 = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\developer4.jpeg")
        img2 = img2.resize((500, 300), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        
        f_lbl2 = Label(main_frame, image=self.photoimg2)
        f_lbl2.place(x=0, y=370, width=500, height=300)
        

if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()