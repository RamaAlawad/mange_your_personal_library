import json
import os
from collections import Counter
import matplotlib.pyplot as plt
import pandas as pd
def add_book(library):
    title = input("Enter book title: ").strip()
    author = input("Enter book author: ").strip()
    category = input("Enter book category: ").strip()

    if not title or not author or not category:
        print("Error: All fields (title, author, category) are required!")
        return
    book = {
        'title': title,
        'author': author,
            'category': category
    }
    
    library.append(book)
    print(f"Successfully added '{title}' by {author} to the library!")


def save_library(library, filename='library.json'):
    try:
        with open(filename, 'w') as file:
            json.dump(library, file, indent=2)
        print(f"Library successfully saved to {filename}")
        print(f"Total books saved: {len(library)}")
        
    except PermissionError:
        print(f"Error: Permission denied. Cannot write to {filename}")
    except IOError as e:
        print(f"Error: Failed to save library - {e}")
    except Exception as e:
        print(f"Unexpected error while saving: {e}")


def load_library(filename='library.json'):    
    try:
        # Check if file exists
        if not os.path.exists(filename):
            print(f"File {filename} not found. Starting with empty library.")
            return []
        
        with open(filename, 'r') as file:
            library = json.load(file)
        
        # Validate loaded data structure
        if not isinstance(library, list):
            print("Error: Invalid library file format (not a list)")
            return []
        
        # Validate each book entry
        valid_books = []
        for i, book in enumerate(library):
            if isinstance(book, dict) and all(key in book for key in ['title', 'author', 'category']):
                valid_books.append(book)
            else:
                print(f"Warning: Skipped invalid book entry at position {i}")
        
        print(f"Library successfully loaded from {filename}")
        print(f"Total books loaded: {len(valid_books)}")
        return valid_books
        
    except FileNotFoundError:
        print(f"File {filename} not found. Starting with empty library.")
        return []
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format in {filename} - {e}")
        return []
    except PermissionError:
        print(f"Error: Permission denied. Cannot read {filename}")
        return []
    except Exception as e:
        print(f"Unexpected error while loading: {e}")
        return []


def visualize_library(library):
    if not library:
        print("No books in library to visualize.")
        return
    
    # Count books by category
    category_counts = Counter(book['category'] for book in library)
    
    # Find the longest category name for formatting
    max_category_length = max(len(category) for category in category_counts.keys()) if category_counts else 0
    
    print(f"Total books: {len(library)}")
    print(f"Categories: {len(category_counts)}")
    print("\nDistribution by category:")
    print("-" * (max_category_length + 20))
    
    # Sort categories alphabetically for consistent display
    for category in sorted(category_counts.keys()):
        count = category_counts[category]
        stars = '*' * count
        # Format with consistent spacing
        print(f"{category:<{max_category_length}} | {stars} ({count})")
    
    print("-" * (max_category_length + 20))
    
    #grafical visulization
    show_plot = input("\nShow simple bar chart? (y/n): ").strip().lower()
    if show_plot in ['y', 'yes']:
        try:
            # Create simple bar chart
            df = pd.DataFrame(library)
            category_data = df['category'].value_counts()
            
            plt.figure(figsize=(10, 6))
            category_data.plot(kind='bar', color='steelblue')
            plt.title('Books by Category')
            plt.xlabel('Category')
            plt.ylabel('Number of Books')
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()
            
        except ImportError:
            print("Need to install: pip install pandas matplotlib")
        except Exception as e:
            print(f"Plot error: {e}")


def display_library(library):
    if not library:
        print("No books in library.")
        return
    
    # Calculate column widths for formatting
    title_width = max(len(book['title']) for book in library)
    author_width = max(len(book['author']) for book in library)
    category_width = max(len(book['category']) for book in library)
    
    # Ensure minimum widths
    title_width = max(title_width, 5)
    author_width = max(author_width, 6)
    category_width = max(category_width, 8)
    
    # Print header
    header = f"{'Title':<{title_width}} | {'Author':<{author_width}} | {'Category':<{category_width}}"
    print(header)
    print("-" * len(header))
    
    # Print each book
    for book in library:
        print(f"{book['title']:<{title_width}} | {book['author']:<{author_width}} | {book['category']:<{category_width}}")
    
    print(f"\nTotal books: {len(library)}")

