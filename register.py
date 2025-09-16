import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import mysql.connector
from PIL import Image, ImageTk




        
        
def open_login_window():
    def set_login():
        
        username=entry_username.get()
        password=entry_password.get()
        if username=='' or  password=='' :
            messagebox.showerror("Error", "All fields are required!")
            return
        connection=mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="librrary_system"
        )
        if connection.is_connected():
            print("Connected 2....")
        cursor=connection.cursor()
        cursor.execute("SELECT * FROM user WHERE username=%s AND password=%s",(username,password))
        user=cursor.fetchone()
        if user:
            messagebox.showinfo("Success",f"You are logged as {username}")
            book_details()
        else:
            messagebox.showerror("Error","Check the Password or Username")
        
    def book_details():
        def search_for_book():
            def borrow_details():
                        search.destroy()
                        #bdtail.destroy()
                        borrow=tk.Tk()
                        borrow.title("Borrowed Details")
                        borrow.geometry("800x900")
                       
                        columns=("Book_ID","Username","Title")
                        table=ttk.Treeview(borrow,columns=columns,show="headings")
                        for col in columns:
                            table.heading(col,text=col)
                            table.column(col,width=160,anchor='center')
                        table.pack(pady=20)
                        connection=mysql.connector.connect(
                        host="localhost",
                        user="root",
                        password="",
                        database="librrary_system"


                        )
                        if connection.is_connected():
                            print("connected 7....")
                        cursor=connection.cursor()
                        try:
                        
                            cursor.execute("SELECT * FROM borrow_detail ")
                    
                            for col in cursor.fetchall():
                                table.insert("","end",values=row)
                                print(col)
                            if col:
                                messagebox.showinfo("Success","No books available")
                                return 
                            else:
                                messagebox.showinfo("Success","Book is find")
                        except mysql.connector.Error as err:
                            messagebox.showerror("Error","Something is wrong..")
                            return 

                        borrow.mainloop()
            

            def search_for():
                
                


                def add_borrow_data():
                    book_id=entry_bookid.get()
                    username=entry_username.get()
                    title=entry_title.get()
                    val=(book_id,username,title)
                    connection=mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="",
                    database="librrary_system"


                    )
                    if connection.is_connected():
                        print("connected 6....")
                    cursor=connection.cursor()
                    if not val:
                        messagebox.showerror("Error","Values are not  added for input")
                        return
                    
                    cursor.execute("INSERT INTO borrow_detail (book_id,username,title) VALUES (%s,%s,%s)",val)
                    connection.commit()
                    if not book_id:
                        messagebox.showerror("Error","Enter the book id")
                        return 
                    else:    
                        cursor.execute("DELETE FROM books WHERE book_id = ?",(book_id,))
                        connection.commit()
                    messagebox.showinfo("Success","Book appended to your list")

                    

                    

                bookname=entry_search.get()
                val=(bookname,)
                columns=("Book Id","Title","Auther","Publisher")
                table=ttk.Treeview(search,columns=columns,show="headings")
                for col in columns:
                    table.heading(col,text=col)
                    table.column(col,width=160,anchor='center')
                table.pack(pady=20)
                

                label_bookid = tk.Label(search, text="Book Id", font=("Helvetica", 14))
                label_bookid.pack(anchor="w", padx=50, pady=5)
                entry_bookid = tk.Entry(search, font=("Helvetica", 12))
                entry_bookid.pack(pady=5, padx=50, fill="x")

                label_username = tk.Label(search, text="Username", font=("Helvetica", 14))
                label_username.pack(anchor="w", padx=50, pady=5)
                entry_username = tk.Entry(search, font=("Helvetica", 12))
                entry_username.pack(pady=5, padx=50, fill="x")

                label_title = tk.Label(search, text="Title", font=("Helvetica", 14))
                label_title.pack(anchor="w", padx=50, pady=5)
                entry_title = tk.Entry(search, font=("Helvetica", 12))
                entry_title.pack(pady=5, padx=50, fill="x")

                button_search_in=tk.Button(search,text="Order a Book", font=("Helvetica", 14), bg="blue", fg="white",command=add_borrow_data)
                button_search_in.pack(side=tk.LEFT,padx=10,pady=20)
                
                connection=mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="",
                    database="librrary_system"


                )
                if connection.is_connected():
                    print("connected 5....")
                cursor=connection.cursor()
                try:
                    cursor.execute("SELECT * FROM books WHERE  title=%s",val)
                    
                    for col in cursor.fetchall():
                        table.insert("","end",values=row)
                        print(col)
                        if col:
                            messagebox.showinfo("Success"," books available")
                            return 
                        else:
                            messagebox.showinfo("Success","Book is not find")
                except mysql.connector.Error as err:
                    messagebox.showerror("Error","Something is wrong..")
                    return 
                

            bdtail.destroy()
            search=tk.Tk()
            search.title("Search for Books ")
            search.geometry("800x800")
            background_image = Image.open("book.jpg")  
            background_image = background_image.resize((800,800))  
            bg_photo = ImageTk.PhotoImage(background_image)


            bg_label = tk.Label(search, image=bg_photo)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1) 
            search = tk.Label(search, text="Book Name:", font=("Helvetica", 14))
            search.pack(anchor="w", padx=50, pady=5)
            entry_search = tk.Entry(search, font=("Helvetica", 12))
            entry_search.pack(pady=5, padx=50, fill="x")
            button_search_in=tk.Button(search,text="Search for a  Book", font=("Helvetica", 14), bg="blue", fg="white",command=search_for)
            button_search_in.pack(pady=20)
            button_borrow_details=tk.Button(search,text="Borrow Book Details", font=("Helvetica", 14), bg="blue", fg="white",command=borrow_details)
            button_borrow_details.pack(side=tk.RIGHT,padx=10,pady=20)







            search.mainloop()

        def add_book_new():
            bookId=entry_bookId.get() 
            title=entry_title.get()
            auther=entry_auther.get()
            publisher=entry_publisher.get()
            val=(bookId,title,auther,publisher)
            connection=mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="librrary_system"
            )
            if connection.is_connected():
                print("Connected 4....")
            cursor=connection.cursor()
            cursor.execute("INSERT INTO books (book_id,title,auther,publisher) VALUES (%s,%s,%s,%s)",(val))
            connection.commit()
        login_window.destroy()
        bdtail=tk.Tk()
        bdtail.title("Books Details")
        bdtail.geometry("800x900")
        background_image = Image.open("book.jpg")  
        background_image = background_image.resize((800,900))  
        bg_photo = ImageTk.PhotoImage(background_image)


        bg_label = tk.Label(bdtail, image=bg_photo)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1) 
            
        columns=("book_id","title","auther","publisher")
        table=ttk.Treeview(bdtail,columns=columns,show="headings")
        for col in columns:
            table.heading(col,text=col)
            table.column(col,width=160,anchor='center')
        
        table.pack(pady=20)

        connection=mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="librrary_system"
        )
        if connection.is_connected():
            print("Connected 3....")
        cursor=connection.cursor()
        cursor.execute("SELECT * FROM books")
        for row in cursor.fetchall():
            table.insert("","end",values=row)
           
            print(row)
        
        bookId = tk.Label(bdtail, text="Book ID:", font=("Helvetica", 14))
        bookId.pack(anchor="w", padx=50, pady=5)
        entry_bookId = tk.Entry(bdtail, font=("Helvetica", 12))
        entry_bookId.pack(pady=5, padx=50, fill="x")
        title = tk.Label(bdtail, text="Title", font=("Helvetica", 14))
        title.pack(anchor="w", padx=50, pady=5)
        entry_title = tk.Entry(bdtail, font=("Helvetica", 12))
        entry_title.pack(pady=5, padx=50, fill="x")
        auther = tk.Label(bdtail, text="Auther", font=("Helvetica", 14))
        auther.pack(anchor="w", padx=50, pady=5)
        entry_auther = tk.Entry(bdtail, font=("Helvetica", 12))
        entry_auther.pack(pady=5, padx=50, fill="x")
        publisher= tk.Label(bdtail, text="Publisher", font=("Helvetica", 14))
        publisher.pack(anchor="w", padx=50, pady=5)
        entry_publisher= tk.Entry(bdtail, font=("Helvetica", 12))
        entry_publisher.pack(pady=5, padx=50, fill="x")
        button_addde=tk.Button(bdtail,text="Add New Book", font=("Helvetica", 14), bg="blue", fg="white",command=add_book_new)
        button_addde.pack(pady=10)
        button_search=tk.Button(bdtail,text="Search Book", font=("Helvetica", 14), bg="blue", fg="white",command=search_for_book)
        button_search.pack(pady=20)
        
        
        bdtail.mainloop()
        





       
    register_window.destroy()
    login_window=tk.Tk()
    login_window.title("Login Page")
    login_window.geometry("500x400")
    background_image = Image.open("book.jpg")  
    background_image = background_image.resize((500,400))  
    bg_photo = ImageTk.PhotoImage(background_image)


    bg_label = tk.Label(login_window, image=bg_photo)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1) 
    label_username = tk.Label(login_window, text="Username:", font=("Helvetica", 14))
    label_username.pack(anchor="w", padx=50, pady=5)
    entry_username = tk.Entry(login_window, font=("Helvetica", 12))
    entry_username.pack(pady=5, padx=50, fill="x")
    
    
    label_password = tk.Label(login_window, text="Password:", font=("Helvetica", 14))
    label_password.pack(anchor="w", padx=50, pady=5)
    entry_password = tk.Entry(login_window, font=("Helvetica", 12), show="*")
    entry_password.pack(pady=5, padx=50, fill="x")
    
    
    login_button = tk.Button(login_window, text="Login", font=("Helvetica", 14), bg="blue", fg="white",command=set_login)
    login_button.pack(pady=20)
    
    login_window.mainloop()










