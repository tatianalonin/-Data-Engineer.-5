# 1. Рассчет общей выручки (цена * количество для всех записей)
def total_revenue(p):
    revenue = 0
    for item in p:
        revenue += item["price"] * item["quantity"]
    return  revenue   
# --------------------------------------------------------------------

# 2. Возвращает словарь, где ключ — категория, а значение — список уникальных товаров в этой категории.
def items_by_category(p):
    result = dict()
    
    # создание списка уникальных категорий
    categ_lst = list(set([item["category"] for item in p]))
    
    # Создание списка уникальных товаров для каждой категории, занесение результата в словарь
    for categ in categ_lst:
        good_lst = list(set([item["item"] for item in p if item["category"] == categ]))
        result[categ] = good_lst
    return result
# --------------------------------------------------------------------

# 3. Все покупки, где цена товара больше или равна min_price
def expensive_purchases(p, min_price):
    return [item for item in p if item["price"] >= min_price]
# --------------------------------------------------------------------

# 4. Рассчет средней цены товаров по каждой категории
def average_price_by_category(p):
     result = dict()
     
     # создание списка уникальных категорий
     categ_lst = list(set([item["category"] for item in p]))
     
     # создание списка цен товаров для каждой категории, расчет среднего значения,
     # занесение результата в словарь
     for categ in categ_lst:
        price_lst = list(set([item["price"] for item in p if item["category"] == categ]))
        result[categ] = sum(price_lst)/len(price_lst)
     return result
# --------------------------------------------------------------------

# 5. Опеределение категории, в которой куплено больше всего единиц товаров
def most_frequent_category(p):
    
    max = 0
    result = ''
    
     # создание списка уникальных категорий
    categ_lst = list(set([item["category"] for item in p]))
    
    # Для каждой категории создается список из количества товаров, купленных в этой категории.
    # Затем суммарное количество купленных товаров сравнивается с максимальным значением.
    # Если оно превышает максимальное значение, то это новое максимальное значение сохраняется в переменную max,
    # а в переменную result - соответствующее значение категории.
    for categ in categ_lst:
        quant_lst = [item["quantity"] for item in p if item["category"] == categ]
        if sum(quant_lst) > max:
            max = sum(quant_lst)
            result = categ
            
    return result
# --------------------------------------------------------------------

purchases = [
    {"item": "apple", "category": "fruit", "price": 1.2, "quantity": 10},
    {"item": "banana", "category": "fruit", "price": 0.5, "quantity": 5},
    {"item": "milk", "category": "dairy", "price": 1.5, "quantity": 2},
    {"item": "bread", "category": "bakery", "price": 2.0, "quantity": 3},
]

min_price = float(input('Введите минимальную цену'))

try:
    line1 = f'Общая выручка: {total_revenue(purchases)}'
    line2 = f'Товары по категориям: {items_by_category(purchases)}'
    line3 = f'Покупки дороже {min_price}: {expensive_purchases(purchases, min_price)}'
    line4 = f'Средняя цена по категориям: {average_price_by_category(purchases)}'
    line5 = f'Категория с наибольшим количеством проданных товаров: {most_frequent_category(purchases)}'
    print(line1)
    print(line2)
    print(line3)
    print(line4)
    print(line5)
except Exception as e:
    print("Произошла ошибка:", e)
    
res = input(f'Вы хотите записать результаты в файл? Y/N')

if res == 'Y':
    f_parh = input('Введите путь к папке, где хотите сохранить файл')
    f_parh = f'{f_parh}\output.txt'
    try:
        with open(f_parh, "w", encoding="utf-8") as f:
            f.write(f"{line1}\n{line2}\n{line3}\n{line4}\n{line5}\n")
        print(f'Файл output.txt успешно сохранен: {f_parh}')
    except Exception as e:
        print("Произошла ошибка при записи файла:", e)
else:
    print(f'Спасибо! Ждем Вас снова.')        
        