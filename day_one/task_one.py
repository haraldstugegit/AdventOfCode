
def rotate_valv(current_value: int, rotation: int):
	residual = rotation % 100
	new_idx = current_value + residual
	print(f"Rotating from {current_value} by {residual} to {new_idx}")
	if 0 <= new_idx < 100:
		return new_idx
	elif new_idx < 0:
		return abs(new_idx)
	else:
		return new_idx - 100

def determine_direction(rotation_string: str):
    if rotation_string[0] == "L":
        return -int(rotation_string[1:])
    else:
        return int(rotation_string[1:])


def process_rotations(filepath: str = "input/task_one_input.txt"):
    with open(filepath, "r") as f:
        rotations = f.readlines()

    zeros = 0
    current_value = 50
    for rotation in rotations:
        print(f"Current Value: {current_value}, and given line: {rotation}")
        direction = determine_direction(rotation)
        print(f"Determined direction: {direction}")
        current_value = rotate_valv(current_value, direction)
        if current_value == 0:
            zeros += 1
        
    return zeros


if __name__ == "__main__":
    result = process_rotations()
    print(f"Number of times valve reached 0: {result}")
