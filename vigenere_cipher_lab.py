def prepare_text(text):
    """Приводит текст к верхнему регистру и удаляет все символы, не входящие в алфавит."""
    alphabet = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
    return ''.join([char.upper() for char in text if char.upper() in alphabet])

def char_to_index(char):
    """Преобразует символ в индекс алфавита (А=0, Б=1, ..., Я=32)."""
    alphabet = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
    return alphabet.index(char)

def index_to_char(index):
    """Преобразует индекс алфавита в символ (0=А, 1=Б, ..., 32=Я)."""
    alphabet = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
    return alphabet[index]

def extend_key(key, length):
    """Расширяет ключ до длины открытого текста (для обычного шифра Виженера)."""
    extended_key = ''
    for i in range(length):
        extended_key += key[i % len(key)]
    return extended_key

def extend_key_self_plaintext(key, plaintext):
    """Расширяет ключ для самоключа Виженера по открытому тексту."""
    extended_key = key  # Начинаем с начального ключа
    for i in range(len(key), len(plaintext)):  # Расширяем ключ символами открытого текста
        extended_key += plaintext[i]
    return extended_key

def extend_key_self_ciphertext(key, ciphertext):
    """Расширяет ключ для самоключа Виженера по шифртексту."""
    extended_key = key  # Начинаем с начального ключа
    for i in range(len(key), len(ciphertext)):  # Расширяем ключ символами шифртекста
        extended_key += ciphertext[i]
    return extended_key

def vigenere_encrypt(plaintext, key):
    """Шифрует текст с использованием шифра Виженера."""
    ciphertext = ''
    key = extend_key(key, len(plaintext))  # Расширяем ключ
    for i in range(len(plaintext)):
        char_index = char_to_index(plaintext[i])
        key_index = char_to_index(key[i])
        cipher_index = (char_index + key_index) % 33  # mod 33
        ciphertext += index_to_char(cipher_index)
    return ciphertext

def vigenere_decrypt(ciphertext, key):
    """Расшифровывает текст с использованием шифра Виженера."""
    plaintext = ''
    key = extend_key(key, len(ciphertext))  # Расширяем ключ
    for i in range(len(ciphertext)):
        char_index = char_to_index(ciphertext[i])
        key_index = char_to_index(key[i])
        plain_index = (char_index - key_index) % 33  # mod 33
        plaintext += index_to_char(plain_index)
    return plaintext

def vigenere_self_plaintext_encrypt(plaintext, key):
    """Шифрует текст с использованием самоключа Виженера по открытому тексту."""
    ciphertext = ''
    extended_key = extend_key_self_plaintext(key, plaintext)  # Расширяем ключ
    for i in range(len(plaintext)):
        char_index = char_to_index(plaintext[i])
        key_index = char_to_index(extended_key[i])
        cipher_index = (char_index + key_index) % 33  # mod 33
        ciphertext += index_to_char(cipher_index)
    return ciphertext

def vigenere_self_plaintext_decrypt(ciphertext, key):
    """Расшифровывает текст с использованием самоключа Виженера по открытому тексту."""
    plaintext = ''
    extended_key = key  # Начинаем с начального ключа
    for i in range(len(ciphertext)):
        char_index = char_to_index(ciphertext[i])
        key_index = char_to_index(extended_key[i])
        plain_index = (char_index - key_index) % 33  # mod 33
        plaintext += index_to_char(plain_index)
        if i >= len(key) - 1:  # Расширяем ключ символами открытого текста
            extended_key += plaintext[i]
    return plaintext

def vigenere_self_ciphertext_encrypt(plaintext, key):
    """Шифрует текст с использованием самоключа Виженера по шифртексту."""
    ciphertext = ''
    extended_key = key  # Начинаем с начального ключа
    for i in range(len(plaintext)):
        char_index = char_to_index(plaintext[i])
        key_index = char_to_index(extended_key[i])
        cipher_index = (char_index + key_index) % 33  # mod 33
        ciphertext += index_to_char(cipher_index)
        if i >= len(key) - 1:  # Расширяем ключ символами шифртекста
            extended_key += ciphertext[i]
    return ciphertext

def vigenere_self_ciphertext_decrypt(ciphertext, key):
    """Расшифровывает текст с использованием самоключа Виженера по шифртексту."""
    plaintext = ''
    extended_key = key  # Начинаем с начального ключа
    for i in range(len(ciphertext)):
        char_index = char_to_index(ciphertext[i])
        key_index = char_to_index(extended_key[i])
        plain_index = (char_index - key_index) % 33  # mod 33
        plaintext += index_to_char(plain_index)
        if i >= len(key) - 1:  # Расширяем ключ символами шифртекста
            extended_key += ciphertext[i]
    return plaintext

def main():
    # Выбор режима
    mode = input("Выберите режим (1 - шифр Виженера с повторением короткого лозунга, 2 - самоключ Виженера по открытому тексту, 3 - самоключ Виженера по шифртексту): ").strip()
    action = input("Выберите действие (зашифровать/расшифровать): ").strip().lower()
    key = input("Введите ключевое слово: ").strip().upper()
    key = prepare_text(key)
    text = input("Введите текст: ").strip().upper()
    text = prepare_text(text)

    if mode == '1':  # Шифр Виженера
        if action == 'зашифровать':
            result = vigenere_encrypt(text, key)
            print("Зашифрованный текст:", result)
        elif action == 'расшифровать':
            result = vigenere_decrypt(text, key)
            print("Расшифрованный текст:", result)
    elif mode == '2':  # Самоключ по открытому тексту
        if action == 'зашифровать':
            result = vigenere_self_plaintext_encrypt(text, key)
            print("Зашифрованный текст:", result)
        elif action == 'расшифровать':
            result = vigenere_self_plaintext_decrypt(text, key)
            print("Расшифрованный текст:", result)
    elif mode == '3':  # Самоключ по шифртексту
        if action == 'зашифровать':
            result = vigenere_self_ciphertext_encrypt(text, key)
            print("Зашифрованный текст:", result)
        elif action == 'расшифровать':
            result = vigenere_self_ciphertext_decrypt(text, key)
            print("Расшифрованный текст:", result)
    else:
        print("Неверный режим. Выберите 1, 2 или 3.")

if __name__ == "__main__":
    main()
