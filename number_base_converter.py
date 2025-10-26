print ('              ____Scu : System conversion utility____')
print('Written by : Saad T')
print('version : 1.0')
"""The utility, was only an idea to facilitate the conversion of systems from one format to another, and every idea comes from a need, regarding that I am a student in the 
STE file(science and electrical technologies, sysstem conversion (decimal->binairie; decimal->hexadecimal....)is important, I decided to 
realize a programm that can make the conversion easy in less than a second"""
#first :  Defining some important functions for the conversions

def from_decimal_to_binairie(n):
    return bin(n)
    print(n)


def from_decimal_to_hexadecimal(n):
    return hex(n)


def from_decimal_to_octal(n):
    return oct(n)


def from_decimal_to_BCD(n):
    n_str = str(n)
    bcd_list = []
    for digit in n_str : 
        digitint = int(digit)
        didgibin = format(digitint , "04b")
        bcd_list.append(didgibin)
    bcd = " ".join(bcd_list)
    return bcd
#now the core interface of the program

while True :
    
    try : 
        n = int(input('Please type your decimal number so we will convert it to the base you want :'))
        print('Here are your base conversion options :')
        print('1 - from decimal to binairie')
        print('2 - from decimal to hexadecimal')
        print('3 - from decimal to octal')
        print('4 - from decimal to BCD (Binairie Code Decimal)')

        conversion_option = int(input('Choose the conversion option :'))
        
        if conversion_option == 1 : 
            x = from_decimal_to_binairie(n)
            print(f"Binairie form : {x[2:]}")
    
        elif conversion_option == 2 :
            x = from_decimal_to_hexadecimal(n)
            print(f"Hexadecimal form : {x[2:]}")
    
        elif conversion_option == 3 :
            x = from_decimal_to_octal(n)
            print(f"Octal form : {x[2:]}")
    
        elif conversion_option == 4 :
            x = from_decimal_to_BCD(n)
            print(f"Binairie code decimal (BCD) form : {x[2:]}")
    
        else : 
            print('Unknow conversion, please try again')

        repeat = input('Do you want to restart? (yes/no)')

        if repeat == "yes" or repeat.lower() == "y":
            print('restarting')

        elif repeat == "no" or repeat.lower() == "n": 
            break

        else :
            print('input not recognized, exiting...')
            break

    except ValueError :
        print("Looks like you didn't typed a true integer, please try again")


    
    

    


