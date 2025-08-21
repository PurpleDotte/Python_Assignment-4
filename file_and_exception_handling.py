def read_modify():
    #prompt user for filename to read
    filename_input = input("Enter filename: ")
    
    try:
        #read file
        with open(filename_input, "r") as file:
            content = file.read()
            
            print(content)
    except FileNotFoundError:
        print(f"Sorry, {filename_input} does not exist.")
    except IOError:
        print(f"Sorry, cannot read {filename_input}")
    
    new_file = input("Enter new filename: ")
    
    try:
        #modify file
        with open(new_file, "w") as output_file:
            modified_content = content.upper()
            output_file.write(modified_content)
            
            print(f"Modified content successfully saved to {new_file}")
    except IOError:
        print(f"{output_file} cannot be written")

read_modify()
