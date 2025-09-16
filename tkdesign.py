import tkinter as tk

def show_text():
    user_text1=entry1.get()
    user_text2=entry2.get()
    print(user_text1)
    print(user_text2)
   # label.config(text=f"You entered :{user_text1}")
    label.config(text=f"You entered :{user_text1+user_text2}")

root=tk.Tk()
label=tk.Label(root,
               
    text="Customized Label",
    bg="lightblue",         
    fg="darkblue",          
    font=("Helvetica", 16, "bold"),  
    relief="solid",          
    bd=2,                    
    padx=10,               
    pady=5  )
label.pack()
entry1=tk.Entry(root,
            bg="lightyellow",
            fg="black",
            font=("Helvetica",14),
            bd=5,
            relief="sunken")
entry1.pack(pady=20)
entry2=tk.Entry(root,
            bg="lightyellow",
            fg="black",
            font=("Helvetica",14),
            bd=5,
            relief="sunken")
entry2.pack()


button=tk.Button(root,
    text="Submit",
    bg="blue",   
    font=("Helvetica", 14, "bold"),  
    relief="raised",  
    bd=5 ,         
    command=show_text)
button.pack(pady=20)
label=tk.Label(root,text="")
label.pack()



root.mainloop()






















