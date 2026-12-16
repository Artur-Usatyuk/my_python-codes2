def open_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            print("OK")
    except IOError:
        print("Caught the I/O error")
    finally:
        print("Done")
open_file(input())
open_file(input())