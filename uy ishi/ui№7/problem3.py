def count_passing_students(grades: list[int], passingGrade: int) -> int:
	return len([i for i in grades if i>=passingGrade])

grades=[]
for i in range(int(input("o'quvchilar sonini kiriting: "))):
	grades.append(int(input(f"{i+1}-chi o'quvcining ballini kiriting: ")))
print(f"{count_passing_students(grades, int(input("O'tish ballini ko'rsating: ")))}-ta o'quvchi o'tdi")