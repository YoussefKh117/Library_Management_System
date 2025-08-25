import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
import os
from datetime import datetime

class Book:
    # Initialize book details in constructor
    def __init__(self ,title : str, author : str, genre : str, publication_year : int, rating : float = None , review : str = None):
        self.title = title
        self.author = author
        self.genre = genre
        self.publication_year = publication_year
        self.rating = rating
        self.review = review
        self.added_date = datetime.now().strftime("%Y-%m-%d %H:%M")
    # Convert book details to a dictionary
    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "author": self.author,
            "genre": self.genre,
            "publication_year": self.publication_year,
            "rating": self.rating,
            "review": self.review,
            "added_date": self.added_date
        }
    # Create a book instance from a dictionary (Load data from JSON file)
    @classmethod
    def from_dict(cls, data) -> 'Book':
        book = cls(
            data['title'],
            data['author'],
            data['genre'],
            data['publication_year'],
            data.get('rating'),
            data.get('review')
        )
        book.added_date = data.get('added_date', 'Unknown')
        return book
class Library:
    # Initialize the library
    def __init__(self):
        self.books = list()
        self.filename = r"D:\\Ai Course\\Tasks\\Project OOP\\library.json"
        self.load_library()
    # Add a book to the library and save to file
    def add_book(self,book : Book):
        self.books.append(book)
        self.save_library()
    # Remove a book from the library and save to file
    def remove_book(self, title : str) -> bool:
        for indx , book in enumerate(self.books):
            if book.title.lower() == title.lower():
                del self.books[indx]
                self.save_library()
                return True
        return False
    # Search for books in the library
    def search_books(self , search_key : str , search_by : str = "title"):
        result = list()
        search_key = search_key.lower()
        for book in self.books:
            if search_by == 'title' and search_key in book.title.lower():
                result.append(book)
            elif search_by == 'author' and search_key in book.author.lower():
                result.append(book)
            elif search_by == 'genre' and search_key in book.genre.lower():
                result.append(book)
        return result
    # Display all books in the library
    def display_books(self):
        return self.books
    # Save books to a JSON File       
    def save_library(self):
        try:
            with open(self.filename, 'w') as f:
                json.dump([book.to_dict() for book in self.books], f, indent=4)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save library: {e}")
    # Load books from a JSON file
    def load_library(self):
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r') as f:
                    data = json.load(f)
                    self.books = [Book.from_dict(item) for item in data]
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load library: {e}")
    # Get all Genres without repetition
    def get_genres(self):
        genres = set()
        for book in self.books:
            genres.add(book.genre)
        return list(genres)
