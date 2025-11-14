from  openpyxl import *
import gradio as gr
import re


wb = load_workbook('Student_Tracker.xlsx')
sheet = wb['Students']
rolls=[i.value for i in sheet['A'][2:]]

def grade(t:int)->str:
    if t>90:
        return 'O'
    elif t>80:
        return 'A'
    elif t>60:
        return 'B'
    elif t>40:
        return 'C'
    else:
        return 'F'

def marks(a:str)->int:
    if not a:
        raise ValueError("Enter the marks")
    if a.isdigit() and 0<=int(a)<=100:
        return int(a)
    else:
        raise ValueError("Invalid Marks")
        

def percentage(a:list)->float:
    return sum(a)/5

def rollno(a: str) -> int:
    if not a:
        raise ValueError("Enter the roll number")
    if a.isdigit() and int(a) > 0:
        if int(a) in rolls:
            raise ValueError("Roll number already exists")
        return int(a)
    else:
        raise ValueError("Invalid Roll Number")


def Names(a:str)->str:
    if not a :
        raise ValueError("Enter the name")
    if re.fullmatch(r"^[A-Za-z]+[A-Za-z]{3,}$", a):
        return a
    else:
        raise ValueError("Invalid Name")
        


def save(roll_no, name, sci, math, soc, eng, tam):
    try:
        n = sheet.max_row + 1

        roll_No = rollno(roll_no)
        Name = Names(name.strip())
        Science = marks(sci)
        Maths = marks(math)
        Social = marks(soc)
        English = marks(eng)
        Tamil = marks(tam)
        Total=Science+Maths+Social+English+Tamil
        Percentage=percentage([Science,Maths,Social,English,Tamil])
        Grade=grade(Percentage)

        sheet[f'A{n}'] = roll_No
        sheet[f'B{n}'] = Name
        sheet[f'C{n}'] = Science
        sheet[f'D{n}'] = Maths
        sheet[f'E{n}'] = Social
        sheet[f'F{n}'] = English
        sheet[f'G{n}'] = Tamil
        sheet[f'H{n}'] = Total
        sheet[f'I{n}'] = Grade

        rolls.append(roll_No)
        wb.save('Student_Tracker.xlsx')
        return "student marks saved"

    except Exception as e:
        return str(e)



demo = gr.Interface(
    fn=save,
    inputs=[
        gr.Textbox(label="Roll Number"),
        gr.Textbox(label="Name"),
        gr.Textbox(label="Science Marks"),
        gr.Textbox(label="Maths Marks"),
        gr.Textbox(label="Social Marks"),
        gr.Textbox(label="English Marks"),
        gr.Textbox(label="Tamil Marks")
    ],
    outputs=gr.Textbox(label="Result"),
    title="Student Marks Entry",
    description="Enter student marks",
    theme='soft'
)

demo.launch(inbrowser=True)