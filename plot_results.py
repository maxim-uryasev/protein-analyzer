import matplotlib.pyplot as plt

sizes = [1000, 10000]
threaded = [0.072, 0.947]
process = [0.519, 0.783]

plt.figure(figsize=(10, 6))
plt.plot(sizes, threaded, 's-', label='Многопоточный (4 потока)', linewidth=2, markersize=8)
plt.plot(sizes, process, '^-', label='Многопроцессный (4 процесса)', linewidth=2, markersize=8)
plt.xlabel('Количество последовательностей')
plt.ylabel('Время выполнения (секунд)')
plt.title('Сравнение многопоточности и многопроцессности')
plt.legend()
plt.grid(True)
plt.savefig('comparison.png')
plt.show()