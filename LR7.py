def scanner(qrcode: list[list[int]]) -> str:
    bits = []
    col = 20
    going_up = True

    while len(bits) < 76 and col > 0:
        if col == 6:
            col -= 1

        rows = range(20, 8, -1) if going_up else range(9, 21)
        for row in rows:
            for c in range(2):
                if len(bits) >= 76:
                    break
                cur_col = col - c
                bit = qrcode[row][cur_col]
                if (row + cur_col) % 2 == 0:
                    bit ^= 1
                bits.append(str(bit))

        col -= 2
        going_up = not going_up

    bit_str = "".join(bits)
    length = int(bit_str[4:12], 2)

    chars = []
    for i in range(length):
        byte_chunk = bit_str[12 + i * 8 : 12 + (i + 1) * 8]
        chars.append(chr(int(byte_chunk, 2)))

    return "".join(chars)
