import numpy as np
from math import gcd


# Общие функции
def get_valid_input(prompt, validation_func, error_msg="Неверный ввод. Попробуйте снова."):
    while True:
        try:
            value = input(prompt)
            if validation_func(value):
                return value
            print(error_msg)
        except:
            print(error_msg)


def create_key_matrix(size):
    key_matrix = []
    print(f'Введите значения матрицы {size}x{size} (по строкам):')
    for i in range(size):
        while True:
            row_input = get_valid_input(
                f'Введите {size} значения для строки {i + 1}: ',
                lambda x: len(x.split()) == size,
                f'Неверное количество значений. Нужно ввести ровно {size} числа.'
            )
            try:
                row = list(map(int, row_input.split()))
                key_matrix.append(row)
                break
            except ValueError:
                print("Ошибка: вводите только целые числа, разделенные пробелами.")
    return np.array(key_matrix)


def text_in_numbers(text, alphabet='АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'):
    return [alphabet.index(char.upper()) for char in text if char.upper() in alphabet]


def numbers_in_text(numbers, alphabet='АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'):
    return ''.join([alphabet[num] for num in numbers])


# Функции для обычного шифра Хилла
def hill_inv_matrix(matrix, size):
    mod = 33
    det = int(round(np.linalg.det(matrix)))
    if det == 0:
        return None  # Обратной матрицы не существует
    det = det % mod
    if gcd(det, mod) != 1:
        return None

    det_inv = pow(det, -1, mod)  # Модулярное обратное для определителя
    adjugate = np.linalg.inv(matrix) * det  # Присоединенная матрица
    adjugate = np.round(adjugate).astype(int)  # Округление до целых чисел
    inv_matrix = (adjugate * det_inv) % mod  # Обратная матрица
    return inv_matrix


def hill_encrypt(plaintext, key_matrix, alphabet='АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'):
    size = len(key_matrix)
    mod = len(alphabet)
    text_num = text_in_numbers(plaintext, alphabet)

    # Дополнение текста, если его длина не кратна размеру матрицы
    if len(text_num) % size != 0:
        text_num += [0] * (size - len(text_num) % size)

    ciphernum = []
    for i in range(0, len(text_num), size):
        block = text_num[i:i + size]
        vector = np.array(block).reshape(size, 1)
        encrypted_block = np.dot(key_matrix, vector) % mod
        ciphernum.extend(encrypted_block.flatten().tolist())

    return numbers_in_text(ciphernum, alphabet)


def hill_decrypt(ciphertext, key_matrix, alphabet='АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'):
    size = len(key_matrix)
    mod = len(alphabet)
    inv_key_matrix = hill_inv_matrix(key_matrix, size)
    if inv_key_matrix is None:
        return 'Невозможно дешифровать: матрица необратима.'

    ciphernum = text_in_numbers(ciphertext, alphabet)
    plaintext_numbers = []
    for i in range(0, len(ciphernum), size):
        block = ciphernum[i:i + size]
        vector = np.array(block).reshape(size, 1)
        decrypted_block = np.dot(inv_key_matrix, vector) % mod
        plaintext_numbers.extend(decrypted_block.flatten().tolist())

    return numbers_in_text(plaintext_numbers, alphabet)


# Функции для рекуррентного шифра Хилла
def rechill_inv_matrix(matrix, mod):
    det = int(round(np.linalg.det(matrix)))  
    det = det % mod
    if det == 0 or gcd(det, mod) != 1:
        raise ValueError('Матрица не имеет обратной!')

    det_inv = pow(det, -1, mod)
    ad_matrix = np.round(det * np.linalg.inv(matrix)).astype(int)
    ad_matrix = ad_matrix % mod
    inverse = (det_inv * ad_matrix) % mod
    return inverse.astype(int)


def rechill_encrypt(text, key_matrix1, key_matrix2, alphabet='АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'):
    mod = len(alphabet)
    block_size = len(key_matrix1)
    ciphertext = ''
    # Текст в числовые значения
    text = ''.join(filter(lambda x: x in alphabet, text.upper()))
    text_numbers = [alphabet.index(char) for char in text]
    # Дополняем если не кратно
    padding_length = (block_size - len(text_numbers) % block_size) % block_size
    text_numbers.extend([0] * padding_length)
    blocks = [text_numbers[i:i + block_size] for i in range(0, len(text_numbers), block_size)]
    curr_key = key_matrix1
    prev_key = key_matrix1
    prevx2_key = None

    for block in blocks:
        block_vector = np.array(block).reshape(block_size, 1)
        encrypted_block = np.dot(curr_key, block_vector) % mod
        ciphertext += ''.join(alphabet[num] for num in encrypted_block.ravel())
        # Обновляем ключи
        if prevx2_key is None:
            curr_key = key_matrix2
            prevx2_key = prev_key
            prev_key = key_matrix2
        else:
            new_key = np.dot(prevx2_key, prev_key)
            prevx2_key = prev_key
            prev_key = new_key
            curr_key = new_key
    return ciphertext


