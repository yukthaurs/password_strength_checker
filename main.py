import string
import math
import requests
import hashlib

def check_password_strength(password):
    """Advanced password strength analyzer"""
    
    score = 0
    feedback = []
    
    # Length check (more detailed)
    length = len(password)
    if length < 8:
        feedback.append("❌ Password too short (minimum 8 characters)")
    elif length < 12:
        score += 1
        feedback.append("⚠️ Password is decent length, but 12+ is better")
    elif length < 16:
        score += 2
        feedback.append("✅ Good password length")
    else:
        score += 3
        feedback.append("✅ Excellent password length!")
    
    # Character variety checks
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)
    
    if has_upper:
        score += 1
    else:
        feedback.append("❌ Add uppercase letters (A-Z)")
    
    if has_lower:
        score += 1
    else:
        feedback.append("❌ Add lowercase letters (a-z)")
    
    if has_digit:
        score += 1
    else:
        feedback.append("❌ Add numbers (0-9)")
    
    if has_special:
        score += 2
    else:
        feedback.append("❌ Add special characters (!@#$%)")
    
    # Pattern detection
    if password.lower() in ['password', '12345678', 'qwerty', 'admin']:
        score = 0
        feedback.append("🚨 NEVER use common passwords!")
    
    # Sequential characters
    if any(password[i:i+3].lower() in 'abcdefghijklmnopqrstuvwxyz' for i in range(len(password)-2)):
        feedback.append("⚠️ Avoid sequential letters (abc, xyz)")
    
    if any(password[i:i+3] in '0123456789' for i in range(len(password)-2)):
        feedback.append("⚠️ Avoid sequential numbers (123, 789)")
    
    # Calculate entropy (randomness)
    entropy = calculate_entropy(password)
    
    # Calculate cracking time
    crack_time = estimate_crack_time(password)
    
    # Determine strength
    if score <= 2:
        strength = "🔴 Weak"
        stars = "⭐"
    elif score <= 5:
        strength = "🟡 Moderate"
        stars = "⭐⭐⭐"
    elif score <= 7:
        strength = "🟢 Strong"
        stars = "⭐⭐⭐⭐"
    else:
        strength = "🔵 Very Strong"
        stars = "⭐⭐⭐⭐⭐"
    
    return {
        'score': score,
        'strength': strength,
        'stars': stars,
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
    else:
        return "Millions of years"

def check_pwned(password):
    """Check if password has been leaked (HaveIBeenPwned API)"""
    # Hash the password
    sha1_hash = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]
    
    # Query API
    url = f'https://api.pwnedpasswords.com/range/{prefix}'
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            hashes = response.text.splitlines()
            for h in hashes:
                hash_suffix, count = h.split(':')
                if hash_suffix == suffix:
                    return int(count)
        return 0
    except:
        return None

# Main CLI
if __name__ == "__main__":
    print("🔐 Advanced Password Strength Checker\n")
    password = input("Enter password to check: ")
    
    result = check_password_strength(password)
    
    print(f"\n{'='*50}")
    print(f"Password Length: {result['length']} characters")
    print(f"Entropy: {result['entropy']} bits")
    print(f"Estimated Crack Time: {result['crack_time']}")
    print(f"\nStrength: {result['stars']} {result['strength']}")
    print(f"{'='*50}\n")
    
    print("Feedback:")
    for item in result['feedback']:
        print(f"  {item}")
    
    # Check if pwned
    print("\nChecking against leaked password database...")
    pwned_count = check_pwned(password)
    
    if pwned_count is None:
        print("⚠️ Could not check breach database")
    elif pwned_count > 0:
        print(f"🚨 WARNING: This password has been leaked {pwned_count:,} times!")
        print("   NEVER use this password!")
    else:
        print("✅ Password not found in breach database")