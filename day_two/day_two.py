def parse_input(file_path: str):
    intervals = []
    with open(file_path, 'r') as file:
        items = file.read().strip().split(',')
        for item in items:
            interval = item.split('-')
            intervals.append((str(interval[0]), str(interval[1])))
    return intervals

def is_id_invalid(id: str):
    for sequence_length in range(1, len(id) // 2 + 1):
        if len(id) % sequence_length != 0:
            continue
        id_splits = [id[i : i + sequence_length] for i in range(0, len(id), sequence_length)]
        sequences_seen = set(id_splits)
        if len(sequences_seen) == 1:
            return True
    return False


def count_valid_ids(file_path: str):
    lines = parse_input(file_path)
    invalid_id_count = 0
    invalid_id_sum = 0
    for line in lines:
        start, end = line
        print(f"Processing range: {start}-{end}")
        for id_num in range(int(start), int(end) + 1):
            if is_id_invalid(str(id_num)):
                invalid_id_count += 1
                invalid_id_sum += id_num

    return invalid_id_count, invalid_id_sum


if __name__ == "__main__":
    file_path = "data/input.txt"
    invalid_id_count, invalid_id_sum = count_valid_ids(file_path)
    print(f"Number of invalid IDs: {invalid_id_count}")
    print(f"Sum of invalid IDs: {invalid_id_sum}")