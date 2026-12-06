import math
from itertools import permutations
from re import U

UNKNOWN_INSTRUCTION = "?"


def get_permutations(instructions: str):
    return ["".join(p) for p in permutations(instructions)]


def split_string(barcode: str, chunk_size: int) -> list[str]:
    return [barcode[i : i + chunk_size] for i in range(0, len(barcode), chunk_size)]


def find_reqd_instruction(barcode: str) -> int:
    barcode_size = len(barcode)
    if barcode_size == 0:
        raise ValueError("Barcode is empty")

    # if barcode is no legible instruction or only 1 unique instruction
    # is legible, then required min instruction is minimum 1.
    legible_instructions = set(barcode)
    legible_instructions.discard(UNKNOWN_INSTRUCTION)
    if len(legible_instructions) <= 1:
        return 1

    if len(legible_instructions) == barcode_size:
        return barcode_size

    ins = ""
    # break the string in a group of size 2-(len barcode).
    # check if we can create a repeated string
    # by replacing ? with one of the known instruction.
    # If there are 2 diff ins at the same position, then
    # move on to the next group of bigger size.
    for chunk_size in range(2, barcode_size + 1):
        ins = ""
        groups = split_string(barcode, chunk_size)
        # print(f"{chunk_size=}, {groups=}")
        for index in range(chunk_size):
            chars = {
                grp[index] if index < len(grp) else UNKNOWN_INSTRUCTION
                for grp in groups
            }
            # print(f"{index=}, {chars=}")
            if len(chars) == 0:
                raise ValueError(
                    f"{index=} and {groups=} resulted in unexpected 0 chars"
                )
            elif len(chars) == 1:
                c = chars.pop()
                ins += (
                    c if c != UNKNOWN_INSTRUCTION else next(iter(legible_instructions))
                )
            elif len(chars) == 2:
                # if 1 char is ? and other is not '?', then append that
                # else there are 2 diff legible ins at the same place
                char_1 = chars.pop()
                char_2 = chars.pop()
                if char_1 != UNKNOWN_INSTRUCTION and char_2 != UNKNOWN_INSTRUCTION:
                    break
                else:
                    ins += char_1 if char_1 != UNKNOWN_INSTRUCTION else char_2
            else:
                # contains more than 1 legible instruction
                break
        else:
            # check if ins * ceil(barcode_size/len(ins)) contains barcode
            printed_barcode = ins * math.ceil(barcode_size / len(ins))
            # print(f"{ins=}, {printed_barcode=}, {barcode=}")
            # check if every legible instruction in barcode coincides with
            # the same or ? in printed_barcode
            found = True
            for k, v in enumerate(barcode):
                if v != UNKNOWN_INSTRUCTION and v != printed_barcode[k]:
                    found = False
                    break
            if found:
                break

    if len(ins) == 0:
        raise ValueError(f"blank instruction for {barcode=}")
    return len(ins)


def solve(data: str) -> int:
    barcodes = tuple([code.strip() for code in data.strip().splitlines()])
    return sum(find_reqd_instruction(code) for code in barcodes)
