class Book:
    def __init__(self, name, author, year):
        self.name = name
        self.author = author
        self.year = year
        self.status = "available"   

    def issue(self):
        if self.status == "issued":
            return f"Book '{self.name}' is already issued."
        self.status = "issued"
        return f"Book '{self.name}' has been issued."

    def return_book(self):
        if self.status == "available":
            return f"Book '{self.name}' was not issued."
        self.status = "available"
        return f"Book '{self.name}' returned successfully."

    def is_available(self):
        return self.status == "available"

    def info(self):
        return f"{self.name} | {self.author} | {self.year} | Status: {self.status}"

    def to_dict(self):
        return {
            "name": self.name,
            "author": self.author,
            "year": self.year,
            "status": self.status
        }
