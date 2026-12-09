import sqlite3
from tkinter import *
from tkinter import messagebox

class LibrarySystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Nexus Library Management v2.0")
        self.root.geometry("650x450")
        self.root.configure(padx=20, pady=20)
        
        self.conn = sqlite3.connect("library_pro.db")
        self.cur = self.conn.cursor()
        self.cur.execute("CREATE TABLE IF NOT EXISTS book (id INTEGER PRIMARY KEY, title TEXT, author TEXT, year INTEGER, isbn INTEGER)")
        self.conn.commit()

        # UI Variables
        self.title_var = StringVar()
        self.author_var = StringVar()
        self.year_var = StringVar()
        self.isbn_var = StringVar()
        self.selected_row = None 

        self.setup_ui()

    def setup_ui(self):
        top_frame = Frame(self.root)
        top_frame.pack(side=TOP, fill=X, pady=(0, 10))

        fields = [("Title", self.title_var, 0, 0), ("Author", self.author_var, 0, 2),
                  ("Year", self.year_var, 1, 0), ("ISBN", self.isbn_var, 1, 2)]

        for label, var, r, c in fields:
            Label(top_frame, text=label, font=('Arial', 10, 'bold')).grid(row=r, column=c, padx=10, pady=5, sticky=W)
            Entry(top_frame, textvariable=var, width=20).grid(row=r, column=c+1, padx=5, pady=5)

        mid_frame = Frame(self.root)
        mid_frame.pack(pady=10, fill=BOTH, expand=True)

        self.listbox = Listbox(mid_frame, font=('Courier', 10), selectmode=SINGLE)
        self.listbox.pack(side=LEFT, fill=BOTH, expand=True)
        self.listbox.bind('<<ListboxSelect>>', self.fill_fields)

        scrollbar = Scrollbar(mid_frame)
        scrollbar.pack(side=RIGHT, fill=Y)
        self.listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.listbox.yview)
        btn_frame = Frame(self.root)
        btn_frame.pack(side=BOTTOM, fill=X, pady=(10, 0))

        actions = [("View All", self.view_all), ("Search", self.search_books), 
                   ("Add Book", self.add_book), ("Update", self.update_book), 
                   ("Delete", self.delete_book), ("Exit", self.root.destroy)]

        for i, (text, cmd) in enumerate(actions):
            Button(btn_frame, text=text, width=12, command=cmd).grid(row=0, column=i, padx=5, pady=5)
            btn_frame.grid_columnconfigure(i, weight=1)


    def fill_fields(self, event):
        try:
            index = self.listbox.curselection()
            self.selected_row = self.listbox.get(index)
            self.title_var.set("")
            self.author_var.set("")
            self.year_var.set("")
            self.isbn_var.set("")
            self.title_var.set(self.selected_row[1])
            self.author_var.set(self.selected_row[2])
            self.year_var.set(str(self.selected_row[3])) 
            self.isbn_var.set(str(self.selected_row[4])) 

        except IndexError:
            pass
        except Exception as e:
            messagebox.showerror("Error filling fields", f"An error occurred: {e}")

    def view_all(self):
        self.listbox.delete(0, END)
        self.cur.execute("SELECT * FROM book")
        for row in self.cur.fetchall():
            self.listbox.insert(END, row)

    def add_book(self):
        try:
            year = int(self.year_var.get())
            isbn = int(self.isbn_var.get())
            self.cur.execute("INSERT INTO book VALUES (NULL,?,?,?,?)", 
                            (self.title_var.get(), self.author_var.get(), year, isbn))
            self.conn.commit()
            self.view_all()
            messagebox.showinfo("Success", "Book added successfully!")
        except ValueError:
            messagebox.showerror("Error", "Year and ISBN must be valid numbers.")

    def search_books(self):
        self.listbox.delete(0, END)
        year_val = self.year_var.get()
        isbn_val = self.isbn_var.get()
        
        self.cur.execute("SELECT * FROM book WHERE title LIKE ? OR author LIKE ? OR CAST(year AS TEXT) LIKE ? OR CAST(isbn AS TEXT) LIKE ?", 
                        ('%' + self.title_var.get() + '%', 
                         '%' + self.author_var.get() + '%', 
                         '%' + year_val + '%', 
                         '%' + isbn_val + '%'))
        for row in self.cur.fetchall():
            self.listbox.insert(END, row)

    def delete_book(self):
        if self.selected_row:
            book_id = self.selected_row[0] 
            self.cur.execute("DELETE FROM book WHERE id=?", (book_id,))
            self.conn.commit()
            self.view_all()
            self.selected_row = None
            messagebox.showinfo("Success", "Book deleted.")
        else:
            messagebox.showwarning("Warning", "Please select a book to delete.")

    def update_book(self):
        if self.selected_row:
            try:
                book_id = self.selected_row[0]
                year = int(self.year_var.get())
                isbn = int(self.isbn_var.get())
                self.cur.execute("UPDATE book SET title=?, author=?, year=?, isbn=? WHERE id=?", 
                                (self.title_var.get(), self.author_var.get(), year, isbn, book_id))
                self.conn.commit()
                self.view_all()
                messagebox.showinfo("Success", "Book updated successfully!")
            except ValueError:
                messagebox.showerror("Error", "Year and ISBN must be valid numbers.")
        else:
            messagebox.showwarning("Warning", "Please select a book to update.")

if __name__ == "__main__":
    root = Tk()
    app = LibrarySystem(root)
    root.mainloop()
