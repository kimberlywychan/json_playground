# Importing modules
import os
import json
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# File path to JSONs
folder = os.getenv("02_json_input")

# Open each JSON so that they can be read
for files in os.listdir(folder):

    json_path = os.path.join(folder, files)
