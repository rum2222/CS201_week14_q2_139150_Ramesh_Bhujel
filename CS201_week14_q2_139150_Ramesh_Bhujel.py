import datetime

def floating_model(floating_dec):
    print(f"--- Converting {floating_dec} to 14-bit Model ---")
    sign = "1" if floating_dec < 0 else "0"
    val = abs(floating_dec)
    
    # Binary conversion
    int_part = bin(int(val))[2:]
    frac_part = ""
    f = val - int(val)
    while f > 0 and len(frac_part) < 12:
        f *= 2
        frac_part += str(int(f))
        f -= int(f)
    
    # Normalization logic
    exponent = len(int_part)
    significand = (int_part + frac_part)[:8]
    biased_exponent = bin(exponent + 16)[2:].zfill(5)
    
    return f"{sign}_{biased_exponent}_{significand}"

# Show System Time for Assignment Requirement
print(f"System Date/Time: {datetime.datetime.now()}")
print(f"Student: Ramesh Bhujel (ID: 139150)\n")

# Test Case from Screenshot
print(f"Final 14-bit Output: {floating_model(-26.625)}")