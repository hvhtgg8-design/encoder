import os
import subprocess

print("put the DIR like this \\\\mnt\\\\c\\\\Users\\\\YourName\\\\YourFolder")
dir = input("what directory do you want to work in?: ")

os.chdir(f"{dir}")

W = input("how mmeny files do you want to create?: ")
for i in range(int(W)):
    X = input("what text do you want to encode?: ")
    D = input("what name do you want the file to have?: ")
    filename = f"INFO_{D}_decode.txt"
    with open(filename, "wb") as f:
        f.write(X.encode())

# run ENCODE.py
subprocess.Popen(["python", "ENCODE.py"])
