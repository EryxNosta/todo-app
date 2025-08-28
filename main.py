from modules.functions import get_todos, write_todos
import time

now = time.strftime("%b %d, %Y %H:%M:%S")
print("Actual time: ")
print(f"Current time: {now}")

### Multiline strings. You can add multiple lines to a string without the \n. Practical!
#    text = """
#    Principles of productivity:
#    Managing your inflow.
#    Systemizing everything that repeats.
#    """


while True:
    user_action = input("Type add, show, edit, complete or exit: ")
    # This will remove the spaces from the user input
    user_action = user_action.strip()

    # This will match the user input with the case
    if user_action.startswith('add'):
        todo = user_action[4:]

        todos = get_todos()

        # This will add the input of the user into the todos list.
        # The \n is added to the end of the string.
        todos.append(todo + '\n')

        write_todos(todos)

    elif user_action.startswith('show'):

        todos = get_todos()

        # This will remove the \n from each item
        # Consider this as a way to clean the list using a for loop
        # Also, observe the item.strip('\n'), as it will remove the \n and will return a new item
        # It will be saved in the new_item variable and will be appended to the previous list.
        ## new_todos = []
        ## for item in todos:
        ## new_item = item.strip('\n')
        ## new_todos.append(new_item)

        # LIST COMPREHENSION, doing a for loop in a single line of code
        new_todos = [item.strip('\n') for item in todos]

        # This will go through  thew new striped list and display the
        # index and the updated item without the \n
        for index, item in enumerate(new_todos):
            row = f"{index + 1}-{item}"
            print(row)

    elif user_action.startswith('edit'):
        try:
            number = int(user_action[5:])
            number = number - 1

            todos = get_todos()

            new_todo = input("Enter a new todo: ")
            todos[number] = new_todo + '\n'

            write_todos(todos)
        except ValueError:
            print("Invalid input, please try again.")
            continue

    elif user_action.startswith('complete'):
        try:
            number =  int(user_action[9:])
            number = int(number)

            todos = get_todos()

            index = number - 1
            todos_to_remove = todos[index].strip('\n')
            todos.pop(number - 1)

            write_todos(todos)

            print(f"Todo: {todos_to_remove} was removed from the list")

        except IndexError:
            print("There is no item with that number.")
            continue

    elif user_action.startswith('exit'):
        break

    else:
        print("Invalid command")

print("Bye")