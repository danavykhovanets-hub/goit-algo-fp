import turtle
import math


def draw_square(t: turtle.Turtle, size: float) -> None:
    """Малює квадрат зі стороною size, починаючи з поточної позиції."""
    for _ in range(4):
        t.forward(size)
        t.left(90)


def pythagoras_tree(
    t: turtle.Turtle,
    order: int,
    size: float,
    angle_deg: float = 45.0
) -> None:
    #Рекурсивно малює дерево Піфагора.

    # 1) Малюємо поточний квадрат
    draw_square(t, size)

    if order == 0:
        return

    # 2) Переходимо у верхній лівий кут квадрата
    t.forward(size)
    t.left(90)
    t.forward(size)

    # 3) Обчислюємо розмір дочірніх квадратів:
    angle = math.radians(angle_deg)
    left_size = size * math.cos(angle)
    right_size = size * math.sin(angle)

    # --- Ліва гілка ---
    t.left(angle_deg)
    pythagoras_tree(t, order - 1, left_size, angle_deg)

    # Повертаємось у верхній лівий кут "батьківського" квадрата
    t.right(angle_deg)
    t.backward(size)

    # --- Права гілка ---
    # Переходимо у верхній правий кут батьківського квадрата
    t.right(90)
    t.forward(size)
    t.left(90)

    t.right(90 - angle_deg)
    pythagoras_tree(t, order - 1, right_size, angle_deg)

    # 4) Повертаємось у вихідну точку (нижній лівий кут батьківського квадрата)
    t.left(90 - angle_deg)
    t.backward(size)
    t.left(90)
    t.backward(size)
    t.right(90)


def run_pythagoras_tree(order: int, size: float = 120.0, angle_deg: float = 45.0) -> None:
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.title("Фрактал: Дерево Піфагора (turtle)")

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)
    t.pensize(1)

    # Стартова позиція: приблизно по центру знизу
    t.penup()
    t.goto(-size / 2, -250)
    t.setheading(0)  # дивимось вправо
    t.pendown()

    pythagoras_tree(t, order, size, angle_deg)

    screen.mainloop()


def main() -> None:
    try:
        level = int(input("Введіть рівень рекурсії (0–10): "))
        if level < 0:
            raise ValueError
    except ValueError:
        print("Некоректний ввід. Потрібно ввести ціле число ≥ 0.")
        return

    run_pythagoras_tree(level)


if __name__ == "__main__":
    main()
