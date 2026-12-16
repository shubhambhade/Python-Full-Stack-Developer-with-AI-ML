
import os
file_name = input("Enter file name: ")
if os.path.isfile(file_name):
    print("File exists:", file_name)

    with open(file_name, 'r') as f:
        line_count = 0
        word_count = 0
        char_count = 0
        for line in f:
            line_count += 1
            words = line.split()
            word_count += len(words)
            char_count += len(line)

    print("Number of lines:", line_count)
    print("Number of words:", word_count)
    print("Number of characters:", char_count)
else:
    print("File does not exist")
