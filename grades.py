def get_grade(score):

    if score < 0 or score > 100:
        return "yanlis bal"
    if score >= 91:
        return "A"
    if score >= 81:
        return  "B"
    if score >= 71  :
        return "C"
    if score >= 61:
        return "D"
    if score >= 51 :
        return "E"
    return "F"

def make_report(students):
    report = {}
    for name ,score in students.items():
        grade = get_grade(score)
        report[name]=grade 

    return report

print(make_report({"Aysel": 95, "Murad": 72, "Elvin": 48}))