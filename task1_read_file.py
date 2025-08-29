# Task 1: Read a File and Handle Errors

def read_file(filename):
    try:
        with open(filename, "r") as file:
            print("📄 File content:")
            for line in file:
                print(line.strip())  # strip() removes extra newline characters
    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' does not exist.")
    except Exception as e:
        print("❌ An unexpected error occurred:", e)


if __name__ == "__main__":
    read_file("sample.txt")  # Replace with your file name if needed
