# Ensure file exists so reading never throws an error
open("library.txt", "a").close()

while True:
    print("\n--- LIBRARY MENU ---")
    print("1. Add Book")
    print("2. Search Book")
    print("3. Generate Report")
    print("4. Exit")
    
    choice = input("Enter choice (1-4): ")

    
    
    
    # 1. ADD BOOK
    if choice == "1":
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        year = input("Enter Year: ")

        with open("library.txt", "a") as f:
            f.write(f"{title}|{author}|{year}\n")
        print("Book added successfully!")

    
    
    # 2. SEARCH BOOK
    elif choice == "2":
        query = input("Enter title or author to search: ").lower()
        found = False

        with open("library.txt", "r") as f:
            for line in f:
                title, author, year = line.strip().split("|")
                if query in title.lower() or query in author.lower():
                    print(f"Found: {title} by {author} ({year})")
                    found = True

        if not found:
            print("No matching books found.")

    
    
    
    # 3. GENERATE REPORT
    elif choice == "3":
        with open("library.txt", "r") as f:
            lines = f.readlines()

        # Step 1: Total books is simply the number of lines
        print("\n--- Library Report ---")
        print("Total books in catalogue:", len(lines))

        # Step 2: Ask which author to look for
        target_author = input("Enter author name for report: ").lower()
        
        # Step 3: Loop through each line and find matching books
        author_book_count = 0
        for line in lines:
            title, author, year = line.strip().split("|")
            
            if target_author in author.lower():
                print(f" - {title} ({year})")
                author_book_count = author_book_count + 1

    
    
    
        # Step 4: Display total books by that author
        print(f"Total books by {target_author.title()}: {author_book_count}")

    # 4. EXIT
    elif choice == "4":
        print("Exiting. Goodbye!")
        break

    else:
        print("Invalid choice, please enter 1, 2, 3, or 4.")