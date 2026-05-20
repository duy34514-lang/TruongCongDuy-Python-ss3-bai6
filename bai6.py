while True:
    quantity = int(input('số lượng nhân viên muốn nhập'))
    for item in range(quantity):
        name = input(f'nhập tên nhân viên {item + 1} ').strip()
        while True:
            day = int(input('số ngày đi làm'))
            if 0 > day or day > 31:
                print('ngày không hợp lệ, vui lòng nhập lại')
                continue
            break
        print('tên: ', name)
        print('số ngày đi làm: ', day)
        print('cần chuyên cần hơn' if day < 20 else 'nhân viên chuyên cần')

    choi = input('bạn muốn tiếp tục y/n').lower()
    if choi == 'n':
        break
