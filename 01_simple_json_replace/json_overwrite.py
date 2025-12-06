# Importing modules to read/write JSONs and allow Python to work with the file system (os)
import json
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Assign folder path with existing JSONs into a variable
folder = os.getenv("01_json_input")

# Assign path to folder for converted JSONs into a variable
output_folder = os.getenv("01_json_output")

# Start to loop through files in the folder

# os.listdir([file path]) returns a list of file names in the folder ["user1.json", "user2.json", etc]
for files in os.listdir(folder):

    # Create a file path for each JSON in the folder (assuming that they are all JSONs)
    # Recall folder = file path to the jsons and files contains the list of JSON file names
    json_path = os.path.join(folder, files)

    # Read JSONs by opening the file in read (r) mode - encoding="utf-8" ensures that it can read special characters as well
    with open(json_path, "r", encoding="utf-8") as individual_files:
        data = json.load(individual_files)

    # Navigating to the "active" column using the data variable declared above and making all its values lower for matching
    active_value = str(data["active"]).strip().lower()

    # Applying condition and re-assigning values
    if active_value == "true":
        data["active"] = 1
    else:
        data["active"] = 0

    # Create a path for each output folder
    output_path = os.path.join(output_folder, files)

    # Write the files with the "w" keyword
    with open(output_path, "w", encoding="utf-8") as modified_file:
        json.dump(data, modified_file, indent=4)

    # Prints out when each file has been written
    print(f"Created copy file: {files}")
