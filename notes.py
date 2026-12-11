note = input("Write a note to save:")
#1.Append the my-notes.txt
with open("my_notes.txt", "a")as file :
    file.write(note + "\n")

print("Saved !Here are all your notes so far:")
#2. Read and display the entire file 
with open("my_notes.txt", "r")as file:
    print(file.read())
