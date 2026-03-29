#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re

# Đọc file data.txt
with open('data.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Parse câu hỏi
questions = []
lines = content.split('\n')

i = 0
while i < len(lines):
    line = lines[i].strip()
    
    # Tìm câu hỏi (bắt đầu bằng "Câu X:")
    if line.startswith('Câu '):
        question_num = line
        i += 1
        
        # Lấy text câu hỏi
        question_text = ""
        while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith('A.'):
            question_text += lines[i].strip() + " "
            i += 1
        
        question_text = (question_num + " " + question_text).strip()
        
        # Lấy các option
        options = []
        correct_index = -1
        answer_text = ""
        
        while i < len(lines):
            line = lines[i].strip()
            if not line:
                i += 1
                continue
            
            # Nếu là option (A, B, C, D, E, F)
            if line and line[0] in 'ABCDEF' and len(line) > 1 and line[1] == '.':
                options.append(line)
                i += 1
            # Nếu tìm thấy "Đáp án"
            elif 'Đáp án' in line:
                answer_line = line
                # Tìm đáp án đúng (chữ cái đầu tiên sau "Đáp án")
                match = re.search(r'Đáp án[^\w]*([A-F])', answer_line)
                if match:
                    correct_letter = match.group(1)
                    correct_index = ord(correct_letter) - ord('A')
                    answer_text = answer_line.replace('Đáp án đúng:', '').replace('Đáp án:', '').strip()
                i += 1
                break
            else:
                break
        
        if options and correct_index >= 0:
            questions.append({
                'question': question_text,
                'options': options,
                'correct': min(correct_index, len(options) - 1),
                'answer': answer_text
            })
    else:
        i += 1

print(f"Found {len(questions)} questions")
for i, q in enumerate(questions[:5]):
    print(f"Q{i}: {q['question'][:50]}... Options: {len(q['options'])}")

# Lưu ra file JavaScript
with open('questions.js', 'w', encoding='utf-8') as f:
    f.write("const quizData = [\n")
    for q in questions:
        f.write("    {\n")
        f.write(f'        question: {repr(q["question"])},\n')
        f.write("        options: [\n")
        for opt in q['options']:
            f.write(f'            {repr(opt)},\n')
        f.write("        ],\n")
        f.write(f'        correct: {q["correct"]},\n')
        f.write(f'        answer: {repr(q["answer"])}\n')
        f.write("    },\n")
    f.write("];\n")

print(f"✓ Saved {len(questions)} questions to questions.js")
