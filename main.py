from pprint import pprint
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)
# pprint(contacts_list)

# Задание 1
for contact in contacts_list[1:]:  # Пропускаем заголовок
    # Объединяем первые три поля (lastname, firstname, surname) в одну строку
    fio = ' '.join([contact[0], contact[1], contact[2]]).strip()
    parts = fio.split()  # Разбиваем по пробелам
    # print(parts)

    # Заполняем lastname, firstname, surname в зависимости от количества частей
    if len(parts) >= 3:
        contact[0], contact[1], contact[2] = parts[0], parts[1], parts[2]
    elif len(parts) == 2:
        contact[0], contact[1] = parts[0], parts[1]
        contact[2] = ''  # Отчество отсутствует
    elif len(parts) == 1:
        contact[0] = parts[0]
        contact[1], contact[2] = '', ''  # Имя и отчество отсутствуют

#Вывод результата
#pprint(contacts_list)

# Задание 2

import re

for contact in contacts_list:
    if contact[5]:
        text = contact[5]
        pattern = r"(\+7|8|\b7)[\s\-]?\(?(\d{3})\)?[\s\-]?(\d{3})[\s\-]?(\d{2})[\s\-]?(\d{2})(?:\s*[\(]?(?:доб\.?|доборн\.?|доп\.?)\s*(\d+)\)?)?"


        def format_phone(match):
            base = f"+7({match.group(2)}){match.group(3)}-{match.group(4)}-{match.group(5)}"
            ext = match.group(6)
            return f"{base} доб.{ext}" if ext else base


        result = re.sub(pattern, format_phone, text)
        # print(result)

# Задание 3: Объединение дублирующихся записей
unique_contacts = {}
headers = contacts_list[0]

for contact in contacts_list[1:]:
    key = (contact[0], contact[1], contact[2])  # ФИО как ключ

    if key not in unique_contacts:
        unique_contacts[key] = contact
    else:
        # Объединяем информацию из дублирующихся записей
        existing_contact = unique_contacts[key]
        for i in range(len(contact)):
            if not existing_contact[i] and contact[i]:
                existing_contact[i] = contact[i]

# Формируем итоговый список контактов
result_list = [headers] + list(unique_contacts.values())


# Запись в файл
with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  # Вместо contacts_list подставьте свой список
  datawriter.writerows(result_list)

print("Файл успешно обработан и сохранен как phonebook.csv")
                        
                         
                          
                         