def get_values():
    username=entry_username.get()
    email=entry_email.get()
    password=entry_password.get()
    cpassword=entry_confirm_password.get()
    if email not in '@gmail.com':
        messagebox.showerror("Error","Write the correct email address")
    if username=='' or email=='' or password=='' or  cpassword=='':
        messagebox.showerror("Error", "All fields are required!")
        return
    if password!=cpassword:
        messagebox.showerror("Error","password is not eqal to the comform password!")
        return

   # print(username+" "+password+" "+cpassword+" ")
    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="librrary_system"
       
   )
    if connection.is_connected():
        print("connected...")
    cursor=connection.cursor()
    val=(username,email,password,cpassword)
    try:
        cursor.execute("INSERT INTO user (username,email,password,cpassword) VALUES (%s,%s,%s,%s)",val)
        connection.commit()
        print("Data is inserted...")
        messagebox.showinfo("Success","Registration is successfull")
        open_login_window()
    except mysql.connector.Error as err:
        if   err.errno:
            messagebox.showerror("Error","Username already exists")
        else:
            messagebox.showerror("Error","Database  error!")



register_window = tk.Tk()
register_window.title("Registration Page")
register_window.geometry("700x800")
background_image = Image.open("book.jpg")  
background_image = background_image.resize((700,800))  
bg_photo = ImageTk.PhotoImage(background_image)


