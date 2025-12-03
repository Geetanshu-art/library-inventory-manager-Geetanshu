def show_books(books):
    for b in books:
        print(f" - {b}")

def main():
    books = ["Python Basics", "The Art of Being Alone", "dark Psychology & Manipulation", "The Book Thief", "The Ritual", "Bed Of Roses", "Into The Dark", "The Predator" ]

    try:
        print("Available Books:")
        show_books(books)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
