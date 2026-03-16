# Шифр простой замены
def simple_substitution_cipher(key, message, mode='encrypt', language='rus'):
    if language == 'rus':
        alphabet = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
    elif language == 'eng':
        alphabet = 'abcdefghijklmnopqrstuvwxyz'
    else:
        print("Неверный выбор языка. Доступны варианты: 'rus' или 'eng'.")
        return None
    if mode == 'decrypt':
        key = ''.join([alphabet[key.index(character)] for character in alphabet])
    result = ''
    for character in message:
        if character.lower() in alphabet:
            if character.isupper():
                result += key[alphabet.index(character.lower())].upper()
            else:
                result += key[alphabet.index(character.lower())]
        else:
            result += character
    return result


# Аффинный шифр
def affine_encrypt(text, a, b, alphabet):
    m = len(alphabet)
    encrypted_text = ''
    for char in text:
        if char.upper() in alphabet:
            x = alphabet.index(char.upper())
            y = ((a * x) + b) % m
            encrypted_char = alphabet[y]
            if char.islower():
                encrypted_text += encrypted_char.lower()
            else:
                encrypted_text += encrypted_char
        else:
            encrypted_text += char
    return encrypted_text


def affine_decrypt(encrypted_text, a, b, alphabet):
    m = len(alphabet)
    decrypted_text = ''
    a_reverse = pow(a, -1, m)
    for char in encrypted_text:
        if char.upper() in alphabet:
            y = alphabet.index(char.upper())
            x = (a_reverse * (y - b)) % m
            decrypted_char = alphabet[x]
            if char.islower():
                decrypted_text += decrypted_char.lower()
            else:
                decrypted_text += decrypted_char
        else:
            decrypted_text += char
    return decrypted_text


# Аффинный рекуррентный шифр
def affine_recurrent_encrypt(text, a1, b1, a2, b2, alphabet):
    m = len(alphabet)
    encrypted_text = ''
    key_a1, key_a2 = a1, a2
    key_b1, key_b2 = b1, b2
    for char in text:
        if char.upper() in alphabet:
            x = alphabet.index(char.upper())
            y = ((key_a1 * x) + key_b1) % m
            encrypted_char = alphabet[y]
            if char.islower():
                encrypted_text += encrypted_char.lower()
            else:
                encrypted_text += encrypted_char
            key_a_next = (key_a1 * key_a2) % m
            key_b_next = (key_b1 + key_b2) % m
            key_a1, key_a2 = key_a2, key_a_next
            key_b1, key_b2 = key_b2, key_b_next
        else:
            encrypted_text += char
    return encrypted_text


def affine_recurrent_decrypt(encrypted_text, a1, b1, a2, b2, alphabet):
    m = len(alphabet)
    decrypted_text = ''
    key_a1, key_a2 = a1, a2
    key_b1, key_b2 = b1, b2
    for char in encrypted_text:
        if char.upper() in alphabet:
            y = alphabet.index(char.upper())
            a_reverse = pow(key_a1, -1, m)
            x = (a_reverse * (y - key_b1)) % m
            decrypted_char = alphabet[x]
            if char.islower():
                decrypted_text += decrypted_char.lower()
            else:
                decrypted_text += decrypted_char
            key_a_next = (key_a1 * key_a2) % m
            key_b_next = (key_b1 + key_b2) % m
            key_a1, key_a2 = key_a2, key_a_next
            key_b1, key_b2 = key_b2, key_b_next
        else:
            decrypted_text += char
    return decrypted_text


russian = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
english = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


# Выбор шифра
def choose_cipher():
    print('Выберите шифр:')
    print('1. Шифр простой замены')
    print('2. Аффинный шифр')
    print('3. Аффинный рекуррентный шифр')
    choice = input('Введите номер (1, 2 или 3): ').strip().lower()
    if choice in ['1']:
        return 'simple'
    elif choice in ['2']:
        return "affine"
    elif choice in ["3"]:
        return 'affine_recurrent'
    else:
        print('Неверный выбор. Попробуйте еще раз!')
        return choose_cipher()


# Выбор языка
def choose_language():
    print('Выберите язык:')
    print('1. Русский')
    print('2. Английский')
    choice = input('Введите номер (1 или 2): ').strip().lower()
    if choice in ['1']:
        return 'rus', russian
    elif choice in ['2']:
        return 'eng', english
    else:
        print('Неверный выбор. Попробуйте еще раз!')
        return choose_language()


# Выбор действия
def choose_action():
    print('Выберите действие:')
    print('1. Зашифровать')
    print('2. Расшифровать')
    choice = input('Введите номер (1 или 2): ').strip().lower()
    if choice in ['1']:
        return 'encrypt'
    elif choice in ['2']:
        return 'decrypt'
    else:
        print('Неверный выбор. Попробуйте еще раз!')
        return choose_action()


# Основной код
def main():
    cipher = choose_cipher()
    language, alphabet = choose_language()
    action = choose_action()
    text = input('Введите текст: ')

    if cipher == 'affine':
        a = int(input('Введите ключ a (должен быть взаимно простым с размером алфавита): '))
        b = int(input('Введите ключ b: '))
        if action == "encrypt":
            result = affine_encrypt(text, a, b, alphabet)
            print('Зашифрованный текст:', result)
        else:
            result = affine_decrypt(text, a, b, alphabet)
            print('Расшифрованный текст:', result)
    elif cipher == 'simple':
        key = input('Введите ключевую строку (все буквы алфавита в новом порядке): ')
        if action == 'encrypt':
            result = simple_substitution_cipher(key, text, mode='encrypt', language=language)
            print('Зашифрованный текст:', result)
        else:
            result = simple_substitution_cipher(key, text, mode='decrypt', language=language)
            print('Расшифрованный текст:', result)
    elif cipher == 'affine_recurrent':
        a1 = int(input('Введите a1 для первого ключа (должен быть взаимно простым с размером алфавита): '))
        b1 = int(input('Введите b1 для первого ключа: '))
        a2 = int(input('Введите a2 для второго ключа (должен быть взаимно простым с размером алфавита): '))
        b2 = int(input('Введите b2 для второго ключа: '))
        if action == 'encrypt':
            result = affine_recurrent_encrypt(text, a1, b1, a2, b2, alphabet)
            print('Зашифрованный текст:', result)
        else:
            result = affine_recurrent_decrypt(text, a1, b1, a2, b2, alphabet)
            print('Расшифрованный текст:', result)



if __name__ == "__main__":
    main()
