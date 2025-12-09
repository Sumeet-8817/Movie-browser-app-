import tkinter as tk
from tkinter import messagebox
import json
import os

MOVIE_FILE = "movies.txt"

def load_movies():
    if os.path.exists(MOVIE_FILE):
        with open(MOVIE_FILE, "r") as f:
            return json.load(f)
    return []

def save_movies(movies):
    with open(MOVIE_FILE, "w") as f:
        json.dump(movies, f)

movies = load_movies()

def show_movies():
    movie_list.delete(0, tk.END)
    for m in movies:
        movie_list.insert(tk.END, f"{m['title']} ({m['year']})")

def search_movie():
    query = search_entry.get().lower()
    movie_list.delete(0, tk.END)

    found = False
    for m in movies:
        if query in m["title"].lower():
            movie_list.insert(tk.END, f"{m['title']} ({m['year']})")
            found = True

    if not found:
        movie_list.insert(tk.END, "No movie found.")

def add_movie():
    title = title_entry.get().strip()
    year = year_entry.get().strip()

    if not title or not year:
        messagebox.showwarning("Error", "Enter both title and year")
        return

    movies.append({"title": title, "year": year})
    save_movies(movies)
    title_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)

    show_movies()
    messagebox.showinfo("Success", "Movie added!")


def delete_movie():
    selected = movie_list.curselection()
    if not selected:
        messagebox.showwarning("Error", "Select a movie to delete")
        return

    index = selected[0]
    movie_text = movie_list.get(index)

    if messagebox.askyesno("Confirm Delete", f"Delete '{movie_text}'?"):
        del movies[index]
        save_movies(movies)
        show_movies()
        messagebox.showinfo("Deleted", "Movie deleted successfully!")

root = tk.Tk()
root.title("Movie Browser App")
root.geometry("400x500")


tk.Label(root, text="Search Movie:").pack()
search_entry = tk.Entry(root, width=30)
search_entry.pack()

tk.Button(root, text="Search", command=search_movie).pack()

movie_list = tk.Listbox(root, width=50, height=15)
movie_list.pack(pady=10)

tk.Label(root, text="Add New Movie").pack()

title_entry = tk.Entry(root, width=30)
title_entry.pack()
title_entry.insert(0, "Movie Title")

year_entry = tk.Entry(root, width=30)
year_entry.pack()
year_entry.insert(0, "Year")

tk.Button(root, text="Add Movie", command=add_movie).pack(pady=5)

tk.Button(root, text="Delete Selected Movie", command=delete_movie, fg="red").pack(pady=10)

show_movies()

root.mainloop()
