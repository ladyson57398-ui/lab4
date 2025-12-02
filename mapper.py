#!/usr/bin/env python3
import sys

# Встановлюємо роздільник табуляцію
SEPARATOR = '\t' 

for line in sys.stdin:
    # Видаляємо пробіли та розбиваємо рядок на поля
    line = line.strip()
    if not line:
        continue # Пропускаємо порожні рядки
        
    fields = line.split(',')
    
    # Припускаємо, що: Валютна пара - 1-й елемент, Обсяг - 3-й елемент (індексація з 0)
    if len(fields) >= 4 and fields[1] != 'Pair': # Пропускаємо заголовок
        pair = fields[1] # Ключ: Валютна пара
        volume = fields[3] # Значення: Обсяг
        
        # Виводимо пару 'Ключ \t Значення'
        print(f"{pair}{SEPARATOR}{volume}")