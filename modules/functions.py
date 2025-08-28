def get_todos(filepath="files/subfiles/todos.txt"):
    """ Read a textfile and return the list of
    to-do items
    """
    # This code will open the file and read the content and close the file automatically
    with open(filepath) as file:
        todos = file.readlines()
    return filepath

print(help(get_todos))

def write_todos(todos_arg, filepath="files/subfiles/todos.txt"):
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)


if __name__ == "__main__":
    print("Hello")
    print(get_todos())