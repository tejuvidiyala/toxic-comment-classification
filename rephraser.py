import re
import random

offensive_patterns = {
    r'\b(nigger|nigga)\b': [
        "I understand you're expressing strong feelings, but let's focus on what brings us together rather than what divides us.",
        "Our differences in background and experience are what make our community stronger.",
        "Everyone's unique perspective adds value to our discussions."
    ],
    r'\b(retard|retarded|dumb|stupid|idiot)\b': [
        "Everyone has different strengths and ways of learning. What matters is the effort we put into understanding each other.",
        "We all have areas where we excel and areas where we can grow. Let's focus on constructive ways to share knowledge.",
        "Learning is a journey, and we all progress at our own pace. What's important is staying open to new perspectives."
    ],
    r'\b(fuck|fucking|shit)\b': [
        "I can see you're feeling strongly about this. Let's find a more constructive way to express these emotions.",
        "Strong feelings are valid, but we can channel them into more productive discussions.",
        "Your passion is clear. How can we redirect that energy into a more positive direction?"
    ],
    r'\b(suck|sucks)\b': [
        "There's always room for improvement. Let's focus on how we can grow and develop together.",
        "Challenges are opportunities for growth. What specific areas would you like to work on?",
        "Progress comes from recognizing areas for improvement and working on them step by step."
    ],
    r'\b(asshole|bitch)\b': [
        "Let's focus on the behavior rather than personal attacks. What specific actions concern you?",
        "We can address concerns more effectively by focusing on actions and their impact.",
        "Constructive feedback works best when we focus on specific behaviors rather than labels."
    ],
    r'\b(you are|you\'re)\b.*\b(a|an|the)\b.*\b(loser|failure)\b': [
        "Everyone faces challenges and setbacks. What matters is how we learn and grow from them.",
        "Success looks different for everyone. Let's focus on your unique strengths and goals.",
        "Your worth isn't defined by single moments. Let's talk about how you can move forward."
    ]
}

sentiment_words = {
    'suck': 'can improve',
    'bad': 'could be better',
    'terrible': 'needs improvement',
    'awful': 'has room for growth',
    'horrible': 'could use some work',
    'wrong': 'might need a different approach',
    'never': 'sometimes',
    'always': 'often'
}

suggestions = [
    "I understand your perspective, but consider this: ",
    "Here's another way to look at it: ",
    "What if we thought about it like this: ",
    "An alternative perspective could be: ",
    "Let me suggest a different approach: "
]

def rephrase_text(text: str) -> str:
    text_lower = text.lower()
    
    # Check offensive patterns first and return a random suitable response
    for pattern, responses in offensive_patterns.items():
        if re.search(pattern, text_lower):
            return random.choice(responses)
    
    # Replace negative sentiment words with milder expressions
    for word, replacement in sentiment_words.items():
        text_lower = re.sub(r'\b' + re.escape(word) + r'\b', replacement, text_lower)
    
    # Prepend a suggestion phrase if not already there
    if not any(text_lower.startswith(sug.lower()) for sug in suggestions):
        text_lower = random.choice(suggestions) + text_lower
    
    # Capitalize first letter of final string and return
    return text_lower.capitalize()
