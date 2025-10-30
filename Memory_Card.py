from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QRadioButton, QButtonGroup, QGroupBox)
from PyQt5.QtCore import Qt
import random

class Question:
    def __init__(self, text, rightAnswer, wrong1, wrong2, wrong3):
        self.text = text
        self.rightAnswer = rightAnswer
        self.wrongAnswers = [wrong1, wrong2, wrong3]

questions = [
    Question('What is the capital of France?', 'Paris', 'Berlin', 'London', 'Madrid'),
    Question('What is 2 + 2?', '4', '3', '5', '6'),
    Question('What is the color of the sky?', 'Blue', 'Red', 'Green', 'Yellow'),
    Question('Which planet is known as the Red Planet?', 'Mars', 'Earth', 'Jupiter', 'Saturn'),
    Question('Which animal barks?', 'Dog', 'Cat', 'Cow', 'Fish'),
    Question('Who is the current president of the USA?', 'Donald Trump', 'Joe Biden', 'John F. Kennedy', 'George Washinton'),
    Question('What is the color of healthy grass?', 'Green', 'Blue', 'Orange', 'Yellow'),
    Question('When did Covid-19 start?', '2020', '2019', '2021', '2022'),
    Question('In which country are the pyramids of Giza?', 'Egypt', 'Taiwan', 'Sudan', 'Estonia'),
    Question('When did the USSR collapse?', '1991', '1990', '1989', '1945')    
]

random.shuffle(questions)

totalQuestions = 0
correctAnswers = 0

app = QApplication([])
mWin = QWidget()
mWin.setWindowTitle('Memory Card')
mWin.resize(300, 100)

question = QLabel('Question will appear here')
answerButton = QPushButton('Answer')

rBtn1 = QRadioButton('Opt1')
rBtn2 = QRadioButton('Opt2')
rBtn3 = QRadioButton('Opt3')
rBtn4 = QRadioButton('Opt4')

rBtnGroupBox = QGroupBox('Answer options')
AnsLayoutLineV = QVBoxLayout()
AnsLayoutLineH1 = QHBoxLayout()
AnsLayoutLineH2 = QHBoxLayout()
AnsLayoutLineH1.addWidget(rBtn1)
AnsLayoutLineH1.addWidget(rBtn2)
AnsLayoutLineH2.addWidget(rBtn3)
AnsLayoutLineH2.addWidget(rBtn4)
AnsLayoutLineV.addLayout(AnsLayoutLineH1)
AnsLayoutLineV.addLayout(AnsLayoutLineH2)
rBtnGroupBox.setLayout(AnsLayoutLineV)

rBtnGroup = QButtonGroup()
rBtnGroup.addButton(rBtn1)
rBtnGroup.addButton(rBtn2)
rBtnGroup.addButton(rBtn3)
rBtnGroup.addButton(rBtn4)

ResultGroup = QGroupBox('Test result')
resultText = QLabel('status')
correctAnswer = QLabel('correct answer')
ResultLayoutV = QVBoxLayout()
ResultLayoutV.addWidget(resultText, alignment=Qt.AlignCenter)
ResultLayoutV.addWidget(correctAnswer, alignment=Qt.AlignCenter)
ResultGroup.setLayout(ResultLayoutV)

mLayout = QVBoxLayout()
mLayout.addWidget(question)
mLayout.addWidget(rBtnGroupBox)
mLayout.addWidget(ResultGroup)
mLayout.addWidget(answerButton)

mWin.setLayout(mLayout)
ResultGroup.hide()

correctAns = ''
questionIndex = -1

def showResult():
    rBtnGroupBox.hide()
    ResultGroup.show()
    answerButton.setText('Next question')

def showQuestion():
    ResultGroup.hide()
    rBtnGroupBox.show()
    answerButton.setText('Answer')
    rBtnGroup.setExclusive(False)
    for btn in [rBtn1, rBtn2, rBtn3, rBtn4]:
        btn.setChecked(False)
    rBtnGroup.setExclusive(True)

def ask(q: Question):
    global correctAns
    correctAns = q.rightAnswer
    question.setText(q.text)

    answers = q.wrongAnswers + [q.rightAnswer]
    random.shuffle(answers)

    for btn, text in zip([rBtn1, rBtn2, rBtn3, rBtn4], answers):
        btn.setText(text)

    showQuestion()

def checkAnswer():
    global correctAnswers, totalQuestions
    selectedBtn = rBtnGroup.checkedButton()
    if selectedBtn:
        totalQuestions += 1
        if selectedBtn.text() == correctAns:
            correctAnswers += 1
            showCorrect(True)
        else:
            showCorrect(False)
    printStats()

def showCorrect(isCorrect):
    resultText.setText('Correct' if isCorrect else 'Incorrect')
    correctAnswer.setText(correctAns)
    showResult()

def nextQuestion():
    global questionIndex
    questionIndex += 1
    if questionIndex >= len(questions):
        questionIndex = 0
    ask(questions[questionIndex])

def clickOk():
    if answerButton.text() == 'Answer':
        checkAnswer()
    else:
        nextQuestion()

def printStats():
    rating = correctAnswers / totalQuestions * 100 if totalQuestions else 0
    print('Total questions:', totalQuestions)
    print('Correct answers:', correctAnswers)
    print('Rating:', str(rating) + '%')

nextQuestion()

answerButton.clicked.connect(clickOk)

mWin.show()
app.exec_()