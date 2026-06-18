import os
import time

parent_directory = "/home/maciej/Projects/lazy-init/sandbox/"
directory_path = input("Name of your project? ")
path = parent_directory + directory_path

os.mkdir(path)
f = open(f"{path}/test_file.txt", "x")

# print(f"{path}/test_file.txt")
