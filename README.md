# 🔐 Advanced Password Strength Checker

A comprehensive web application that analyzes password security and provides detailed feedback.

**Built by Yuktha Urs**

## Features

✅ **Real-time password strength analysis**
- Character variety detection (uppercase, lowercase, numbers, special chars)
- Length validation
- Common password detection
- Sequential character detection

✅ **Security Metrics**
- Password entropy calculation (bits)
- Crack time estimation
- Strength score (0-10)
- Visual strength meter

✅ **Breach Database Check**
- Integration with HaveIBeenPwned API
- Checks if password has been leaked
- Shows number of times password appeared in breaches

✅ **Beautiful UI**
- Responsive design
- Real-time feedback
- Visual indicators
- Mobile-friendly

## Tech Stack

- **Backend:** Python Flask
- **Frontend:** HTML, CSS, JavaScript
- **APIs:** HaveIBeenPwned API
- **Deployment:** Render/Heroku

## Installation

### Local Setup

1. Clone the repository:
```bash
git clone https://github.com/yukthaurs/password-checker.git
cd password-checker
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open browser and go to:
```
http://localhost:5000
```

## How It Works

### Password Strength Calculation

The tool analyzes passwords based on:
- **Length:** Minimum 8 characters recommended
- **Character Variety:** Uppercase, lowercase, numbers, special characters
- **Entropy:** Measures randomness (higher is better)
- **Common Patterns:** Detects sequential characters and common passwords

### Strength Levels

- 🔴 **Weak** (0-2 points): Easily crackable
- 🟡 **Moderate** (3-5 points): Decent but improvable
- 🟢 **Strong** (6-7 points): Good security
- 🔵 **Very Strong** (8-10 points): Excellent security

### Crack Time Estimation

Estimates time to crack password using:
- Modern GPU capabilities (10 billion guesses/second)
- Character pool size
- Password length

### Breach Detection

Uses the HaveIBeenPwned API to check if password has appeared in known data breaches.

## Security & Privacy

⚠️ **Important:**
- **Never enter your real passwords** into this tool
- This is for educational/demonstration purposes only
- Passwords are not stored anywhere
- Breach checking uses k-anonymity (only first 5 characters of hash are sent)

## Deployment

### Deploy to Render

1. Create account on [Render](https://render.com)
2. Connect GitHub repository
3. Create new Web Service
4. Deploy!

### Deploy to Heroku

1. Create account on [Heroku](https://heroku.com)
2. Install Heroku CLI
3. Run:
```bash
heroku create password-checker-yuktha
git push heroku main
```

## Project Structure
```
password-checker/
├── app.py                 # Flask backend
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Frontend HTML
├── static/
│   └── style.css         # Styling
└── README.md             # Documentation
```

## Future Enhancements

- [ ] Password generator
- [ ] Multi-language support
- [ ] Password strength tips
- [ ] Dark mode
- [ ] API endpoint for developers

## Author

**Yuktha Urs**
- Portfolio: [yukthaurs.github.io](https://yukthaurs.github.io)
- GitHub: [@yukthaurs](https://github.com/yukthaurs)
- LinkedIn: [yuktha-urs2428](https://linkedin.com/in/yuktha-urs2428)

## License

MIT License - feel free to use for learning and portfolio purposes!

---

⭐ If you found this useful, please star the repository!