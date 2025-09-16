def borrow_details():
                    search.destroy()
                    borrow=tk.Tk()
                    borrow.title("Borrowed Details")
                    borrow.geometry("800x900")
                    background_image = Image.open("book.jpg")  
                    background_image = background_image.resize((800,900))  
                    bg_photo = ImageTk.PhotoImage(background_image)

                  
                    bg_label = tk.Label(borrow, image=bg_photo)
                    bg_label.place(x=0, y=0, relwidth=1, relheight=1) 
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