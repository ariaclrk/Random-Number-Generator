# Global constants
RAND_LO = 0
RANDO_HI = 999

# Import Random
import random

# Define the main function
def main():
    # Local Variables
    num_in = 0
    acc_total = 0
    acc_avg = 0.0
    line_num = 1

    # Ask how many random integers are going to be written
    print(f'How many random integers should be written to the file?')

    # Ask the user for a number
    num_in = int(input('Please enter a number between 1 and 100:\n'))

    # Add loop to ensure the input is between 1 and 100
    while num_in < 1 or num_in > 100:
        num_in = int(input('Please enter a number between 1 and 100:\n'))

    try:
        # Open the output file.
        outfile = open('randnums.txt','w', encoding='UTF-8')
        for _ in range(1, num_in + 1):
            outfile.write(str(random.randint(RAND_LO, RANDO_HI))+'\n')

        outfile.close()

        # Open the input file.
        infile = open('randnums.txt', 'r', encoding= 'UTF-8')
        line = infile.readline()

        # Print the header
        print('\n-------------------------------------------------')
        print('|Line | Num | Div/2  | Div/3  | Div/5  | Div/10 |')
        print('-------------------------------------------------')

        while line != '':
            line_val = int(line)
            acc_total += line_val
            print_line(line_val, line_num)
            line = infile.readline()
            line_div = line_num
            line_num += 1

        print('-------------------------------------------------')

        # Calculate the average and print the total and average
        acc_avg = float(acc_total) / float(line_div)
        print(f'Total: {acc_total:,.0f} Average: {acc_avg:,.2f}\n')

        # Close the input file
        infile.close

    except IOError:
        print('\nAn error occurred while trying to read the file.\n')
    except ValueError:
        print('\nNon-numeric data is found in the file.\n')

def print_line(num_in, num_ln):
    """
    If the number is divisible by 10 etc, it returns true or false statement.
    """
    div2 = div_by_2(num_in)
    div3 = div_by_3(num_in)
    div5 = div_by_5(num_in)
    div10 = div_by_10(num_in)
    print(f'|{num_ln:3}  | {num_in:3} | {str(div2):6} | {str(div3):6} | {str(div5):6} | {str(div10):6} |')

def div_by_10(num_in):
    if num_in % 10 ==0:
        return True
    else:
        return False

def div_by_5(num_in):
    if num_in % 5 ==0:
        return True
    else:
        return False

def div_by_3(num_in):
    if num_in % 3 ==0:
        return True
    else:
        return False

def div_by_2(num_in):
    if num_in % 2 ==0:
        return True
    else:
        return False

# Call the main function.
if __name__ == '__main__':
    main()
