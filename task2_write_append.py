# Task 2: Write and Append Data to a File

def write_and_append_file(filename):
    try:
        # Write user input
        user_input = input("Enter text to write into the file: ")
        with open(filename, "w") as file:
            file.write(user_input + "\n")

        # Append additional input
        extra_input = input("Enter additional text to append: ")
        with open(filename, "a") as file:
            file.write(extra_input + "\n")

        # Read final content
        print("\n📄 Final file content:")
        with open(filename, "r") as file:
            for line in file:
                print(line.strip())

    except Exception as e:
        print("❌ An error occurred:", e)


if __name__ == "__main__":
    write_and_append_file("output.txt")
