from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def read_pos(message):
    try:
        return int(input(message))
    except ValueError:
        raise ValueError('Vi tri phai la so nguyen')


def main():
    route = make_route()
    while True:
        print('\n===== AHAMOVE - LO TRINH HOM NAY =====')
        print('1. Xem lo trinh\n2. Chen diem dung\n3. Xoa diem dung\n4. Sap lai lo trinh\n5. Thoat')
        try:
            choice = input('Chon chuc nang (1-5): ').strip()
            if choice == '1':
                print(' -> '.join(f'{i + 1}. {name}' for i, name in enumerate(route)))
            elif choice == '2':
                pos = read_pos('Vi tri chen: ')
                name = input('Ten diem dung: ')
                moves = insert_stop(route, pos, name)
                print(f'Da chen vao vi tri {pos} (dich {moves} diem).')
            elif choice == '3':
                pos = read_pos('Vi tri xoa: ')
                name, moves = remove_stop(route, pos)
                print(f'Da xoa {name} (dich {moves} diem).')
            elif choice == '4':
                print('1. Dao nguoc\n2. Bat dau tu diem thu k')
                action = input('Chon: ').strip()
                if action == '1':
                    swaps = reverse_route(route)
                    print(f'Da dao nguoc ({swaps} lan doi cho).')
                elif action == '2':
                    k = read_pos('Bat dau tu diem thu: ')
                    swaps = rotate_route(route, k)
                    print(f'Da xoay ({swaps} lan doi cho).')
                else:
                    print('Lua chon khong hop le.')
            elif choice == '5':
                print('Chuc tai xe giao hang thuan loi!')
                break
            else:
                print('Lua chon khong hop le, vui long nhap so tu 1 den 5.')
        except ValueError as error:
            print('Loi:', error)
        except EOFError:
            break


if __name__ == '__main__':
    main()
