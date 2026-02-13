import tkinter as tk

window = tk.Tk()
window.title("True-Track")
window.geometry("500x500")

frame1 = tk.Frame(window, bg="grey")
frame1.pack(fill="both", expand=True)
frame2 = tk.Frame(window, bg="grey")
frame3 = tk.Frame(window, bg="grey")
frame4 = tk.Frame(window, bg="grey")
frame5 = tk.Frame(window, bg="grey")
frame6 = tk.Frame(window, bg="grey")

PinPoint_img = tk.PhotoImage(file="C:\\Users\\41399630.ADS0\\OneDrive - New College Durham\\Pictures\\Screenshots\\Screenshot 2026-02-06 132747.png")
WorkoutButton_img = tk.PhotoImage(file="C:\\Users\\41399630.ADS0\\OneDrive - New College Durham\\Downloads\\Screenshot 2026-02-13 110029.png")
IntroductionButton_img = tk.PhotoImage(file="C:\\Users\\41399630.ADS0\\OneDrive - New College Durham\\Downloads\\Screenshot 2026-02-13 110010.png")
UpperBodyButton_img = tk.PhotoImage(file="C:\\Users\\41399630.ADS0\\OneDrive - New College Durham\\Downloads\\Screenshot 2026-02-13 111316.png")
DumbbellButton_img = tk.PhotoImage(file="C:\\Users\\41399630.ADS0\\OneDrive - New College Durham\\Downloads\\Screenshot 2026-02-13 112651.png")
Lowerbodybutton_img = tk.PhotoImage(file="C:\\Users\\41399630.ADS0\\OneDrive - New College Durham\\Downloads\\Screenshot 2026-02-13 114328.png")



def show_frame1():
    frame2.pack_forget()
    frame3.pack_forget()
    frame4.pack_forget()
    frame5.pack_forget()
    frame6.pack_forget()
    frame1.pack(fill="both", expand=True)

def show_frame2():
    frame1.pack_forget()
    frame3.pack_forget()
    frame4.pack_forget()
    frame5.pack_forget()
    frame6.pack_forget()
    frame2.pack(fill="both", expand=True)

def show_frame3():
    frame1.pack_forget()
    frame2.pack_forget()
    frame4.pack_forget()
    frame5.pack_forget()
    frame6.pack_forget()
    frame3.pack(fill="both", expand=True)

def show_frame4():
    frame1.pack_forget()
    frame2.pack_forget()
    frame3.pack_forget()
    frame5.pack_forget()
    frame6.pack_forget()
    frame4.pack(fill="both", expand=True)

def show_frame5():
    frame1.pack_forget()
    frame2.pack_forget()
    frame3.pack_forget()
    frame4.pack_forget()
    frame6.pack_forget()
    frame5.pack(fill="both", expand=True)

def show_frame6():
    frame1.pack_forget()
    frame2.pack_forget()
    frame3.pack_forget()
    frame4.pack_forget()
    frame5.pack_forget()
    frame6.pack(fill="both", expand=True)

label1 = tk.Label(frame1, text="Welcome to True-Track", font=("Joan", 24), bg="grey")
label1.pack(pady=40)

label4 = tk.Message(frame4, text="This app is for beginners to help them gain fitness and to help them become stronger.", font=("Joan", 24), bg="grey")
label4.pack(pady=40)

label5 = tk.Message(frame5, text="Start with 3 sets of Dumbbell Chest press, With minimum 10 reps.", font=("Joan", 24), bg="grey")
label5.pack(pady=40)

label6 = tk.Message(frame6, text="Start with 3 sets of Leg Squats, With minimum 10 reps.", font=("Joan", 24), bg="grey")
label6.pack(pady=40)

PinPoint_Button = tk.Button(frame1, image= PinPoint_img, command= show_frame2)
PinPoint_Button.pack(pady=50)

WorkoutButton_Button = tk.Button(frame2, image= WorkoutButton_img, command= show_frame3)
WorkoutButton_Button.pack(pady=50)

IntroductionButton_Button = tk.Button(frame2, image= IntroductionButton_img , command= show_frame4)
IntroductionButton_Button.pack(pady=50)

UpperBodyButton_Button = tk.Button(frame3, image= UpperBodyButton_img, command= show_frame5)
UpperBodyButton_Button.pack(pady=50)

DumbbellButton_Button = tk.Button(frame5, image= DumbbellButton_img, command= show_frame1)
DumbbellButton_Button.pack(pady=50)

lowerbodybutton_Button = tk.Button(frame3, image= Lowerbodybutton_img, command= show_frame6)
lowerbodybutton_Button.pack(pady=50)


button = tk.Button(frame4, text="Back", command= show_frame1)
button.pack(pady=50)

button = tk.Button(frame5, text="Back", command= show_frame1)
button.pack(pady=50)

button = tk.Button(frame6, text="Back", command= show_frame1)
button.pack(pady=50)



window.mainloop()