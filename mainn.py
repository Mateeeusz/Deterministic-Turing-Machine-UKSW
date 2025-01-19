import os


def read_file(filename):
    with open(filename, "r") as f:
        f.readline()
        tape_alphabet = list(f.readline().strip('\n'))
        f.readline()
        input_alphabet = list(f.readline().strip('\n'))
        f.readline()
        input_word = list(f.readline().strip('\n'))
        f.readline()
        states = f.readline().strip('\n').split(' ')
        f.readline()
        initial_state = f.readline().strip('\n').split(' ')[0]
        f.readline()
        accepting_states = f.readline().strip('\n').split(' ')
        f.readline()
        transition_relations = []
        transition_relation = f.readline().strip('\n')
        while len(list(transition_relation)) > 0:
            transition_relation = transition_relation.split(' ')
            transition_relations.append(Transition(transition_relation))
            transition_relation = f.readline().strip('\n')

    return [tape_alphabet, input_alphabet, input_word, states, initial_state, accepting_states, transition_relations]


def write_output(filename, data):
    with open(filename, "w") as f:
        f.writelines(data)


class Transition:
    def __init__(self, elements):
        if len(elements) != 5:
            raise ValueError("Invalid number of elements. Expected 5.")
        self.current_state = elements[0]
        self.read_symbol = elements[1]
        self.target_state = elements[2]
        self.write_symbol = elements[3]
        self.direction = elements[4]

    def __str__(self):
        return f"CurrentState: {self.current_state}, ReadSymbol: {self.read_symbol}, " \
               f"TargetState: {self.target_state}, WriteSymbol: {self.write_symbol}, " \
               f"Direction: {self.direction}"

    def matches(self, state, symbol):
        return self.current_state == state and self.read_symbol == symbol


def check_bounds(word, index, data_to_write):
    info = '\n\nTape extended!'
    hashes = ["#"] * 16
    if index < 1:
        index += 16
        print(info)
        data_to_write.append(info)
        word = hashes + word
    elif index > len(word) - 2:
        print(info)
        data_to_write.append(info)
        word = word + hashes
    return [word, index]

def create_tape(sequence):
    tape_length = 32
    if len(sequence) > tape_length:
        raise ValueError("Sequence is longer than tape length.")

    half_length = (tape_length - len(sequence)) // 2
    left_padding = half_length
    right_padding = tape_length - len(sequence) - left_padding

    tape = ['#'] * left_padding + list(sequence) + ['#'] * right_padding
    return [tape, left_padding]


def find_transition(transitions, current_state, read_symbol):
    for transition in transitions:
        if transition.matches(current_state, read_symbol):
            return transition
    raise ValueError("No matching transition found.")


def add_pointer(tape, index, data_to_write):
    pointered = tape[:index] + list("(") + list(tape[index]) + list(")") + tape[index + 1:]
    data_to_write.append("".join(pointered))
    print("".join(pointered))


def calculate(filename, data_to_write):
    file_name, file_extension = os.path.splitext(filename)
    data = read_file(filename)
    tape_alphabet = data[0]
    input_alphabet = data[1]
    tape_word = create_tape(data[2])[0]
    index = create_tape(data[2])[1]
    states = data[3]
    initial_state = data[4]
    accepting_states = data[5]
    transition_relations = data[6]
    current_state = initial_state
    computed_word = tape_word
    counter = 0

    while current_state not in accepting_states:
        old_word = computed_word
        transition = find_transition(transition_relations, current_state, computed_word[index])
        if counter < 5000:
            add_pointer(old_word, index, data_to_write)
            data_to_write.append("\n" + transition.__str__() + "\n")
            print(transition)
            print('')
        computed_word[index] = transition.write_symbol
        current_state = transition.target_state
        if transition.direction == 'P':
            index += 1
        else:
            index -= 1
        counter += 1
        checked = check_bounds(computed_word, index, data_to_write)
        computed_word = checked[0]
        index = checked[1]
        data_to_write.append('\n')

    add_pointer(computed_word, index, data_to_write)
    print(f"Accepting state: {current_state}\n")
    data_to_write.append(f"\nAccepting state: {current_state}\n\n")
    computed_word_output = "".join(computed_word)
    computed_word_output = computed_word_output.replace("#", "")
    print(f"Computed word: {computed_word_output}")
    print(f"Computation length: {counter}\n\n")
    data_to_write.append(f"Computed word: {computed_word_output}\n")
    data_to_write.append(f"Computation length: {counter}")
    write_output(file_name + "_out" + file_extension, data_to_write)


def main():
    files = os.listdir()
    for file in files:
        file_name, file_extension = os.path.splitext(file)
        if file_extension == ".txt" and '_out' not in file_name:
            try:
                data_to_write = []
                print(f"Results for file: {file}\n")
                calculate(file, data_to_write)
                write_output(file_name + "_out" + file_extension, data_to_write)
            except ValueError as v:
                error_info = f"Program terminated for {file} due to: {v}\n"
                print(error_info)
                data_to_write.append(error_info)
                write_output(file_name + "_out" + file_extension, data_to_write)


main()
input("Press any key to close the program...")
