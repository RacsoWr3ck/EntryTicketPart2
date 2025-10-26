def print_menu():
    menu_list = ("a) Add a new test subject",
                 "s) Show all information",
                 "r) Read from file",
                 "w) Write to file",
                 "P) Print times only",
                 "q) Quit")

    print(f'\n{"-"*9} Menu {"-"*10}')
    print(*menu_list, sep='\n')
    print(f'{"-"*25}\n')


def new_test_subject():
    print(f'\n{"-"*4} New test subject {"-"*4}\n')
    number = input(f'{"Number":<8}: ')
    time = int(input(f'{"Time":<8}: '))
    
    test_subject = (number, time)
    
    return test_subject

def write_data(test_subjects, filename):
    
    with open(filename, 'w') as writeSubjects:
        for number, time in test_subjects:
            writeSubjects.write(f'{number}\n')
            writeSubjects.write(f'{time}\n')

def read_data(filename):
    test_subjects = []
    with open(filename, "r") as f:
        while (number := f.readline()):
                number = number.strip()
                if not number:
                    number = "None"

                if not (time_line := f.readline().strip()):
                    time_line = '0'
                else:         
                    time_line = time_line.strip()
               
                print(time_line)
                test_subjects.append((number, int(time_line)))
    return test_subjects

def print_test_subjects(test_subjects):
    print(f'\n{"-"*4} Registered test subjects {"-"*4}')
    for number, time in test_subjects:
        print(f'{"Number":<7}:{number:>5}')
        print(f'{"Time":<7}:{time:>5}\n')

def get_times(subjects):
    return [time for _, time in subjects]

def main():
    current_list = []

    print_menu()
    menu_choice = input("\nYour choice: ")

    while menu_choice != 'q':
        if menu_choice == 'a':
            Nsubject = new_test_subject()
            current_list.append(Nsubject)
        elif menu_choice == 'P':
            print(*get_times(current_list), sep='\n')

        elif menu_choice == 's':
            print_test_subjects(current_list)
        elif menu_choice == 'r':
            filename = input("Enter the filename: ")
            current_list = read_data(filename)
            print(f'*** Data read from file ***')
        elif menu_choice == 'w':
            filename = input("Enter the filename: ")
            write_data(current_list, filename)
            print(f'*** Data written to file ***')
        else:
            print("You have entered invalid menu option")

        print_menu()
        menu_choice = input("\nYour choice: ")


if __name__ == '__main__':
    main()