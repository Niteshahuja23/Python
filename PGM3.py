print(23)
print(32+10)
print(32-10)
print(32*10)
print(32/10)
print(32%10)
print(32//10)
print(-32//10)
# #Normal intuition (truncated toward zero)
# If you were just chopping off decimals:
#
# -32 ÷ 10 = -3.2 --> drop decimal --> -3
# That’s truncation toward zero.



# What Python actually does (floor toward -∞)
# Floor means:

# Round down to the next smaller integer on the number line.

# On a number line:

# -3.2 is *less* than -3, so "down" means going toward -4.
# So:

# -32 // 10 = floor(-3.2) = -4