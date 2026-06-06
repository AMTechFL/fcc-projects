def hanoi_solver(disks):
    start_rod = list(range(disks, 0, -1))
    middle_rod = []
    end_rod = []
    moves = [f'{start_rod} {middle_rod} {end_rod}']
    
    def move_disk(src, dst):
        dst.append(src.pop())
        moves.append(f'{start_rod} {middle_rod} {end_rod}')
    
    def hanoi(n, src, aux, dst):
        if n == 1:
            move_disk(src, dst)
            return
        
        hanoi(n-1, src, dst, aux)
        move_disk(src, dst)
        hanoi(n-1, aux, src, dst)

    hanoi(disks, start_rod, middle_rod, end_rod)

    return '\n'.join(moves)