#Start of Appliacation !
class LibraryApp:
    #Root -> Main window will be created in main
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Library Management System")
        self.root.geometry("900x700")
        self.root.minsize(300, 300)
        self.root.maxsize(1200, 900)
        self.root.configure(bg="#0FA2D8")
        try:
            self.root.iconbitmap(r"D:\\Ai Course\\Tasks\\Project OOP\\book_icon.ico")
        except:
            pass
        
        self.library = Library()
        
        # Color Section
        self.bg_color = "#0FA2D8"
        self.header_color = "#0a4694"
        self.button_color = "#0a4694"
        self.button_hover = "#2f3948"
        self.accent_color = "#2f3948"
        self.list_color = "#ffffff"
        
        # Create main frames
        self.header_frame = tk.Frame(root, bg=self.header_color, height=60)
        self.header_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.main_frame = tk.Frame(root, bg=self.bg_color)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Header
        self.header_label = tk.Label(self.header_frame, text="Library Management System", 
                                    bg=self.header_color, fg='white', font=('Arial', 18, 'bold'))
        #relx = 0.5 -> 50% X position (width) due to parent , same for rely
        self.header_label.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # Tab (add , view , search)
        self.tab_frame = tk.Frame(self.main_frame, bg=self.bg_color)
        #0 px from top and 10 px from bottom
        self.tab_frame.pack(pady=(0, 10))

        # Add button and its functionality as command
        # pack function allocate space for each instead of place u must add place manual
        self.add_tab_btn = tk.Button(self.tab_frame, text="Add Book", command=self.show_add_tab,
                                    bg=self.button_color, fg='white', font=('Arial', 10, 'bold'),
                                    relief=tk.FLAT, width=12, height=1)
        self.add_tab_btn.pack(side=tk.LEFT, padx=5)
        
        self.view_tab_btn = tk.Button(self.tab_frame, text="View Library", command=self.show_view_tab,
                                     bg=self.button_color, fg='white', font=('Arial', 10, 'bold'),
                                     relief=tk.FLAT, width=12, height=1)
        self.view_tab_btn.pack(side=tk.LEFT, padx=5)
        
        self.search_tab_btn = tk.Button(self.tab_frame, text="Search Books", command=self.show_search_tab,
                                       bg=self.button_color, fg='white', font=('Arial', 10, 'bold'),
                                       relief=tk.FLAT, width=12, height=1)
        self.search_tab_btn.pack(side=tk.LEFT, padx=5)
        
        # Content frame
        self.content_frame = tk.Frame(self.main_frame, bg=self.bg_color)
        self.content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Function For tabs
        self.setup_add_tab()
        self.setup_view_tab()
        self.setup_search_tab()
        
        # Show initial tab by default add tab
        self.show_add_tab()
        
        # Bind hover effects
        self.bind_hover_effects()
        
        # Load initial data
        self.reload_books()
    
    def bind_hover_effects(self):
        for btn in [self.add_tab_btn, self.view_tab_btn, self.search_tab_btn]:
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=self.button_hover))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=self.button_color))
    
    def show_add_tab(self):
        self.hide_tabs()
        self.add_frame.pack(fill=tk.BOTH, expand=True)
        self.add_tab_btn.config(bg=self.accent_color)
    
    def show_view_tab(self):
        self.hide_tabs()
        self.view_frame.pack(fill=tk.BOTH, expand=True)
        self.view_tab_btn.config(bg=self.accent_color)
        self.reload_books()
    
    def show_search_tab(self):
        self.hide_tabs()
        self.search_frame.pack(fill=tk.BOTH, expand=True)
        self.search_tab_btn.config(bg=self.accent_color)
    
    def hide_tabs(self):
        for btn in [self.add_tab_btn, self.view_tab_btn, self.search_tab_btn]:
            btn.config(bg=self.button_color)
        
        for frame in [self.add_frame, self.view_frame, self.search_frame]:
            # remove from display without delete it
            frame.pack_forget()
    
    def setup_add_tab(self):
        self.add_frame = tk.Frame(self.content_frame, bg=self.bg_color)

        # Form for adding books
        form_frame = tk.Frame(self.add_frame, bg=self.bg_color)
        form_frame.pack(pady=20, padx=30, fill=tk.X)
        
        tk.Label(form_frame, text="Title:", bg=self.bg_color, font=('Arial', 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.title_entry = tk.Entry(form_frame, width=40, font=('Arial', 10))
        self.title_entry.grid(row=0, column=1, padx=10, pady=5, sticky=tk.W)
        
        tk.Label(form_frame, text="Author:", bg=self.bg_color, font=('Arial', 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.author_entry = tk.Entry(form_frame, width=40, font=('Arial', 10))
        self.author_entry.grid(row=1, column=1, padx=10, pady=5, sticky=tk.W)
        
        tk.Label(form_frame, text="Genre:", bg=self.bg_color, font=('Arial', 10)).grid(row=2, column=0, sticky=tk.W, pady=5)
        self.genre_entry = tk.Entry(form_frame, width=40, font=('Arial', 10))
        self.genre_entry.grid(row=2, column=1, padx=10, pady=5, sticky=tk.W)
        
        tk.Label(form_frame, text="Publication Year:", bg=self.bg_color, font=('Arial', 10)).grid(row=3, column=0, sticky=tk.W, pady=5)
        self.year_entry = tk.Entry(form_frame, width=40, font=('Arial', 10))
        self.year_entry.grid(row=3, column=1, padx=10, pady=5, sticky=tk.W)
        
        tk.Label(form_frame, text="Rating (1-5):", bg=self.bg_color, font=('Arial', 10)).grid(row=4, column=0, sticky=tk.W, pady=5)
        self.rating_var = tk.StringVar()
        self.rating_combo = ttk.Combobox(form_frame, textvariable=self.rating_var, 
                                values=["", "1", "2", "3", "4", "5"], 
                                font=('Arial', 10), state='readonly', width=37)
        self.rating_combo.grid(row=4, column=1, padx=10, pady=5, sticky=tk.W)
        self.rating_combo.set('')

        tk.Label(form_frame, text="Review:", bg=self.bg_color, font=('Arial', 10)).grid(row=5, column=0, sticky=tk.NW, pady=5)
        self.review_text = scrolledtext.ScrolledText(form_frame, width=30, height=5, font=('Arial', 10))
        self.review_text.grid(row=5, column=1, padx=10, pady=5, sticky=tk.W)
        
        # Buttons
        button_frame = tk.Frame(self.add_frame, bg=self.bg_color)
        button_frame.pack(pady=10)
        
        add_btn = tk.Button(button_frame, text="Add Book", command=self.add_book,
                           bg=self.button_color, fg='white', font=('Arial', 10, 'bold'), width=12)
        add_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = tk.Button(button_frame, text="Clear Form", command=self.clear_form,
                             bg=self.button_color, fg='white', font=('Arial', 10, 'bold'), width=12)
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # hover effects
        add_btn.bind("<Enter>", lambda e: add_btn.config(bg=self.button_hover))
        add_btn.bind("<Leave>", lambda e: add_btn.config(bg=self.button_color))
        clear_btn.bind("<Enter>", lambda e: clear_btn.config(bg=self.button_hover))
        clear_btn.bind("<Leave>", lambda e: clear_btn.config(bg=self.button_color))
    
    def setup_view_tab(self):
        self.view_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        
        # Library display
        list_frame = tk.Frame(self.view_frame, bg=self.bg_color)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # canvas and scrollbar for the book list
        canvas = tk.Canvas(list_frame, bg=self.list_color, relief=tk.SUNKEN, bd=1)
        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL, command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas, bg=self.list_color)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Buttons and book details
        bottom_frame = tk.Frame(self.view_frame, bg=self.bg_color)
        bottom_frame.pack(fill=tk.X, padx=20, pady=10)
        
        remove_btn = tk.Button(bottom_frame, text="Remove Selected", command=self.remove_selected,
                              bg=self.button_color, fg='white', font=('Arial', 10, 'bold'), width=15)
        remove_btn.pack(side=tk.LEFT, padx=5)
        
        refresh_btn = tk.Button(bottom_frame, text="Refresh List", command=self.reload_books,
                               bg=self.button_color, fg='white', font=('Arial', 10, 'bold'), width=12)
        refresh_btn.pack(side=tk.LEFT, padx=5)
        
        # Book details frame
        detail_frame = tk.LabelFrame(bottom_frame, text="Book Details", bg=self.bg_color, 
                                    font=('Arial', 10, 'bold'))
        detail_frame.pack(side=tk.RIGHT, padx=10, pady=5, fill=tk.X, expand=True)
        
        self.detail_text = scrolledtext.ScrolledText(detail_frame, width=40, height=6, 
                                                    font=('Arial', 10), state=tk.DISABLED)
        self.detail_text.pack(padx=5, pady=5, fill=tk.BOTH, expand=True)
        
        # Bind hover effects
        remove_btn.bind("<Enter>", lambda e: remove_btn.config(bg=self.button_hover))
        remove_btn.bind("<Leave>", lambda e: remove_btn.config(bg=self.button_color))
        refresh_btn.bind("<Enter>", lambda e: refresh_btn.config(bg=self.button_hover))
        refresh_btn.bind("<Leave>", lambda e: refresh_btn.config(bg=self.button_color))
        
        # Store book frames for selection
        self.book_frames = []
    
    def setup_search_tab(self):
        self.search_frame = tk.Frame(self.content_frame, bg=self.bg_color)
        
        # Search interface
        search_frame = tk.Frame(self.search_frame, bg=self.bg_color)
        search_frame.pack(pady=20, padx=30, fill=tk.X)
        
        tk.Label(search_frame, text="Search:", bg=self.bg_color, font=('Arial', 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.search_entry = tk.Entry(search_frame, width=30, font=('Arial', 10))
        self.search_entry.grid(row=0, column=1, padx=10, pady=5, sticky=tk.W)
        
        tk.Label(search_frame, text="Search by:", bg=self.bg_color, font=('Arial', 10)).grid(row=0, column=2, sticky=tk.W, pady=5, padx=(20, 0))
        
        self.search_by = tk.StringVar(value="title")
        title_rb = tk.Radiobutton(search_frame, text="Title", variable=self.search_by, value="title", 
                                 bg=self.bg_color, font=('Arial', 10))
        title_rb.grid(row=0, column=3, sticky=tk.W, padx=5)
        
        author_rb = tk.Radiobutton(search_frame, text="Author", variable=self.search_by, value="author", 
                                  bg=self.bg_color, font=('Arial', 10))
        author_rb.grid(row=0, column=4, sticky=tk.W, padx=5)
        
        genre_rb = tk.Radiobutton(search_frame, text="Genre", variable=self.search_by, value="genre", 
                                 bg=self.bg_color, font=('Arial', 10))
        genre_rb.grid(row=0, column=5, sticky=tk.W, padx=5)
        
        search_btn = tk.Button(search_frame, text="Search", command=self.perform_search,
                              bg=self.button_color, fg='white', font=('Arial', 10, 'bold'), width=10)
        search_btn.grid(row=0, column=6, padx=10)
        
        # Results
        results_frame = tk.Frame(self.search_frame, bg=self.bg_color)
        results_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Create a canvas and scrollbar for search results
        results_canvas = tk.Canvas(results_frame, bg=self.list_color, relief=tk.SUNKEN, bd=1)
        results_scrollbar = tk.Scrollbar(results_frame, orient=tk.VERTICAL, command=results_canvas.yview)
        self.results_scrollable_frame = tk.Frame(results_canvas, bg=self.list_color)
        
        self.results_scrollable_frame.bind(
            "<Configure>",
            lambda e: results_canvas.configure(scrollregion=results_canvas.bbox("all"))
        )
        
        results_canvas.create_window((0, 0), window=self.results_scrollable_frame, anchor="nw")
        results_canvas.configure(yscrollcommand=results_scrollbar.set)
        
        results_canvas.pack(side="left", fill="both", expand=True)
        results_scrollbar.pack(side="right", fill="y")
        
        # Bind hover effects
        search_btn.bind("<Enter>", lambda e: search_btn.config(bg=self.button_hover))
        search_btn.bind("<Leave>", lambda e: search_btn.config(bg=self.button_color))
        
        # Store search result frames
        self.search_result_frames = []
    
    def add_book(self):
        title = self.title_entry.get().strip()
        author = self.author_entry.get().strip()
        genre = self.genre_entry.get().strip()
        year = self.year_entry.get().strip()
        
        # Get selected rating
        rating = self.rating_var.get().strip()
        
        review = self.review_text.get("1.0", tk.END).strip()
        
        # Validate inputs
        if not title or not author or not genre or not year:
            messagebox.showerror("Error", "Please fill in all required fields (Title, Author, Genre, Year)")
            return
        
        try:
            year = int(year)
            if year < 1000 or year > datetime.now().year:
                raise ValueError("Invalid year")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid publication year")
            return
        
        if rating and (not rating.isdigit() or int(rating) < 1 or int(rating) > 5):
            messagebox.showerror("Error", "Rating must be a number between 1 and 5")
            return
        
        # Create book and add to library
        book = Book(title, author, genre, year, rating if rating else None, review if review else None)
        self.library.add_book(book)
        
        messagebox.showinfo("Success", f"Book '{title}' added to library!")
        self.clear_form()
        self.reload_books()
    
    def clear_form(self):
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.genre_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        self.rating_var.set("")
        self.review_text.delete("1.0", tk.END)
    
    def reload_books(self):
        # Clear current book list
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        self.book_frames = []
        
        # Add books to scrollable frame
        for i, book in enumerate(self.library.display_books()):
            book_frame = tk.Frame(self.scrollable_frame, bg=self.list_color if i % 2 == 0 else '#f5f5f5')
            book_frame.pack(fill=tk.X, pady=1)
            
            # Book info
            info_label = tk.Label(book_frame, 
                                 text=f"{book.title} by {book.author} ({book.genre}, {book.publication_year})",
                                 bg=book_frame['bg'], font=('Arial', 10), anchor=tk.W)
            info_label.pack(fill=tk.X, padx=10, pady=5)
            
            # Store book
            book_frame.book = book
            
            # Bind click event
            book_frame.bind("<Button-1>", lambda e, bf=book_frame: self.on_book_click(bf))
            info_label.bind("<Button-1>", lambda e, bf=book_frame: self.on_book_click(bf))
            
            self.book_frames.append(book_frame)
        
        # Reset selection
        self.selected_book_frame = None
        self.detail_text.configure(state=tk.NORMAL)
        self.detail_text.delete("1.0", tk.END)
        self.detail_text.configure(state=tk.DISABLED)
    
    def on_book_click(self, book_frame):
        # Reset previous selection
        if self.selected_book_frame:
            self.selected_book_frame.config(bg=self.list_color)
        
        # Highlight selected book
        book_frame.config(bg='#d0e0f0')
        self.selected_book_frame = book_frame
        
        # Show book details
        self.show_book_details(book_frame.book)
    
    def remove_selected(self):
        if not self.selected_book_frame:
            messagebox.showwarning("Warning", "Please select a book to remove")
            return
        
        # Confirm deletion
        if messagebox.askyesno("Confirm", "Are you sure you want to remove the selected book?"):
            title = self.selected_book_frame.book.title
            if self.library.remove_book(title):
                messagebox.showinfo("Success", f"Book '{title}' removed from library")
                self.reload_books()
            else:
                messagebox.showerror("Error", "Failed to remove book")
    
    def show_book_details(self, book):
        self.detail_text.configure(state=tk.NORMAL)
        self.detail_text.delete("1.0", tk.END)
        
        details = f"Title: {book.title}\n"
        details += f"Author: {book.author}\n"
        details += f"Genre: {book.genre}\n"
        details += f"Publication Year: {book.publication_year}\n"
        details += f"Rating: {book.rating or 'Not rated'}\n"
        details += f"Added on: {book.added_date}\n\n"
        details += f"Review:\n{book.review or 'No review available'}"
        
        self.detail_text.insert(tk.END, details)
        self.detail_text.configure(state=tk.DISABLED)
    
    def perform_search(self):
        search_term = self.search_entry.get().strip()
        if not search_term:
            messagebox.showwarning("Warning", "Please enter a search term")
            return
        
        # Clear current search results
        for widget in self.results_scrollable_frame.winfo_children():
            widget.destroy()
        
        self.search_result_frames = []
        
        # Perform search
        results = self.library.search_books(search_term, self.search_by.get())
        
        if not results:
            no_results = tk.Label(self.results_scrollable_frame, 
                                 text="No books found matching your search criteria",
                                 bg=self.bg_color, font=('Arial', 10))
            no_results.pack(pady=20)
            return
        
        # Add results to scrollable frame
        for i, book in enumerate(results):
            result_frame = tk.Frame(self.results_scrollable_frame, 
                                   bg=self.list_color if i % 2 == 0 else '#f5f5f5')
            result_frame.pack(fill=tk.X, pady=1)
            
            # Book info
            info_label = tk.Label(result_frame, 
                                 text=f"{book.title} by {book.author} ({book.genre}, {book.publication_year})",
                                 bg=result_frame['bg'], font=('Arial', 10), anchor=tk.W)
            info_label.pack(fill=tk.X, padx=10, pady=5)
            
            # Store book reference
            result_frame.book = book
            
            # Bind click event
            result_frame.bind("<Button-1>", lambda e, bf=result_frame: self.on_search_result_click(bf))
            info_label.bind("<Button-1>", lambda e, bf=result_frame: self.on_search_result_click(bf))
            
            self.search_result_frames.append(result_frame)
    
    def on_search_result_click(self, result_frame):
        # Show book details in a messagebox
        self.show_book_details_popup(result_frame.book)
    
    def show_book_details_popup(self, book):
        details = f"Title: {book.title}\n"
        details += f"Author: {book.author}\n"
        details += f"Genre: {book.genre}\n"
        details += f"Publication Year: {book.publication_year}\n"
        details += f"Rating: {book.rating or 'Not rated'}\n"
        details += f"Added on: {book.added_date}\n\n"
        details += f"Review:\n{book.review or 'No review available'}"
        
        messagebox.showinfo("Book Details", details)

if __name__ == "__main__":
    root = tk.Tk()
    print(os.getcwd())
    app = LibraryApp(root)
    root.mainloop()