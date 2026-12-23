class lib:
    def _init_(self,book_name,author,avail_cpy):
        self.__book_name = book_name
        self.__author = author
        self.__avail_cpy = avail_cpy
    def borrow_book(self):
        if self.__avail_cpy > 0:
            self.__avail_cpy -=1
            print(f"You have Borrowed {self.__book_name}")
        else:
            print(f"Sorry, {self.__book_name} is currently out of stock..................")
    def return_book(self):
        self.__avail_cpy +=1
        print(f"Thank You for returning {self.__book_name}......")
    def get_avail_cpy(self):
        return self.__avail_cpy
b1 = lib("Alchemist","Russo daniel",2)
print("Available copies :",b1.get_avail_cpy())
while True:
    print("\n--- Library Menu ---")
    print("1. Borrow Book")
    print("2. Return Book")
    print("3. Exit")
    choice = input("Enter your choice (1/2/3): ")
    if choice == "1":
        b1.borrow_book()
        print("Available copies:", b1.get_avail_cpy())
    elif choice == "2":
        b1.return_book()
        print("Available copies:", b1.get_avail_cpy())
    elif choice == "3":
        print("Exiting Library System..................")
        break
    else:
        print("Invalid choice! Please enter 1, 2, or 3.")