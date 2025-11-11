def reverse_number_math(n):
    is_negative = n < 0
    abs_n = abs(n)
    
    reversed_num = 0
    
    while abs_n > 0:
        digit = abs_n % 10
        reversed_num = (reversed_num * 10) + digit
        abs_n = abs_n // 10
        
    return -reversed_num if is_negative else reversed_num
try:
    num_input = input("لطفاً یک عدد صحیح وارد کنید: ")
    number = int(num_input)
    
    reversed_result = reverse_number_math(number)
    
    print(f"عدد اصلی: {number}")
    print(f"عدد برعکس شده (روش ریاضی): {reversed_result}")5

except ValueError:
    print("خطا: ورودی شما یک عدد صحیح معتبر نیست.")