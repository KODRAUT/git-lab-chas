def main():
    try:
        total_minutes = int(input("Введіть кількість хвилин: "))
    except ValueError:
        print("Потрібне ціле число.")
        return

    if total_minutes < 0:
        print("Введіть число від нуля.")
        return

    hours, minutes = divmod(total_minutes, 60)
    print(f"Годин: {hours}, хвилин: {minutes}.")


if __name__ == "__main__":
    main()
