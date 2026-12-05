library = []

b_k = input("Enter the name of a book you own: ")
library.append(b_k)

b_k = input("Enter the name of another book you own (or press Enter to skip): ")
if b_k:
    library.append(b_k)
print("Your library:", library)

wishlist = []

b_future = input("Enter the name of a book you wish to have in the future: ")
wishlist.append(b_future)

b_future = input("Enter the name of a book you wish to have in the future (or press Enter to skip): ")
if b_future:
    wishlist.append(b_future)
print(f"Your wishlist: {wishlist}")

give_book = input("Enter the name of a book from your wishlist you want to add to your library (or press Enter to skip): ")
if give_book in wishlist:
    library.append(give_book)
    wishlist.remove(give_book)
print(f"Updated library: {library}")
print(f"Updated wishlist: {wishlist}")

donate_book = input("Enter the name of a book from your library you wish to donate (or press Enter to skip): ")
if donate_book in library:
    library.remove(donate_book)
print(f"Final library after donations: {library}")
