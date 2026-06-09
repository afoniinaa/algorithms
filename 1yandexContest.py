def is_valid_move(board, x, y):
    if 0 <= x < 8 and 0 <= y < 8:
        if board[x][y] == 0:
            return True
    return False


def is_bitten(x, y, target_x, target_y):
    if target_y - y == 1 and (abs(target_x - x) == 1):
        return True
    return False


def knight_path(board, x, y, target_x, target_y, visited):
    if x == target_x and y == target_y:
        return [(x, y)]

    knight_directions = [(1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1), (2, 1)]

    for dx, dy in knight_directions:
        new_x = x + dx
        new_y = y + dy

        if is_valid_move(board, new_x, new_y) and not (is_bitten(new_x, new_y, target_x, target_y)):
            if (new_x, new_y) not in visited:
                visited.add((new_x, new_y))
                path = knight_path(board, new_x, new_y, target_x, target_y, visited)
                if path:
                    return [(x, y)] + path

    return []


def main():
    with open('in.txt', 'r') as file:
        data = file.readlines()

    knight_x, knight_y = ord(tuple(data[0][:2])[0]) - ord('a'), int(tuple(data[0][:2])[1]) - 1
    pawn_x, pawn_y = ord(tuple(data[1][:2])[0]) - ord('a'), int(tuple(data[1][:2])[1]) - 1

    chess_board = [[0] * 8 for _ in range(8)]
    visited = {(knight_x, knight_y)}
    path = knight_path(chess_board, knight_x, knight_y, pawn_x, pawn_y, visited)

    with open('out.txt', 'w') as file:
        if path:
            for x, y in path:
                file.write(f"{chr(ord('a') + x)}{y + 1}\n")
        else:
            file.write("No route.")


if __name__ == '__main__':
    main()
