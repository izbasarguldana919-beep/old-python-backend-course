# Лабораторная работа 1
from datetime import date


def main():
    name = input("Ассаляму алейкум! Атыңыз кім? ").strip()

    while True:
        try:
            year = int(input("Туған жылыңызды енгізіңіз: "))
            current_year = date.today().year
            if 1900 <= year <= current_year:
                break
            print(f"Жылды 1900 және {current_year} аралығында енгізіңіз.")
        except ValueError:
            print("Тек сан енгізіңіз, мысалы: 1995")

    age = current_year - year

    print(f"Уа алейкум ассалам, {name}!")
    print(f"{current_year} жылдың соңында сіз {age} жаста боласыз.")


if __name__ == "__main__":
    main()
