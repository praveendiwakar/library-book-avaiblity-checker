books = ['harry potter', 'famouse five', 'powerless', 'reckless', 'fearless']

copy_counts    = [ 4, 0, 6, 3, 2]

library = {book: copy for book, copy in zip(books,copy_counts)}
print ("library :", library)

available_books = [book for book in books if library[book] > 0]
print("available books :", available_books)

chosen_book = input("which book would u like to borrow? : ")
if chosen_book not in library or library[chosen_book] == 0:
    print(chosen_book, "is not in stock")
    exit()

late_fees = [5, 8, 4, 6, 7]
extra_fee = int(input("Enter the extra library fee to add to every book: "))

updated_fees = list(map(lambda fee: fee + extra_fee, late_fees))
print("Updated Late Fees:", updated_fees)


book_index = books.index(chosen_book)
chosen_fee = updated_fees[book_index]
print('Late fee for', chosen_book, 'after update:', chosen_fee)


library[chosen_book] = library[chosen_book] - 1
print(chosen_book, "borrowed! Remaining copies:", library[chosen_book])

print("===== LIBRARY BOOK AVAILABILITY CHECKER =====")
print("book borrowed:", chosen_book)
print("late fee:", chosen_fee)
print("updated library stock:", library)




