import tkinter as tk
from tkinter import messagebox
import mysql.connector
from mysql.connector import Error
from PIL import Image, ImageTk

def connect_to_db():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='tv_show_tracker',
            user='root',
            password='password'
        )
        if connection.is_connected():
            return connection
    except Error as e:
        messagebox.showerror("Database Connection Error", f"Error: {e}")
        return None

class TVShowTrackerApp:

    def __init__(self, root):
        self.root = root
        self.root.title("TV Show Tracker Management System")
        self.root.geometry("800x600")

        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        self.genre_frame = tk.Frame(self.root)
        self.channel_frame = tk.Frame(self.root)

        self.create_genre_button()
        self.create_channel_buttons()

    def create_genre_button(self):
        self.image_path = "Image1.jpeg"  # Update with your image path
        self.image = Image.open(self.image_path)
        self.image = self.image.resize((800, 600), Image.BICUBIC)
        self.bg_image = ImageTk.PhotoImage(self.image)

        # Create a label to display the image
        self.image_label = tk.Label(self.main_frame, image=self.bg_image)
        self.image_label.image = self.bg_image  # Keep a reference to avoid garbage collection
        self.image_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.add_heading(self.main_frame)

        tk.Button(self.main_frame, text="Genre", command=self.show_genre_frame, bg='white', fg='black',
                  font=('Helvetica', 21, 'bold'), padx=15, pady=9).place(x=310, y=200)

        tk.Button(self.main_frame, text="Find Show", command=self.find_show, bg='white', fg='black',
                  font=('Helvetica', 21, 'bold'), padx=15, pady=9).place(x=280, y=280)

    def show_genre_frame(self):
        self.main_frame.pack_forget()
        self.genre_frame.pack(fill=tk.BOTH, expand=True)

    def create_channel_buttons(self):
        self.image_path = r"Image2.jpeg"  # Update the path accordingly

        self.image = Image.open(self.image_path)
        self.image = self.image.resize((800, 600), Image.BICUBIC)
        self.bg_image = ImageTk.PhotoImage(self.image)
        self.label = tk.Label(self.genre_frame, image=self.bg_image)
        self.label.place(x=0, y=0, relwidth=1, relheight=1)

        self.add_heading(self.genre_frame)

        tk.Button(self.genre_frame, text="ENTERTAINMENT", command=self.show_entertainment, bg='white', fg='black',
                  font=('Helvetica', 15, 'bold')).place(x=310, y=240)
        tk.Button(self.genre_frame, text="KIDS CHANNEL", command=self.show_kids_channel, bg='white', fg='black',
                  font=('Helvetica', 15, 'bold')).place(x=310, y=310)
        tk.Button(self.genre_frame, text="SPORTS CHANNEL", command=self.show_sports_channel, bg='white', fg='black',
                  font=('Helvetica', 15, 'bold')).place(x=310, y=380)
        tk.Button(self.genre_frame, text="NEWS CHANNEL", command=self.show_news_channel, bg='white', fg='black',
                  font=('Helvetica', 15, 'bold')).place(x=310, y=450)

    def show_entertainment(self):
        self.show_channel_frame("entertainment")

    def show_kids_channel(self):
        self.show_channel_frame("kids_channel")

    def show_sports_channel(self):
        self.show_channel_frame("sports_channel")

    def show_news_channel(self):
        self.show_channel_frame("news_channel")

    def show_channel_frame(self, table_name):
        self.genre_frame.pack_forget()
        self.channel_frame.pack(fill=tk.BOTH, expand=True)
        self.create_show_form(table_name)

    def create_show_form(self, table_name):
        self.clear_form()

        self.image_path = "Image3.png"  # Update with your image path
        self.image = Image.open(self.image_path)
        self.image = self.image.resize((902, 601), Image.BICUBIC)
        self.bg_image = ImageTk.PhotoImage(self.image)

        # Create a label to display the image
        self.image_label = tk.Label(self.channel_frame, image=self.bg_image)
        self.image_label.image = self.bg_image  # Keep a reference to avoid garbage collection
        self.image_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.add_heading(self.channel_frame)

        tk.Label(self.channel_frame, text="Show ID:", bg='white', fg='black', font=('Helvetica', 10,'bold')).place(x=290, y=170)
        self.showid_entry = tk.Entry(self.channel_frame, bg='white', fg='black', font=('Helvetica', 10,'bold'))
        self.showid_entry.place(x=390, y=170)

        tk.Label(self.channel_frame, text="Show Name:", bg='white', fg='black', font=('Helvetica', 10,'bold')).place(x=290, y=210)
        self.showname_entry = tk.Entry(self.channel_frame, bg='white', fg='black', font=('Helvetica', 10,'bold'))
        self.showname_entry.place(x=390, y=210)

        tk.Label(self.channel_frame, text="Channel:", bg='white', fg='black', font=('Helvetica', 10,'bold')).place(x=290, y=250)
        self.channel_entry = tk.Entry(self.channel_frame, bg='white', fg='black', font=('Helvetica', 10,'bold'))
        self.channel_entry.place(x=390, y=250)

        tk.Label(self.channel_frame, text="Air Time:", bg='white', fg='black', font=('Helvetica', 10,'bold')).place(x=290, y=290)
        self.airtime_entry = tk.Entry(self.channel_frame, bg='white', fg='black', font=('Helvetica', 10,'bold'))
        self.airtime_entry.place(x=390, y=290)

        tk.Label(self.channel_frame, text="Description:", bg='white', fg='black', font=('Helvetica', 10,'bold')).place(x=290, y=330)
        self.description_entry = tk.Entry(self.channel_frame, bg='white', fg='black', font=('Helvetica', 10,'bold'))
        self.description_entry.place(x=390, y=330)

        tk.Button(self.channel_frame, text="Add Show", command=lambda: self.add_show(table_name), bg='white', fg='black',
                  font=('Helvetica', 12, 'bold')).place(x=250, y=390)
        tk.Button(self.channel_frame, text="Update Show", command=lambda: self.update_show(table_name), bg='white', fg='black',
                  font=('Helvetica', 12, 'bold')).place(x=365, y=390)
        tk.Button(self.channel_frame, text="Delete Show", command=lambda: self.delete_show(table_name), bg='white', fg='black',
                  font=('Helvetica', 12, 'bold')).place(x=500, y=390)

    def clear_form(self):
        for widget in self.channel_frame.winfo_children():
            widget.destroy()

    def add_heading(self, frame):
        tk.Label(frame, text="TV Show Management", bg='white', fg='black',
                 font=('Helvetica', 24, 'bold')).pack(pady=19)

    def find_show(self):
        self.find_show_window = tk.Toplevel(self.root)
        self.find_show_window.title("Find Show")
        self.find_show_window.geometry("400x200")

        tk.Label(self.find_show_window, text="Enter Show Name:", font=('Helvetica', 14)).pack(pady=10)
        self.showname_find_entry = tk.Entry(self.find_show_window, font=('Helvetica', 14))
        self.showname_find_entry.pack(pady=5)
        tk.Button(self.find_show_window, text="Find", command=self.find_show_in_db, font=('Helvetica', 14)).pack(pady=10)

    def find_show_in_db(self):
        show_name = self.showname_find_entry.get()
        if show_name:
            connection = connect_to_db()
            if connection:
                cursor = connection.cursor()
                try:
                    query = "SELECT show_name, air_time, description FROM entertainment WHERE show_name = %s"
                    cursor.execute(query, (show_name,))
                    result = cursor.fetchone()
                    if result:
                        messagebox.showinfo("Show Found", f"Show: {result[0]}\nAir Time: {result[1]}\nDescription: {result[2]}")
                    else:
                        messagebox.showerror("Not Found", "No show found with that name.")
                except Error as e:
                    messagebox.showerror("Error", f"Error: {e}")
                finally:
                    cursor.close()
                    connection.close()
        else:
            messagebox.showerror("Error", "Please enter a show name")

    def add_show(self, table_name):
        show_id = self.showid_entry.get()
        show_name = self.showname_entry.get()
        channel = self.channel_entry.get()
        air_time = self.airtime_entry.get()
        description = self.description_entry.get()
        if show_id and show_name and channel and air_time and description:
            connection = connect_to_db()
            if connection:
                cursor = connection.cursor()
                try:
                    cursor.execute(f"INSERT INTO {table_name} (show_id, show_name, channel, air_time, description) VALUES (%s, %s, %s, %s, %s)",
                                   (show_id, show_name, channel, air_time, description))
                    connection.commit()
                    messagebox.showinfo("Success", "Show added successfully!")
                except Error as e:
                    messagebox.showerror("Error", f"Error: {e}")
                finally:
                    cursor.close()
                    connection.close()
        else:
            messagebox.showerror("Error", "Please fill in all fields")

    def update_show(self, table_name):
        show_id = self.showid_entry.get()
        show_name = self.showname_entry.get()
        channel = self.channel_entry.get()
        air_time = self.airtime_entry.get()
        description = self.description_entry.get()
        if show_id and show_name and channel and air_time and description:
            connection = connect_to_db()
            if connection:
                cursor = connection.cursor()
                try:
                    cursor.execute(f"UPDATE {table_name} SET show_name=%s, channel=%s, air_time=%s, description=%s WHERE show_id=%s",
                                   (show_name, channel, air_time, description, show_id))
                    connection.commit()
                    messagebox.showinfo("Success", "Show updated successfully!")
                except Error as e:
                    messagebox.showerror("Error", f"Error: {e}")
                finally:
                    cursor.close()
                    connection.close()
        else:
            messagebox.showerror("Error", "Please fill in all fields")

    def delete_show(self, table_name):
        show_id = self.showid_entry.get()
        if show_id:
            connection = connect_to_db()
            if connection:
                cursor = connection.cursor()
                try:
                    cursor.execute(f"DELETE FROM {table_name} WHERE show_id=%s", (show_id,))
                    connection.commit()
                    messagebox.showinfo("Success", "Show deleted successfully!")
                except Error as e:
                    messagebox.showerror("Error", f"Error: {e}")
                finally:
                    cursor.close()
                    connection.close()
        else:
            messagebox.showerror("Error", "Please enter a Show ID")

if __name__ == "__main__":
    root = tk.Tk()
    app = TVShowTrackerApp(root)
    root.mainloop()
