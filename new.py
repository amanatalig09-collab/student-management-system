from tkinter import *
import time
from tkinter import ttk, messagebox
import sqlite3
from customtkinter import *

root = CTk()
root.title('Student Management System (SQLite)')
root.configure(bg_color='black')

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
root.geometry(f'{screen_width}x{screen_height-80}+0+0')
root.resizable(False, False)

global con, my_cursor

# ================= DATABASE CONNECTION =================
def connection():
    global con, my_cursor
    try:
        con = sqlite3.connect("student.db")
        my_cursor = con.cursor()

        my_cursor.execute("""
        CREATE TABLE IF NOT EXISTS student (
            Id INTEGER PRIMARY KEY,
            Name TEXT,
            Gender TEXT,
            Age TEXT,
            DateofBirth TEXT,
            Class TEXT
        )
        """)

        con.commit()
        messagebox.showinfo('Success', 'Database Connected Successfully')
        mainmenu.configure(state=NORMAL)

    except Exception as e:
        messagebox.showerror('Error', f'Database error: {e}')


# ================= CLOCK =================
def clock():
    date = time.strftime('%d-%m-%Y')
    time1 = time.strftime('%H:%M:%S')
    date_time_label.configure(text=f'Date:{date}\nTime:{time1}')
    date_time_label.after(1000, clock)


# ================= TITLE STYLE =================
style_count = 0
text = ''
lis = 'Student Management System'

def styling():
    global text, style_count
    text = text + lis[style_count]
    style_label.configure(text=text.upper())
    style_count += 1
    style_label.after(1000, styling)
    if style_count == len(lis):
        style_count = 0
        text = ''


# ================= FUNCTIONS =================
def functions(choice):

    def showall():
        tree.delete(*tree.get_children())
        my_cursor.execute("SELECT * FROM student")
        rows = my_cursor.fetchall()
        for row in rows:
            tree.insert('', 'end', values=row)

    # -------- ADD STUDENT --------
    if choice == 'Add Student':
        app = Toplevel()
        app.geometry('400x350')
        app.title('Add Student')

        Label(app, text='ID').grid(row=0, column=0)
        id_entry = Entry(app)
        id_entry.grid(row=0, column=1)

        Label(app, text='Name').grid(row=1, column=0)
        name_entry = Entry(app)
        name_entry.grid(row=1, column=1)

        Label(app, text='Gender').grid(row=2, column=0)
        gender_entry = Entry(app)
        gender_entry.grid(row=2, column=1)

        Label(app, text='Age').grid(row=3, column=0)
        age_entry = Entry(app)
        age_entry.grid(row=3, column=1)

        Label(app, text='DOB').grid(row=4, column=0)
        dob_entry = Entry(app)
        dob_entry.grid(row=4, column=1)

        Label(app, text='Class').grid(row=5, column=0)
        class_entry = Entry(app)
        class_entry.grid(row=5, column=1)

        def addstudent():
            try:
                my_cursor.execute(
                    "INSERT INTO student VALUES (?, ?, ?, ?, ?, ?)",
                    (id_entry.get(), name_entry.get(), gender_entry.get(),
                     age_entry.get(), dob_entry.get(), class_entry.get())
                )
                con.commit()
                messagebox.showinfo('Success', 'Student Added')
                app.destroy()
                showall()
            except Exception as e:
                messagebox.showerror('Error', f'{e}')

        Button(app, text='Add', command=addstudent).grid(row=6, columnspan=2)


    # -------- SEARCH --------
    elif choice == 'Search Students':
        searchapp = Toplevel()
        searchapp.geometry('400x350')

        Label(searchapp, text='Name').grid(row=0, column=0)
        name_entry = Entry(searchapp)
        name_entry.grid(row=0, column=1)

        def search():
            tree.delete(*tree.get_children())
            my_cursor.execute(
                "SELECT * FROM student WHERE Name LIKE ?",
                ('%' + name_entry.get() + '%',)
            )
            rows = my_cursor.fetchall()
            for row in rows:
                tree.insert('', 'end', values=row)
            searchapp.destroy()

        Button(searchapp, text='Search', command=search).grid(row=1, columnspan=2)


    # -------- DELETE --------
    elif choice == 'Delete Students':
        delapp = Toplevel()
        delapp.geometry('300x150')

        Label(delapp, text='Enter ID').pack()
        id_entry = Entry(delapp)
        id_entry.pack()

        def delete():
            my_cursor.execute("DELETE FROM student WHERE Id=?", (id_entry.get(),))
            con.commit()
            showall()
            delapp.destroy()

        Button(delapp, text='Delete', command=delete).pack()
    elif choice == 'Show Students':
        showall()


# =UI
topbar = CTkFrame(root)
topbar.pack(fill='x')

mainmenu = CTkOptionMenu(topbar,values=['Add Student', 'Search Students', 'Show Students', 'Delete Students'],command=functions,state='disabled')
mainmenu.pack(side=LEFT, padx=10)

style_label = CTkLabel(topbar, font=('arial', 30, 'bold'))
style_label.place(x=400)

database_button = CTkButton(topbar, text='Connect DB', command=connection)
database_button.pack(side=RIGHT, padx=10)

frame = Frame(root)
frame.pack(fill='both', expand=True)
treestyle=ttk.Style()
treestyle.configure('Treeview',font='Arial 15 ',background='lightblue',foreground='black',rowheight=30,anchor='center')
treestyle.configure("Treeview.Heading",font='Arial 15 bold',background='lightblue',foreground='black')
tree = ttk.Treeview(frame, columns=('Id', 'Name', 'Gender', 'Age', 'DOB', 'Class'), show='headings')

for col in ('Id', 'Name', 'Gender', 'Age', 'DOB', 'Class'):
    tree.heading(col, text=col)

tree.pack(fill='both', expand=True)

date_time_label = CTkLabel(root)
date_time_label.pack(anchor='e')

clock()
styling()

root.mainloop()