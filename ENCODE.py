import glob
import base64
import os
import time

processed = []
print("put the DIR like this \\\\mnt\\\\c\\\\Users\\\\YourName\\\\YourFolder")
dir = input("what directory do you want to work in?: ")

os.chdir(f"{dir}")

while True:
    files = glob.glob("INFO_*_decode.txt")

    for file in files:
        if file in processed:
            continue

        with open(file, "rb") as f:
            content = f.read()

        encoded = base64.b64encode(base64.b85encode(content))

        with open(file, "wb") as f:
            f.write(encoded)

        new_name = file + ".encode"
        os.rename(file, new_name)

        print("Encoded:", file)
        processed.append(file)

    print("Waiting for new files...", "\n")
    print("all file that have been encoded:", processed)
    time.sleep(3)