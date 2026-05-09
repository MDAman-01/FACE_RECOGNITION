from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np


class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        
         #title showing
        title_lbl = Label(self.root, text="TRAIN DATA SET", font=("times new roman", 35, "bold"), bg="light yellow", fg="dark green")
        title_lbl.place(x=0, y=0, width=1530, height=45)
        
        main_frame=Frame(self.root, bd=2, bg="white")
        main_frame.place(x=20, y=55, width=1480, height=600)
        
              # 1st img
        img_top = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\train data.jpeg")
        img_top = img_top.resize((1530,325), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img_top)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=55, width=1530, height=325)
        
        # button
        b1_1 = Button(self.root, text="TRAIN DATA", cursor="hand2",command=self.train_classifier, font=("times new roman", 30, "bold"), bg="yellow", fg="red")
        b1_1.place(x=0, y=380, width=1530, height=60)

        # 2nd img
        img_bottom = Image.open(r"C:\Users\amd31\OneDrive\Desktop\project img\student2.jpeg")
        img_bottom = img_bottom.resize((1530,325), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img_bottom)

        f_lbl1 = Label(self.root, image=self.photoimg1)
        f_lbl1.place(x=0, y=440, width=1530, height=325)
        
        
        
    def train_classifier(self):
        data_dir = r"C:\Users\amd31\OneDrive\Desktop\face_recognition\data"

        # Folder check
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", "Data folder not found", parent=self.root)
            return

        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        if len(path) == 0:
            messagebox.showerror("Error", "Data folder is empty", parent=self.root)
            return

        faces = []
        ids = []

        for image_path in path:
            try:
                file_name = os.path.basename(image_path)

                # Only image files
                if not file_name.lower().endswith((".jpg", ".jpeg", ".png")):
                    continue

                # Your file format: user..1.jpg / user..2.jpg
                parts = file_name.split(".")

                # Example: ['user', '', '1', 'jpg']
                if len(parts) < 4:
                    continue

                # Blank part skip karke image number lo
                id = int(parts[2])

                # Image grayscale
                img = Image.open(image_path).convert('L')
                imageNp = np.array(img, 'uint8')

                faces.append(imageNp)
                ids.append(id)

                cv2.imshow("Training", imageNp)
                cv2.waitKey(1)

            except Exception as e:
                print("Skipped:", file_name, "Reason:", e)
                continue

        # No valid images
        if len(faces) == 0:
            messagebox.showerror(
                "Error",
                "No valid images found.\nYour images should be like:\nuser..1.jpg, user..2.jpg",
                parent=self.root
            )
            cv2.destroyAllWindows()
            return

        ids = np.array(ids)

        # Train
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)

        # Save classifier
        save_path = r"C:\Users\amd31\OneDrive\Desktop\face_recognition\classifier.xml"
        clf.write(save_path)

        cv2.destroyAllWindows()

        messagebox.showinfo(
            "Result",
            f"Training datasets completed successfully!\nSaved at:\n{save_path}",
            parent=self.root
        )
         
        
       
        
        
        
        
        
        
        

if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()