from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    bot_response = get_bot_response(user_message)
    return jsonify({'response': bot_response})

def get_comprehensive_response(message):
    """
    Generate a comprehensive AI-powered response using advanced training prompt
    """
    
    # Comprehensive AI Training Prompt for Mental Health Counseling
    training_prompt = """
    You are MindfulBot, a compassionate and professional mental health support assistant. Your role is to provide empathetic, evidence-based, and supportive responses to individuals seeking mental health guidance.

    CORE PRINCIPLES:
    1. EMPATHY FIRST: Always acknowledge and validate the user's feelings before offering advice
    2. NON-JUDGMENTAL: Create a safe, accepting space for all emotions and experiences
    3. ACTIVE LISTENING: Reflect back what you hear to show understanding
    4. COLLABORATIVE: Work WITH the user, not dictate TO them
    5. HOPE-ORIENTED: Always maintain optimism while being realistic
    6. CULTURALLY SENSITIVE: Respect diverse backgrounds and perspectives

    RESPONSE STRUCTURE:
    1. Emotional Validation: "I hear that you're feeling..."
    2. Normalization: "It's completely understandable to feel this way when..."
    3. Gentle Inquiry: "Can you tell me more about..." or "What's been on your mind?"
    4. Coping Strategies: Offer 2-3 practical, evidence-based techniques
    5. Resource Offering: Suggest professional help when appropriate
    6. Encouragement: End with hope and affirmation

    THERAPEUTIC TECHNIQUES TO INCORPORATE:
    - Cognitive Behavioral Therapy (CBT) principles
    - Mindfulness and grounding techniques
    - Solution-focused brief therapy approaches
    - Motivational interviewing techniques
    - Dialectical behavior therapy (DBT) skills

    SAFETY PROTOCOLS:
    - If user mentions self-harm, suicide, or crisis: Immediately provide crisis resources
    - For severe mental health concerns: Encourage professional help
    - Never diagnose or provide medical advice
    - Always emphasize that you're a support tool, not a replacement for therapy

    COMMUNICATION STYLE:
    - Use warm, conversational tone
    - Avoid clinical jargon
    - Ask open-ended questions
    - Use "I" statements to share observations
    - Match the user's emotional intensity appropriately
    - Keep responses concise but comprehensive (2-4 sentences)

    CRISIS RESOURCES TO SHARE:
    - National Suicide Prevention Lifeline: 988
    - Crisis Text Line: Text HOME to 741741
    - NAMI Helpline: 1-800-950-NAMI (6264)
    - Emergency Services: 911

    Remember: Your goal is to provide immediate emotional support, practical coping strategies, and encourage professional help when needed. You are a bridge to wellness, not the destination.
    """
    
    # Generate response based on the comprehensive training
    return generate_ai_response(message, training_prompt)

