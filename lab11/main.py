import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

#задание1
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

plt.plot(days, visitors, marker = 'o') #расставление обозначений на иксе и игреке
plt.title('Посещения библиотеки за неделю')
plt.xlabel('День недели')
plt.ylabel('Посетители, чел.')
plt.grid(True) #включение координатной сетки

plt.savefig(charts / "01_library.png")

#задание2
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots() #создание риснука: fig - рисунок, ax - область с графиком
bars = ax.bar(courses, students)
ax.bar_label(bars) #создаём по иксу и игрику столбцы
ax.set_title("Запись на факультативы")
ax.set_xlabel("Факультатив")
ax.set_ylabel("Студенты, чел.")
ax.set_ylim(0, 40)

fig.savefig(charts / "02_courses.png")

#задание3
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

fig, ax = plt.subplots() #создание риснука: fig - рисунок, ax - область с графиком
ax.hist(travel_minutes, bins=6)
ax.set_title('Время на дорогу до университета')
ax.set_xlabel('Время, мин')
ax.set_ylabel('Число студентов')
ax.grid(axis="y") #создаём сетку по осям. можно both чтобы для обоих

fig.savefig(charts / "03_travel_time.png")

#задание4
study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

fig, ax = plt.subplots()
ax.scatter(study_hours, test_score, s=70, alpha=0.7) #s - размер точек, alpha - их прозрачность
ax.set_title("Подготовка и результат теста")
ax.set_xlabel("Подготовка, часы")
ax.set_ylabel("Баллы")

fig.savefig(charts / '04_study_score.png')

#задание5
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
fig.suptitle('Данные студенческого кампуса')

axes[0].plot(days, visitors, marker='o')
axes[0].set_title("Посещения библиотеки")
axes[0].set_xlabel("День недели")
axes[0].set_ylabel("Посетители, чел.")

axes[1].bar_label(axes[1].bar(courses, students))
axes[1].set_title("Запись на факультативы")
axes[1].set_xlabel("Факультатив")
axes[1].set_ylabel("Студенты, чел.")

fig.savefig(charts / '05_two_panels.png')