bg_label = tk.Label(register_window, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1) 



title_label = tk.Label(register_window, text="User Registration:", font=("Helvetica", 20, "bold"))
title_label.pack(pady=20)


label_username = tk.Label(register_window, text="Username:", font=("Helvetica", 14))
label_username.pack(anchor="w", padx=50, pady=5)
entry_username = tk.Entry(register_window, font=("Helvetica", 12))
entry_username.pack(pady=5, padx=50, fill="x")


label_email = tk.Label(register_window, text="Email:", font=("Helvetica", 14))
label_email.pack(anchor="w", padx=50, pady=5)
entry_email = tk.Entry(register_window, font=("Helvetica", 12))
entry_email.pack(pady=5, padx=50, fill="x")


label_password = tk.Label(register_window, text="Password:", font=("Helvetica", 14))
label_password.pack(anchor="w", padx=50, pady=5)
entry_password = tk.Entry(register_window, font=("Helvetica", 12), show="*")
entry_password.pack(pady=5, padx=50, fill="x")


label_confirm_password = tk.Label(register_window, text="Confirm Password:", font=("Helvetica", 14))
label_confirm_password.pack(anchor="w", padx=50, pady=5)
entry_confirm_password = tk.Entry(register_window, font=("Helvetica", 12), show="*")
entry_confirm_password.pack(pady=5, padx=50, fill="x")


register_button = tk.Button(register_window, text="Register", font=("Helvetica", 14), bg="blue", fg="white",command=get_values)
register_button.pack(pady=20)
login_btn=tk.Button(register_window,text="go to login",font=("Helvetica", 14), bg="blue", fg="white",command=open_login_window)
login_btn.pack(pady=20)

register_window.mainloop()