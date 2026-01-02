class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.reviews = []  
    def add_review(self, review):
        self.reviews.append(review)
    def count_reviews(self):
        return len(self.reviews)
    def display_reviews(self):
        print("Reviews:")
        for review in self.reviews:
            print("-", review)
book1 = Book("Python Basics", "Guido")
book1.add_review("Very helpful book")
book1.add_review("Easy to understand")
book1.add_review("Good for beginners")
book1.display_reviews()
print("Total reviews:", book1.count_reviews())
