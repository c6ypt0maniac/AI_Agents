def bin_to_dec(binary_num):
    return int(binary_num, 2)

def dec_to_bin(decimal_num):
    return bin(decimal_num).replace("0b", "")

def add_binary(bin1, bin2):
    dec1 = bin_to_dec(bin1)
    dec2 = bin_to_dec(bin2)
    return dec_to_bin(dec1 + dec2)

def subtract_binary(bin1, bin2):
    dec1 = bin_to_dec(bin1)
    dec2 = bin_to_dec(bin2)
    return dec_to_bin(dec1 - dec2)

def multiply_binary(bin1, bin2):
    dec1 = bin_to_dec(bin1)
    dec2 = bin_to_dec(bin2)
    return dec_to_bin(dec1 * dec2)

def divide_binary(bin1, bin2):
    dec1 = bin_to_dec(bin1)
    dec2 = bin_to_dec(bin2)
    if dec2 == 0:
        raise ValueError("Cannot divide by zero")
    return dec_to_bin(dec1 // dec2) # Integer division
