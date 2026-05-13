from stack import Stack

def is_balanced(str_for_stack):
    stack = Stack()
    dict_brackets = {
        ')':'(',
        '}':'{',
        ']':'['
    }
    for char in str_for_stack:
        if char in dict_brackets.values():
            stack.push(char)
        elif char in dict_brackets:
            if stack.is_empty() or stack.pop() != dict_brackets[char]:
                return "Несбалансированно"

    if stack.is_empty():
        return "Сбалансированно"
    else:
        return "Несбалансированно"



if __name__ == '__main__':
    print(is_balanced(input('Введите строку\n')))
