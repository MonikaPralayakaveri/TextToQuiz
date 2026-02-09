import os
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
from utils.text_processing import extract_text_from_file
from utils.quiz_generator import generate_quiz

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max limit

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return redirect(request.url)
    
    file = request.files['file']
    
    if file.filename == '':
        return redirect(request.url)

    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            # Step 1: Extract Text
            text = extract_text_from_file(filepath)
            
            # Step 2: Generate Quiz
            quiz_data = generate_quiz(text)
            
            return render_template('quiz.html', questions=quiz_data)
        except Exception as e:
            return f"Error processing file: {e}"

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
