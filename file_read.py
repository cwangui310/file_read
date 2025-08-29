def file_read_write():
    try:
        # Ask the user for the input file name
        input_file = input("Enter the name of the file to read: ")

        # Open and read the file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content (example: make it uppercase)
        modified_content = content.upper()

        # Ask the user for output file name
        output_file = input("Enter the name of the new file to write: ")

        # Write the modified content to a new file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f" Successfully created '{output_file}' with modified content.")

    except FileNotFoundError:
        print("❌ Error: The file you entered does not exist.")
    except PermissionError:
        print("❌ Error: You do not have permission to read/write this file.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


# Run the program
file_read_write()
