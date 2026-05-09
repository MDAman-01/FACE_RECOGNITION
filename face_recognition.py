import datetime
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
from time import strftime
from datetime import datetime
import cv2
import os
import numpy as np


class face_recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
        #title showing
        title_lbl = Label(self.root, text="FACE RECOGNITION", font=("times new roman", 35, "bold"), bg="light yellow", fg="dark green")
        title_lbl.place(x=0, y=0, width=1530, height=45)
        
        
            # 1st img
        img_top = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\face_detector1.jpeg")
        img_top = img_top.resize((650,700), Image.LANCZOS)
        self.photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl_top = Label(self.root, image=self.photoimg_top)
        f_lbl_top.place(x=0, y=55, width=650, height=700)
        
        #2nd img
        img_bottom = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\face_detector5.png")
        img_bottom = img_bottom.resize((950, 700), Image.LANCZOS)
        self.photoimg_bottom = ImageTk.PhotoImage(img_bottom)

        f_lbl_bottom = Label(self.root, image=self.photoimg_bottom)
        f_lbl_bottom.place(x=650, y=55, width=950, height=700)

       
        # button 
                # button 
        b2 = Button(f_lbl_bottom, text="Face Recognition", cursor="hand2", command=self.face_recognition, font=("times new roman", 15, "bold"), bg="yellow", fg="red")
        b2.place(x=365, y=620, width=220, height=40)
        
                #attendance function
    def mark_attendance(self, i, r, n, d):
        with open("aman.csv", "a+", newline="\n") as f:
            f.seek(0)
            myDataList = f.readlines()
            nameList = []

            for line in myDataList:
                entry = line.split(",")
                nameList.append(entry[0])

            if ((i not in nameList) and (r not in nameList) and (n not in nameList) and (d not in nameList)):
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                dtString = now.strftime("%H:%M:%S")
                f.writelines(f"\n{i},{r},{n},{d},{dtString},{d1},Present")


        #=======face recognition button=========
    def face_recognition(self):
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

        if not os.path.exists("classifier.xml"):
            messagebox.showerror("Error", "classifier.xml not found. First train data.")
            return

        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

        if not video_cap.isOpened():
            messagebox.showerror("Error", "Unable to access camera")
            return

        while True:
            ret, img = video_cap.read()

            if not ret:
                messagebox.showerror("Error", "Failed to capture image from camera")
                break

            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = faceCascade.detectMultiScale(gray_image, 1.1, 10)

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x+w, y+h), (255, 255, 255), 3)

                id, predict = clf.predict(gray_image[y:y+h, x:x+w])
                confidence = int((100 * (1 - predict / 300)))

                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="Aman@123",
                    database="face_recognizer"
                )

                my_cursor = conn.cursor()
                my_cursor.execute("select student_id from student where student_id=" + str(id))
                i = my_cursor.fetchone()
                i = "+".join(map(str, i)) if i else ""

                my_cursor.execute("select Roll_no from student where student_id=" + str(id))
                r = my_cursor.fetchone()
                r = "+".join(map(str, r)) if r else ""

                my_cursor.execute("select Name from student where student_id=" + str(id))
                n = my_cursor.fetchone()
                n = "+".join(map(str, n)) if n else ""

                my_cursor.execute("select Dep from student where student_id=" + str(id))
                d = my_cursor.fetchone()
                d = "+".join(map(str, d)) if d else ""

                conn.close()

                if confidence > 77:
                    cv2.putText(img, f"Student ID: {i}", (x, y-75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0,255,0), 2)
                    cv2.putText(img, f"Name: {n}", (x, y-55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0,255,0), 2)
                    cv2.putText(img, f"Roll No: {r}", (x, y-30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0,255,0), 2)
                    cv2.putText(img, f"Department: {d}", (x, y-5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0,255,0), 2)

                    self.mark_attendance(i, r, n, d)

                else:
                    cv2.rectangle(img, (x, y), (x+w, y+h), (0,0,255), 3)
                    cv2.putText(img, "Unknown Face", (x, y-10), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255,255,255), 2)

            cv2.imshow("Welcome to Face Recognition", img)

            if cv2.waitKey(1) == 13:
                break

        video_cap.release()
        cv2.destroyAllWindows()
      

if __name__ == "__main__":
    root = Tk()
    obj = face_recognition(root)
    root.mainloop()