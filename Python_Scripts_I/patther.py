def draw_custom_pattern(size):
    # Top row
    print(" " * (size) + "*" * size + " " * 10 + "*" * size)
    # Middle rows
    for _ in range(size):
        print(" " * (size) + "*" + " " * (size) + "*" + " " * 10 + "*" + " " * (size) + "*")
    # Bottom row
    print("*" * (size) + " " * 10 + "*" * (size))

# Example: Draw the custom pattern with size 10
draw_custom_pattern(10)