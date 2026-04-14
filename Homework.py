class RomanConverter:
    def int_to_roman(self, num: int) -> str:
        val_map = [
            (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
            (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
            (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
        ]
        
        roman_numeral = ""
        
        for value, symbol in val_map:
            count = num // value
            roman_numeral += symbol * count
            num %= value
            
        return roman_numeral

if __name__ == "__main__":
    try:
        converter = RomanConverter()
        
        user_input = int(input("Enter an integer to convert: "))
        
        if user_input <= 0:
            print("Roman numerals don't typically handle zero or negative numbers. Try a positive integer!")
        else:
            result = converter.int_to_roman(user_input)
            print(f"The Roman numeral equivalent is: {result}")
            
    except ValueError:
        print("Invalid input. Please enter a valid whole number.")