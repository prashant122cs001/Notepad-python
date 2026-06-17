#import tkinter for crating Gui application
import tkinter as tk
from tkinter import filedialog, messagebox
#main window code
root=tk.Tk()
root.title("NOTEPAD")
root.geometry("600x400")
#create text area
text=tk.Text(
    root,wrap=tk.WORD,font=("helvetica",12)
)
text.pack(expand=True,fill=tk.BOTH)
#function 1
def new_file():
    text.delete(1.0,tk.END)
#function 2
def open_file():
    file_path=filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text files","*.txt"),("All files","*.*")]
        )
    if file_path:
        #open selected file and insert its content into the text area
        text.delete(1.0,tk.END)
        with open(file_path,"r") as file:
            text.insert(tk.END,file.read()) 
#function 3
def save_file():
    file_path=filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files","*.txt"),("All files","*.*")]
        )
    if file_path:
        with open(file_path,"w") as file:
            file.write(text.get(1.0,tk.END))   
    messagebox.showinfo("Save","File saved successfully!")
    #create menu bar
menu_bar=tk.Menu(root)
root.config(menu=menu_bar)
file_menu=tk.Menu(menu_bar)
#add file menu
menu_bar.add_cascade(label="File",menu=file_menu)
file_menu.add_command(label="New",command=new_file)
file_menu.add_separator() # add a separator line
file_menu.add_command(label="Open",command=open_file)        
file_menu.add_command(label="Save",command=save_file)
file_menu.add_command(label="Exit",command=root.quit)

# start and keep the window open
root.mainloop()