def rechill_decrypt(ciphertext, key_matrix1, key_matrix2, alphabet='АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'):
    mod = len(alphabet)
    block_size = len(key_matrix1)
    text = ''
    ciphertext_numbers = [alphabet.index(char) for char in ciphertext]
    blocks = [ciphertext_numbers[i:i + block_size] for i in range(0, len(ciphertext_numbers), block_size)]

    try:
        key_matrix1_inv = rechill_inv_matrix(key_matrix1, mod)
        key_matrix2_inv = rechill_inv_matrix(key_matrix2, mod)
    except ValueError as e:
        print(e)
        return None
    curr_key_inv = key_matrix1_inv
    prev_key = key_matrix1
    prevx2_key = None

    for block in blocks:
        block_vector = np.array(block).reshape(block_size, 1)
        decrypted_block = np.dot(curr_key_inv, block_vector) % mod
        text += ''.join(alphabet[int(num)] for num in decrypted_block.ravel())
        if prevx2_key is None:
            curr_key_inv = key_matrix2_inv
            prevx2_key = prev_key
            prev_key = key_matrix2
        else:
            new_key = np.dot(prevx2_key, prev_key)
            new_key_inv = rechill_inv_matrix(new_key, mod)
            prevx2_key = prev_key
            prev_key = new_key
            curr_key_inv = new_key_inv

    return text


# Основная программа
def main():
    while True:
        print('Выберите шифр:')
        print('1. Обычный шифр Хилла')
        print('2. Рекуррентный шифр Хилла')

        cipher_choice = get_valid_input(
            'Ваш выбор: ',
            lambda x: x in ['1', '2'],
            'Пожалуйста, введите 1 или 2'
        )

        print('Выберите действие:')
        print('1. Зашифровать текст')
        print('2. Расшифровать текст')

        action_choice = get_valid_input(
            'Ваш выбор: ',
            lambda x: x in ['1', '2'],
            'Пожалуйста, введите 1 или 2'
        )

        print('Выберите размер матрицы ключа (2 или 3):')
        size = get_valid_input(
            'Размер: ',
            lambda x: x in ['2', '3'],
            'Пожалуйста, введите 2 или 3'
        )
        size = int(size)

        if cipher_choice == '1':  # Обычный шифр Хилла
            key_matrix = create_key_matrix(size)
            print('\nМатрица ключа:')
            for row in key_matrix:
                print(f'[{" ".join(map(str, row))}]')

            if action_choice == '1':
                plaintext = input('\nВведите текст для шифрования: ')
                ciphertext = hill_encrypt(plaintext, key_matrix)
                print('\nЗашифрованный текст:', ciphertext)
            else:
                ciphertext = input('\nВведите текст для дешифрования: ')
                plaintext = hill_decrypt(ciphertext, key_matrix)
                print('\nРасшифрованный текст:', plaintext)
        else:  # Рекуррентный шифр Хилла
            print('\nВведите первую матрицу ключа:')
            key_matrix1 = create_key_matrix(size)
            print('\nМатрица ключа 1:')
            for row in key_matrix1:
                print(f'[{" ".join(map(str, row))}]')

            print('\nВведите вторую матрицу ключа:')
            key_matrix2 = create_key_matrix(size)
            print('\nМатрица ключа 2:')
            for row in key_matrix2:
                print(f'[{" ".join(map(str, row))}]')

            if action_choice == '1':
                plaintext = input('\nВведите текст для шифрования: ')
                ciphertext = rechill_encrypt(plaintext, key_matrix1, key_matrix2)
                print('\nЗашифрованный текст:', ciphertext)
            else:
                ciphertext = input('\nВведите текст для расшифровки: ')
                plaintext = rechill_decrypt(ciphertext, key_matrix1, key_matrix2)
                print('\nРасшифрованный текст:', plaintext if plaintext is not None else "Ошибка расшифровки")

        input("\nНажмите Enter чтобы продолжить...")


if __name__ == '__main__':
    main()
