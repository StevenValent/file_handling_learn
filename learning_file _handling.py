print("========= Notes app ==========")    
while True:
            print("1. Add Notes")
            print("2. Read Notes")
            print("3. Exit")
            
            try:    
                user_input = input("what you want to do?: ")
            except KeyboardInterrupt:
                print("\nProgram Stopped")
                break
        
            if user_input == ("1"):
                try:
                 with open ("notes.txt" , "a") as file:
                    notes_add = input("Write your note: ")
                    file.write("\n" + notes_add)
                except OSError:
                    print("Fail to save note!")
            elif user_input == ("2"):
                try:
                    with open ("notes.txt", "r") as file_read:
                        print(file_read.read())
                except FileNotFoundError:
                    print("No notes found!")
            
            elif user_input == ("3"):
                print("Thanks!!")
                break
            else:
                print("invalid choice!")
print("=========================================")