from flask import Flask, render_template, request, jsonify
import string
import math
import hashlib
import requests

app = Flask(__name__)

def check_password_strength(password):
    """Advanced password strength analyzer"""
    
    score = 0
    feedback = []
    
    # Length check
    length = len(password)
    if length < 8:
        feedback.append("Password too short (minimum 8 characters)")
    elif length < 12:
        score += 1
        feedback.append("Password is decent length, but 12+ is better")
    elif length < 16:
        score += 2
        feedback.append("Good password length")
    else:
        score += 3
        feedback.append("Excellent password length!")
    
    # Character variety checks
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)
    
    if has_upper:
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z)")
    
    if has_lower:
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z)")
    
    if has_digit:
        score += 1
    else:
        feedback.append("Add numbers (0-9)")
    
    if has_special:
        score += 2
    else:
        feedback.append("Add special characters (!@#$%)")
    
    # Common password check
    common_passwords = ['password', '12345678', 'qwerty', 'admin', 'letmein', 
                       'welcome', 'monkey', '123456', 'password123']
    if password.lower() in common_passwords:
        score = 0
        feedback = ["CRITICAL: Never use common passwords!"]
    
    # Sequential characters detection
    sequential_found = False
    for i in range(len(password)-2):
        if password[i:i+3].lower() in 'abcdefghijklmnopqrstuvwxyz':
            sequential_found = True
            break
        if password[i:i+3] in '0123456789':
            sequential_found = True
            break
    
    if sequential_found:
        feedback.append("Avoid sequential characters (abc, 123)")
    
    # Calculate entropy
    entropy = calculate_entropy(password)
    
    # Calculate cracking time
    crack_time = estimate_crack_time(password)
    
    # Determine strength level
    if score <= 2:
        strength = "Weak"
        strength_class = "weak"
        strength_percent = 20
    elif score <= 5:
        strength = "Moderate"
        strength_class = "moderate"
        strength_percent = 50
    elif score <= 7:
        strength = "Strong"
        strength_class = "strong"
        strength_percent = 75
    else:
        strength = "Very Strong"
        strength_class = "very-strong"
        strength_percent = 100
    
    return {
        'score': score,
        'strength': strength,
        'strength_class': strength_class,
        'strength_percent': strength_percent,
        'feedback': feedback,
        'entropy': entropy,
        'crack_time': crack_time,
        'length': length,
        'has_upper': has_upper,
        'has_lower': has_lower,
        'has_digit': has_digit,
        'has_special': has_special
    }

def calculate_entropy(password):
    """Calculate password entropy (bits)"""
    pool_size = 0
    
    if any(c.islower() for c in password):
        pool_size += 26
    if any(c.isupper() for c in password):
        pool_size += 26
    if any(c.isdigit() for c in password):
        pool_size += 10
    if any(c in string.punctuation for c in password):
        pool_size += 32
    
    if pool_size == 0:
        return 0
    
    entropy = len(password) * math.log2(pool_size)
    return round(entropy, 2)

def estimate_crack_time(password):
    """Estimate time to crack password"""
    pool_size = 0
    
    if any(c.islower() for c in password):
        pool_size += 26
    if any(c.isupper() for c in password):
        pool_size += 26
    if any(c.isdigit() for c in password):
        pool_size += 10
    if any(c in string.punctuation for c in password):
        pool_size += 32
    
    if pool_size == 0:
        return "N/A"
    
    combinations = pool_size ** len(password)
    
    # Assume 10 billion guesses per second (modern GPU)
    guesses_per_second = 10_000_000_000
    seconds = combinations / guesses_per_second
    
    if seconds < 1:
        return "Instantly"
    elif seconds < 60:
        return f"{int(seconds)} seconds"
    elif seconds < 3600:
        return f"{int(seconds/60)} minutes"
    elif seconds < 86400:
        return f"{int(seconds/3600)} hours"
    elif seconds < 31536000:
        return f"{int(seconds/86400)} days"
    elif seconds < 31536000 * 100:
        return f"{int(seconds/31536000)} years"
    elif seconds < 31536000 * 1000:
        return f"{int(seconds/31536000)} centuries"
    else:
        return "Millions of years"

def check_pwned(password):
    """Check if password has been leaked (HaveIBeenPwned API)"""
    sha1_hash = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]
    
    url = f'https://api.pwnedpasswords.com/range/{prefix}'
    
    try:
        response = requests.get(url, timeout=3)
        if response.status_code == 200:
            hashes = response.text.splitlines()
            for h in hashes:
                hash_suffix, count = h.split(':')
                if hash_suffix == suffix:
                    return {'leaked': True, 'count': int(count)}
            return {'leaked': False, 'count': 0}
        return {'leaked': None, 'count': 0}
    except:
        return {'leaked': None, 'count': 0}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    data = request.json
    password = data.get('password', '')
    
    if not password:
        return jsonify({'error': 'Password is required'}), 400
    
    # Analyze password
    result = check_password_strength(password)
    
    # Check if pwned
    pwned_result = check_pwned(password)
    result['pwned'] = pwned_result
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)