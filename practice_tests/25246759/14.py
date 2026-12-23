for x in range(0, 22):
    num = (
        int(f"192{x}2027", 22) + int(f"3{x}1245", 22) + int(f"47{x}65", 22)
    )

    if num % 21 == 0:
        print(num / 21)