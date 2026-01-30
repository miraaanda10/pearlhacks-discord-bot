import pandas as pd
import os

file_name1 = 'chatbot.xlsx'
file_path1 = r'/Users/zhaizhilin/pearlhacks-workspace/setup/test/chatbot.xlsx'
data = pd.read_excel(file_path1)

key_word = [['communication','channel'],
            ['how','help'],
            ['deadline','submissions'],
            ['meal','options'],
            ['how','form','team'],
            ['what','prize']
            ['deadline','register']
            ['receive','merchandise']
            ['theme','projects']
            ['non-binary','gender-nonconforming']
            ['attend','under','18']
            ['tech','support','hardware','issues']
            ['how','network','with']
            ['projects','beginners','start']
            ['what','Pearl','Hacks']
            ['check-in','process']
            ['main','events']
            ['period','start','end']
            ['kind','projects','work']
            ['how','many','people','team']
            ['mentors','available']
            ['workshops']
            ['what','bring']
            ['overnight','accommodation']
            ['judged']
            ['how','stay','updated']
            ['network','sponsors']
            ['only','for','experienced','coders']
            ['find','examples','projects']
            ['where','park']
            ['when','park']
            ['how','get','reimbursed']
            ['how','reimbursement']
            ['how','much','reimbursed']
            ['who','contact','weekend','parking']
            ['if',"don't",'have','car']
            ['requirements','eligible','reimbursement']
            ['reimburse','flights']
            ['missed','normal','registration']
            ['use','chatgpt','AI']
            ['place','leave','stuff']
            ['lost','belonging',]
            ['shower']
            ['what','demo']
            ['what','can','demo']
            ['info','include','demo']]



def get_response(message: str) -> str:
    p_message = message.lower()
    result = p_message.split()
    for i in range(len(key_word)):
        if all(keyword in result for keyword in key_word[i]):
            return data['answer'].iloc(i)
    
    return "Sorry, I didn't understand what you wrote. Please ask again."