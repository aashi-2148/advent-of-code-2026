#count minimum number of instructions possible
#eg instruction rgb will print rgbrgbrgbrgb until length is reached
#so need something to check if you can make the string with an instruction
#need something else to come up with an instruction

lines = []
with open("day4_input.txt") as f:
    for line in f:
        #print(line.strip())
        lines.append(line.strip())

def is_possible(s, subs):
    instruction = subs * (len(s) // len(subs))
    #print(instruction)
    for i in range(len(s)):
        if s[i] == '?' or s[i] == instruction[i]:
            continue
        else:
            return False
    return True

def min_instruction(s):
    for i in range(1, len(s) + 1):
        instruction = []
        valid = True
        for pos in range(i):
            chars = set(s[pos::i]) - {'?'}
            if len(chars) > 1:
                valid = False
                break
            instruction.append(chars.pop() if chars else 'r')
        if valid:
            return "".join(instruction)
    return s

count = 0

for line in lines:
    instruction = min_instruction(line)
    count += len(instruction)
    #print(instruction)

print(count)

#part2
count = 0
instruction = ''
for line in lines:
    instruction = instruction + line.strip()

count = len(min_instruction(instruction))
print(count)