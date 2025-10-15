def main():
    print("🧮 Простой калькулятор")
    print("Выберите операцию:")
    print("1. Сложение")
    print("2. Вычитание")
    print("3. Умножение")
    print("4. Деление")

choice = input("Введите номер операции (1/2/3/4): ")

if choice not in ('1', '2', '3', '4'):
    print("❌ Неверный ввод. Попробуйте снова.")
    

try:
    num1 = float(input("Введите первое число: "))
    num2 = float(input("Введите второе число: "))
except ValueError:
    print("❌ Пожалуйста, введите корректное число.")
    

if choice == '1':
    result = num1 + num2
    print(f"✅ Результат: {num1} + {num2} = {result}")
elif choice == '2':
    result = num1 - num2
    print(f"✅ Результат: {num1} - {num2} = {result}")
elif choice == '3':
    result = num1 * num2
    print(f"✅ Результат: {num1} × {num2} = {result}")
elif choice == '4':
    if num2 == 0:
        print("❌ Ошибка: деление на ноль невозможно!")
    else:
        result = num1 / num2
        print(f"✅ Результат: {num1} ÷ {num2} = {result}")

if __name__ == "__main__":

    main ()