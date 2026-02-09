from django.shortcuts import render, redirect
from django.http import HttpResponse

# Create your views here.
def studentGrade(student_name:str, student_grade:str):
    final_grade = ""
    if student_grade >= 70:
        final_grade = "A"

    elif student_grade <= 70 and student_grade >= 60:
        final_grade = "B"

    elif student_grade <= 60 and student_grade >= 50:
        final_grade = "C"

    else:
        final_grade = "D"
    
    return f"Student Name: {student_name}\nStudent Grade: {final_grade}"
def fizz_buzz(number:int):
    
    if number % 3 == 0 and number % 5 == 0:
        return "Fizz Buzz"
    elif number % 3 == 0:
        return "Fizz"
    elif number % 5 == 0:
        return "Buzz"
    else:
        return "Not Fizz and Not Buzz"
def words_formatter(word):
    reversed_word = []

    for letter in reversed(word):
        reversed_word.append(letter)

    reversed_word = "".join(reversed_word)
    return f"This word '{word}' is {len(word)} letters.\nAnd this is the reversed word '{reversed_word}'."

def home_page(request):
    if request.method == "POST":
        if "fizz-buzz" in request.POST:
            return redirect("fizzbuzz")
        
        if "word-formatter" in request.POST:
            return redirect("word_formatter")
        
        if "student-grade" in request.POST:
            return redirect("student_grade")

    return render(request, "index.html")

num_value = ""
def fizzbuzz(request):
    global num_value
    if request.method == 'POST':
        if "submit" in request.POST:
            print("submit")
            num_value = fizz_buzz(int(request.POST.get("number")))
            return HttpResponse(num_value)
    return render(request, "fizzbuzz.html")

def word_formatter(request):
    if request.method == 'POST':
        if "formate" in request.POST:
            word = request.POST.get("word")

            return HttpResponse(words_formatter(word))

    return render(request, "word_formatter.html")

result = ""
def student_grade(request):
    if request.method == 'POST':
        if "result" in request.POST:
            name = request.POST.get("name")
            grade = int(request.POST.get("grade"))

            print(name)
            print(grade)

            result = studentGrade(name, grade)
            return HttpResponse(result)
    return render(request, "student_grade.html")
