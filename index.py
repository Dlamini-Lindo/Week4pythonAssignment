def read_and_modify_file():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, 'r') as infile:
            content = infile.read()
    except FileNotFoundError:
        print(f"❌ Error: File '{filename}' not found.")
        return
    except PermissionError:
        print(f"❌ Error: Permission denied to read the file '{filename}'.")
        return
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")
        return

    # Modify the content 
    modified_content = content.upper()

    # Create a new file name
    new_filename = f"modified_{filename}"

    try:
        with open(new_filename, 'w') as outfile:
            outfile.write(modified_content)
        print(f"✅ Modified content written to '{new_filename}' successfully.")
    except Exception as e:
        print(f"❌ Failed to write to '{new_filename}': {e}")

# Run the function
read_and_modify_file()
