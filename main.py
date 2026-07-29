from datetime import datetime

while True:

    print("\n========== Voice Notes Summarizer ==========")
    print("1. Add Note")
    print("2. View Notes")
    print("3. Search Note")
    print("4. Delete Note")
    print("5. Edit Note")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # ---------------- ADD NOTE ----------------

    if choice == "1":

        note = input("Enter your note: ")

        print("\nChoose Category")
        print("1. Work")
        print("2. Study")
        print("3. Personal")

        category_choice = input("Enter category: ")

        if category_choice == "1":
            category = "Work"
        elif category_choice == "2":
            category = "Study"
        elif category_choice == "3":
            category = "Personal"
        else:
            category = "General"

        print("\nChoose Priority")
        print("1. High")
        print("2. Medium")
        print("3. Low")

        priority_choice = input("Enter priority: ")

        if priority_choice == "1":
            priority = "High"
        elif priority_choice == "2":
            priority = "Medium"
        elif priority_choice == "3":
            priority = "Low"
        else:
            priority = "Medium"

        current_time = datetime.now()
        formatted_time = current_time.strftime("%d-%m-%Y %I:%M %p")

        with open("notes.txt", "a") as file:
            file.write(f"[{formatted_time}] [{category}] [{priority}] {note}\n")

        print("✅ Note Added Successfully!")

    # ---------------- VIEW NOTE ----------------

    elif choice == "2":

        try:

            with open("notes.txt", "r") as file:
                notes = file.readlines()

            if len(notes) == 0:
                print("No Notes Available")

            else:

                print("\n----------- Notes -----------")

                for i, note in enumerate(notes, start=1):
                    print(f"{i}. {note.strip()}")

        except FileNotFoundError:
            print("No Notes Found")

    # ---------------- SEARCH ----------------

    elif choice == "3":

        keyword = input("Enter keyword: ")

        try:

            with open("notes.txt", "r") as file:
                notes = file.readlines()

            found = False

            for i, note in enumerate(notes, start=1):

                if keyword.lower() in note.lower():
                    print(f"{i}. {note.strip()}")
                    found = True

            if not found:
                print("No Matching Notes Found")

        except FileNotFoundError:
            print("No Notes Found")

    # ---------------- DELETE ----------------

    elif choice == "4":

        try:

            with open("notes.txt", "r") as file:
                notes = file.readlines()

            if len(notes) == 0:
                print("No Notes Available")
                continue

            print("\n----------- Notes -----------")

            for i, note in enumerate(notes, start=1):
                print(f"{i}. {note.strip()}")

            delete_num = int(input("Enter Note Number to Delete: "))

            if 1 <= delete_num <= len(notes):

                notes.pop(delete_num - 1)

                with open("notes.txt", "w") as file:
                    file.writelines(notes)

                print("✅ Note Deleted Successfully!")

            else:
                print("Invalid Note Number")

        except FileNotFoundError:
            print("No Notes Found")

        except ValueError:
            print("Enter Numbers Only")

    # ---------------- EDIT ----------------

    elif choice == "5":

        try:

            with open("notes.txt", "r") as file:
                notes = file.readlines()

            if len(notes) == 0:
                print("No Notes Available")
                continue

            print("\n----------- Notes -----------")

            for i, note in enumerate(notes, start=1):
                print(f"{i}. {note.strip()}")

            edit_num = int(input("Enter Note Number to Edit: "))

            if 1 <= edit_num <= len(notes):

                new_note = input("Enter New Note: ")

                print("\nChoose Category")
                print("1. Work")
                print("2. Study")
                print("3. Personal")

                category_choice = input("Enter category: ")

                if category_choice == "1":
                    category = "Work"
                elif category_choice == "2":
                    category = "Study"
                elif category_choice == "3":
                    category = "Personal"
                else:
                    category = "General"

                print("\nChoose Priority")
                print("1. High")
                print("2. Medium")
                print("3. Low")

                priority_choice = input("Enter priority: ")

                if priority_choice == "1":
                    priority = "High"
                elif priority_choice == "2":
                    priority = "Medium"
                elif priority_choice == "3":
                    priority = "Low"
                else:
                    priority = "Medium"

                current_time = datetime.now()
                formatted_time = current_time.strftime("%d-%m-%Y %I:%M %p")

                notes[edit_num - 1] = f"[{formatted_time}] [{category}] [{priority}] {new_note}\n"

                with open("notes.txt", "w") as file:
                    file.writelines(notes)

                print("✅ Note Updated Successfully!")

            else:
                print("Invalid Note Number")

        except FileNotFoundError:
            print("No Notes Found")

        except ValueError:
            print("Enter Numbers Only")

    # ---------------- EXIT ----------------

    elif choice == "6":
        print("👋 Thank You!")
        break

    else:
        print("Invalid Choice")