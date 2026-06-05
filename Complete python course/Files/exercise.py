"""
sample `questions.txt` file:
1+1=2
2+2=4
8-4=4
task description:
- read from `questions.txt`
- for each question, print out the question and and wait for the user's answer
    for example, for the first question, print out: `1+1=`
- after the user answers all the questions, calculate her score and write it to the `result.txt` file
    the result should be in such format: `Your final score is n/m.`
    where n and m are the number of correct answers and the maximum score respectively
"""
# your code starts here:

questions = open("questions.txt", "r")
all_questions = [question.strip().split("=") for question in questions.readlines()]
questions.close()

correct_answers = 0

for question, answer in all_questions:
    user_ans = input(f"{question}=")

    if user_ans == answer:
        correct_answers += 1

result = open("result.txt", "w")
result.write(f"Your final score is {correct_answers}/{len(all_questions)}.")


def find_in(iterable, finder, expected):
    for i in iterable:
        if finder(i) == expected:
            return i


print(find_in(["Rolf", "Jose"], lambda x: x, "Jose"))
