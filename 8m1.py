def enroll_student(course, name):
    if name not in course:
        course[name] = []


def add_score(course, name, score):
    if name in course:
        course[name].append(score)
        return True
    return False


def get_average(course, name=None):
    if name != None:
        if name not in course:
            return None

        if len(course[name]) == 0:
            return 0.0

        return sum(course[name]) / len(course[name])

    result = {}

    for student in course:
        if len(course[student]) == 0:
            result[student] = 0.0
        else:
            result[student] = sum(course[student]) / len(course[student])

    return result


course = {}

name = input("Talaba ismi: ")

enroll_student(course, name)

score1 = float(input("1-ball: "))
score2 = float(input("2-ball: "))

add_score(course, name, score1)
add_score(course, name, score2)

print("O'rtacha baho:", get_average(course, name))
print("Barcha talabalar:", get_average(course))