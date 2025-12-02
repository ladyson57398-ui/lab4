#!/usr/bin/env python3
import sys
from itertools import groupby
from operator import itemgetter

SEPARATOR = '\t'

def read_mapper_output(file, separator=SEPARATOR):
    for line in file:
        yield line.rstrip().split(separator, 1)

def main():
    data = read_mapper_output(sys.stdin)
    
    # Групуємо послідовні рядки за ключем (Валютна пара)
    for current_pair, group in groupby(data, itemgetter(0)):
        total_volume = 0
        try:
            # Сумуємо всі значення 'Обсяг' для поточної Валютної пари
            for pair, volume_str in group:
                total_volume += float(volume_str)
                
            # Виводимо кінцевий результат
            print(f"{current_pair}{SEPARATOR}{total_volume}")
            
        except ValueError:
            # Обробка помилок, якщо Volume не є числом (наприклад, заголовок)
            sys.stderr.write(f"Skipping non-numeric value for pair: {current_pair}\n")
            pass

if __name__ == "__main__":
    main()