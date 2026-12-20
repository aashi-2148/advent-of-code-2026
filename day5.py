#find the numbers reachable by at most 3 button presses

from collections import deque

#[A] is essentially bipush
#[*A] multiplies by A
#[/A] floor div by A
#[A->B] replaces all A with B
#[oct] converts to octal, pressing twice converts back 
#[bksp] removes rightmost
#default/empty is 0

buttons = []
with open("day5_input.txt", 'r') as f:
    buttons = f.read().strip().split(" ")
print(buttons)

def get_numbers(button):
    numbers = [int(x) for x in button if x.isdigit()]
    return numbers

def press_button(value, button):
    
    if button == "[bksp]":
        if len(str(value)) > 1:
            return int(str(value)[:-1])
        else:
            return 0
    elif button == "[oct]":
        return int(oct(value)[2:])

    button = button.strip("[")
    button = button.strip("]")
    #print(button)

    numbers = get_numbers(button)

    if button.startswith("*"):
        return value * numbers[0]
    elif button.startswith("/"):
        return value // numbers[0]
    elif "->" in button:
        return int(str(value).replace(str(numbers[0]), str(numbers[1])))
    else:
        if value == 0:
            return numbers[0]
        else:
            return int(str(value) + str(numbers[0]))

values = deque([(0, 0)])
answers = set()

values.append((0, 0))
answers.add(0)

def findall_in_3(values, answers, buttons, max_presses=3):
    sum = 0
    while values:
        val, presses = values.popleft()
        if presses == max_presses:
            continue
        for button in buttons:
            new_val = press_button(val, button)
            if new_val not in answers:
                answers.add(new_val)
                values.append((new_val, presses + 1))
                sum += new_val
    print(answers)
    return sum

def findall(values, answers, buttons, max_length=4):
    sum = 0
    while values:
        val, presses = values.popleft()

        for button in buttons:
            new_val = press_button(val, button)
            if (new_val >= 10**(max_length)):
                new_val = val
            if new_val not in answers:
                answers.add(new_val)
                sum += new_val
                values.append((new_val, presses + 1))
    print(answers)
    return sum

# print(press_button(0, "[9]"))
# print(press_button(9, "[*9]"))
# print(press_button(81, "[bksp]"))

print(findall_in_3(values, answers, buttons, max_presses=3))
values = deque([(0, 0)])
answers = set()

values.append((0, 0))
answers.add(0)
print(findall(values, answers, buttons, max_length=4))