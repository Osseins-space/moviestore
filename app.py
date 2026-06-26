from data import add_movies, display_movies, search_movies,search_by_genre, update_movies, delete_movies


def show_menu():
    print("\n==== ABC MOVIE STORE ====")
    print("1. ADD A MOVIE")
    print("2. DISPLAY MOVIES")
    print("3. SEARCH MOVIES")
    print("4. SEARCH MOVIES BY GENRE")
    print("5. UPDATE MOVIES")
    print("6. DELETE MOVIES")
    print("7. QUIT")

def main():

    while True:
        show_menu()

        choice = input("Enter Your Choice (1-7): ")

        if choice == "1":
            title = input("Enter the title of the movie: ")
            genre = input("Enter the genre of the movie: ")
            price = float(input("Enter the price of the movie: "))
            quantity = int(input("Enter the quantity in stock: "))

            add_movies(title, genre, price, quantity)

        elif choice == "2":
            display_movies()

        elif choice == "3":
            title = input("Enter the title of the movie to search: ")
            search_movies(title)
            
        elif choice == "4":
            genre = input("Enter the genre of the movie to search: ")
            search_by_genre(genre)

        elif choice == "5":
            title = input("Enter the title of the movie to update: ")
            new_title = input("Enter the new title: ")
            new_genre = input("Enter the new genre: ")
            new_price = float(input("Enter the new price: "))
            new_quantity = int(input("Enter the new quantity: "))

            update_movies(
                title,
                new_title,
                new_genre,
                new_price,
                new_quantity
            )

        elif choice == "6":
            title = input("Enter the title of the movie to delete: ")
            delete_movies(title)

        elif choice == "7":
            print("THANK YOU AND GOODBYE 😊👋")
            break

        else:
            print("INVALID CHOICE. CHOOSE A NUMBER BETWEEN 1 AND 7.")

main()