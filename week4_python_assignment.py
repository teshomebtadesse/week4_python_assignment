### File Read & Write Challenge 

# 🖋️: Create a program that reads a file 
with open('testPython.txt', 'r') as file:
    data = file.read() 
    #print(data)

#and writes a modified version to a new file.

with open('testPython2.txt', 'w') as new_file:
    modified_data = data.replace('Python', 'modified Python')
    new_file.write(modified_data)


### Error Handling Lab 🧪:

#Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.

filename = input("Enter the filename to read: ") #requesting the user to input a filename
try:
    with open(filename, 'r') as file:
        file1 = file.read()
        print(file1)
except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.") 
finally:
    file.close()

#Enter the filename to read: teshome.txt <- my input
#Error: The file 'teshome.txt' does not exist. <- output