class Publication:
    def __init__(self, title, author):
        self.__title = title
        self.__author = author

    # getters
    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author

    # setters
    def set_title(self, updated_title):
        self.__title = updated_title

    def set_author(self, updated_author):
        self.__author = updated_author

    def display_info(self):
        print("Title:", self.__title)
        print("Author:", self.__author)


class Book(Publication):
    def __init__(self, title, author, page_count):
        super().__init__(title, author)
        self.__number_of_pages = 0
        self.set_number_of_pages(page_count)

    def get_number_of_pages(self):
        return self.__number_of_pages

    def set_number_of_pages(self, new_page_count):
        if new_page_count > 0:
            self.__number_of_pages = new_page_count
        else:
            print("The number of pages must be positive.")

    def display_info(self):
        super().display_info()
        print("Number of Pages:", self.__number_of_pages)

class Magazine(Publication):
    def __init__(self, title, author, issue):
        super().__init__(title, author)
        self.__issue_number = 0
        self.set_issue_number(issue)

    def get_issue_number(self):
        return self.__issue_number

    def set_issue_number(self, updated_issue):
        if updated_issue > 0:
            self.__issue_number = updated_issue
        else:
            print("The issue number must be positive.")

    def display_info(self):
        super().display_info()
        print("Issue Number:", self.__issue_number)


pub_one = Publication("The Art of Reading", "M. Santos")
pub_two = Publication("Science Today", "J. Reyes")

book_one = Book("The Hobbit", "J.R.R. Tolkien", 310)
book_two = Book("Noli Me Tangere", "Jose Rizal", 480)

mag_one = Magazine("National Geographic", "Various Authors", 202)
mag_two = Magazine("Science Monthly", "Editorial Team", 15)


print("----- PUBLICATIONS -----")
pub_one.display_info()
print()
pub_two.display_info()

print("\n----- BOOKS -----")
book_one.display_info()
print()
book_two.display_info()

print("\n----- MAGAZINES -----")
mag_one.display_info()
print()
mag_two.display_info()
