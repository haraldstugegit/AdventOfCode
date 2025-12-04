
import time

def rotate_valv(current_value: int, rotation: int):
	if rotation == 0:
		return current_value, 0

	steps = abs(rotation)

	direction = 1 if rotation > 0 else -1
	s = current_value

	if direction == 1:
		# if we are increasing the value, find the number of steps to first reset, that is negative current idx mod 100,  
		first = (-s) % 100
	else:
		# if we are decreasing its the current idx mod 100
		first = s % 100

	# handling edge case, if we currently are at 0, its either way 100 steps to next 0, as current 0 is accounted for already
	if first == 0:
		first = 100
	
	if first > steps: 
		hits = 0
	else:
		hits = 1 + (steps - first) // 100
	
	new_idx = (s + rotation) % 100
	return new_idx, hits


def determine_direction(rotation_string: str):
    if rotation_string[0] == "L":
        return -int(rotation_string[1:])
    else:
        return int(rotation_string[1:])


def process_rotations(filepath: str = "input/task_one_input.txt"):
	with open(filepath, "r") as f:
		rotations = f.readlines()

	start_time = time.time()
	total_zero_hits = 0
	current_value = 50
	for rotation in rotations:
		direction = determine_direction(rotation)
		current_value, zero_hits = rotate_valv(current_value, direction)
		total_zero_hits += zero_hits
        
	return total_zero_hits, start_time


if __name__ == "__main__":
	result, start_time = process_rotations()
	print(f"Time taken: {time.time() - start_time} seconds")
	print(f"Number of times valve rotated past 0 or landed on 0: {result}")
    
