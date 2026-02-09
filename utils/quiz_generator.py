import re
import random

def clean_text(text):
    # Remove extra whitespace and newlines
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def split_sentences(text):
    # Simple sentence splitter on . ? !
    return re.split(r'(?<=[.!?]) +', text)

def get_keywords(text):
    # Find potential keywords (capitalized words not at start, or long words)
    words = re.findall(r'\b\w+\b', text)
    keywords = set()
    for word in words:
        if len(word) > 5: # Long words
            keywords.add(word)
        if word[0].isupper(): # Capitalized (simple heuristic)
            keywords.add(word)
    return list(keywords)

def generate_quiz(text):
    text = clean_text(text)
    sentences = split_sentences(text)
    keywords = get_keywords(text)
    
    questions = []
    
    for i, sentence in enumerate(sentences):
        if len(sentence) < 20: continue # Skip short sentences
        
        # Try to find a keyword in this sentence
        sentence_words = re.findall(r'\b\w+\b', sentence)
        possible_targets = [w for w in sentence_words if w in keywords]
        
        if possible_targets:
            target = random.choice(possible_targets)
            
            # Create a blank
            question_text = sentence.replace(target, "_______", 1)
            
            # Generate options (Target + 3 random distractors)
            distractors = random.sample([k for k in keywords if k != target], 3) if len(keywords) > 3 else ["Option A", "Option B", "Option C"]
            options = distractors + [target]
            random.shuffle(options)
            
            questions.append({
                "id": i,
                "type": "mcq",
                "question": question_text,
                "options": options,
                "answer": target,
                "explanation": f"The correct term uses '{target}' in the context: \"{sentence}\""
            })
            
    return questions
