import tkinter as tk
import random

quotes=[
    {"text":"Believe you can and you're halfway there.","author":"Theodore Roosevelt"},
    {"text":"Success is not final,failur is not fatal.","author":"winston churchill"},
    {"text":"do what you can withh with what you have.","author":"Theodore Roosevelt"},
    {"text":"dream big and dare to fail.","author":"Norman vaughan"},
    {"text":"stay hungry,stay foolish.","author":"steve jobs"}
    ]
def show_random_quote():
    quote=random.choice(quotes)
    quote_label.config(text=f"-{quote['text']}")
    author_label.config(text=f"-{quote['author']}")
root=tk.Tk()
root.title("Random Quote Generator")
root.geometry("400x300")

quote_label=tk.Label(root,text="click the button to see a quote",wraplength=350,font=("Ariel",14),justify="center")
quote_label.pack(pady=40)
author_label=tk.Label(root,text="",font=("Arial",12,"italic"))
author_label.pack(pady=10)

new_quote_button=tk.Button(root,text="New quote",command=show_random_quote)
new_quote_button.pack(pady=20)

root.mainloop()
                          
    
    
