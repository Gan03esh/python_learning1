import os

# specify the directory (use '.' for current directory)
directory = "/"

try:
    # list all files and folders
    contents = os.listdir(directory)
    
    print(f"Contents of directory '{directory}':")
    for item in contents:
        print(item)

except FileNotFoundError:
    print("The directory does not exist.")
except PermissionError:
    print("You do not have permission to access this directory.")