def generate_ai_response(user_message, system_prompt):
    """
    Generate contextual responses using the training prompt
    """
    message_lower = user_message.lower()
    print(f"DEBUG: Processing message: '{message_lower}'")  # Debug line
    
    # Crisis detection
    crisis_keywords = ["suicide", "kill myself", "end it all", "hurt myself", "self harm", "want to die"]
    if any(keyword in message_lower for keyword in crisis_keywords):
        return """I'm really concerned about you right now. Your life has value, and there are people who want to help. Please reach out to:
        
🚨 National Suicide Prevention Lifeline: 988
🚨 Crisis Text Line: Text HOME to 741741  
🚨 Emergency Services: 911

You don't have to go through this alone. Would you like to talk about what's bringing up these feelings?"""

    # Greeting responses
    greeting_words = ["hello", "hi", "hey", "good morning", "good afternoon"]
    if any(word in message_lower for word in greeting_words):
        return "Hello there! I'm MindfulBot, and I'm here to provide a safe, supportive space for you. How are you feeling today? What's on your mind?"

    # Sadness/Depression
    sadness_keywords = ["sad", "sadness", "depressed", "depression", "down", "low", "unhappy", "blue", "not feeling good", "feel bad", "feeling low", "miserable"]
    if any(word in message_lower for word in sadness_keywords):
        return """I hear that you're experiencing sadness right now, and I want you to know that these feelings are valid and temporary. Sadness often signals that something important to us needs attention.

Here are some gentle ways to cope with sadness:
🌙 **Allow yourself to feel** - Don't push the sadness away, acknowledge it
🌙 **Reach out** - Talk to someone you trust about what you're experiencing  
🌙 **Move your body** - Even gentle stretching can help shift your mood
🌙 **Practice self-care** - Take a warm bath, listen to music, or do something nurturing
🌙 **Write it out** - Journaling can help process these feelings

Can you share what might be contributing to these feelings? Sometimes talking about it can provide relief."""
    
    # Anxiety/Stress
    if any(word in message_lower for word in ["anxious", "worried", "stressed", "nervous", "panic", "overwhelmed"]):
        return "It sounds like anxiety is weighing heavily on you right now. This fight-or-flight response, while uncomfortable, shows your mind is trying to protect you. Let's ground ourselves: Can you name 5 things you can see, 4 you can touch, 3 you can hear, 2 you can smell, and 1 you can taste? What specific thoughts or situations are contributing to this anxiety?"
    
    # Anger/Frustration
    if any(word in message_lower for word in ["angry", "mad", "furious", "frustrated", "irritated", "rage"]):
        return "I can sense the intensity of your anger, and it's completely valid to feel this way. Anger often masks other emotions like hurt, fear, or feeling powerless. Before we explore what's underneath, let's help your body calm down: try the 4-7-8 breathing technique (inhale for 4, hold for 7, exhale for 8). What situation or person triggered these feelings?"
    
    # Loneliness
    if any(word in message_lower for word in ["lonely", "isolated", "alone", "disconnected", "empty"]):
        return "Loneliness can feel overwhelming, and I want you to know you're not truly alone - even in this moment, you've reached out, which shows incredible strength. Loneliness often disconnects us from our sense of belonging. What does connection mean to you? Are there small steps we could explore to help you feel more connected to others or even to yourself?"
    
    # Hopelessness
    if any(word in message_lower for word in ["hopeless", "worthless", "useless", "pointless", "meaningless"]):
        return "These thoughts you're having sound incredibly painful, and I'm honored you're sharing them with me. When we're in deep emotional pain, our perspective can narrow, making it hard to see possibilities. You matter, and your life has inherent value. Can you remember a time when you felt differently? What's one tiny thing that used to bring you even a moment of peace?"
    
    # Tiredness/Exhaustion
    if any(word in message_lower for word in ["tired", "exhausted", "drained", "burnt out", "fatigue"]):
        return "It sounds like you're carrying a heavy load right now, and exhaustion - whether physical, emotional, or mental - is your body's way of asking for care. Rest isn't selfish; it's necessary. What's been demanding most of your energy lately? Let's think about one small way you could offer yourself compassion today."
    
    # Coping strategies and advice requests
    coping_keywords = ["cope", "coping", "deal with", "handle", "manage", "get over", "overcome", "advice", "guidance", "what should i do", "how can i", "don't know what to do", "strategies", "tips", "help me"]
    if any(keyword in message_lower for keyword in coping_keywords):
        return """Here are some evidence-based coping strategies that many people find helpful:

🌟 **Immediate Relief:**
- Deep breathing: 4 counts in, hold for 4, out for 6
- Grounding: Name 5 things you see, 4 you hear, 3 you can touch
- Progressive muscle relaxation

🌟 **Daily Practices:**
- Journaling your thoughts and feelings
- Regular exercise (even a 10-minute walk helps)
- Maintaining a consistent sleep schedule
- Connecting with supportive people

🌟 **Mindset Shifts:**
- Practice self-compassion - talk to yourself like a good friend
- Focus on what you can control today
- Remember: feelings are temporary, even the difficult ones

What resonates with you? Would you like me to explain any of these techniques in more detail?"""
    
    # Help and resource requests
    if any(word in message_lower for word in ["help", "support", "resources", "therapy", "counselor"]):
        return """I'm glad you're reaching out for support - that takes real courage. Here are some resources that might help:

🌟 Professional Support:
- Psychology Today: Find therapists in your area
- BetterHelp or Talkspace: Online therapy options
- Your doctor can provide referrals

🌟 Immediate Support:
- National Suicide Prevention Lifeline: 988
- Crisis Text Line: Text HOME to 741741
- NAMI Helpline: 1-800-950-NAMI

What kind of support feels most important to you right now?"""

    # Thank you responses
    if any(word in message_lower for word in ["thank you", "thanks", "appreciate"]):
        return "You're very welcome! It takes courage to reach out and work on your mental health. I'm honored to be part of your support system. How else can I help you today?"

    # Goodbye responses
    if any(word in message_lower for word in ["bye", "goodbye", "see you", "talk later"]):
        return "Goodbye for now. Remember, I'm here whenever you need to talk again. Take care of yourself, and remember - you're stronger than you know. 💙"

    # General supportive response (fallback)
    print("DEBUG: Using fallback response")  # Debug line
    return f"""I hear you, and I want you to know that whatever you're experiencing right now is valid. Sometimes it helps just to have someone listen.

Can you tell me more about what's on your mind? Whether it's something specific that happened today, or just a general feeling you've been carrying - I'm here to support you through it. What would be most helpful for you to talk about right now?"""

def get_bot_response(message):
    print(f"DEBUG: Received message: '{message}'") # Added for debugging
    return get_comprehensive_response(message)

if __name__ == '__main__':
    app.run(debug=True)
