from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from datetime import datetime
import json
from difflib import SequenceMatcher

app = Flask(__name__)
CORS(app)

# SVSU University Data
university_data = {
    "name": "Shri Vishwakarma Skill University",
    "location": "Jaipur, Rajasthan",
    "established": 2023,
    "description": "A premier skill-based university focused on industry-relevant education and practical training.",
    
    "programmes": [
        {
            "name": "Bachelor of Technology (B.Tech)",
            "specializations": ["Civil Engineering", "Mechanical Engineering", "Electrical Engineering", "Computer Science", "Electronics & Communication"],
            "duration": "4 years",
            "eligibility": "12th pass with PCM, 45% aggregate",
            "admission": "JEE Main/SVSU Entrance Test",
            "fees": "₹4-6 Lakhs per annum"
        },
        {
            "name": "Diploma in Engineering",
            "specializations": ["Mechanical", "Electrical", "Civil", "Electronics"],
            "duration": "3 years",
            "eligibility": "10th pass",
            "admission": "Merit-based or Entrance Test",
            "fees": "₹1.5-2.5 Lakhs per annum"
        },
        {
            "name": "Bachelor of Business Administration (BBA)",
            "specializations": ["Finance", "HR", "Marketing", "Entrepreneurship"],
            "duration": "3 years",
            "eligibility": "12th pass, 50% aggregate",
            "admission": "Merit-based",
            "fees": "₹3-4 Lakhs per annum"
        },
        {
            "name": "Bachelor of Science (B.Sc)",
            "specializations": ["Data Science", "Physics", "Chemistry", "Biology"],
            "duration": "3 years",
            "eligibility": "12th pass with PCM/PCB",
            "admission": "Merit-based",
            "fees": "₹2-3 Lakhs per annum"
        },
        {
            "name": "Post Graduate Programmes",
            "specializations": ["M.Tech", "MBA", "M.Sc"],
            "duration": "2 years",
            "eligibility": "Bachelor's degree, relevant entrance test",
            "admission": "CAT/GATE/SVSU Entrance Test",
            "fees": "₹5-7 Lakhs per annum"
        }
    ],
    
    "general_info": {
        "campus": "Modern facilities including labs, library, sports complex, hostels",
        "placements": "85%+ placement rate with average package of ₹6-8 LPA",
        "scholarships": "Merit-based scholarships available up to 100% tuition",
        "sports": "Football, Cricket, Basketball, Badminton, Volleyball",
        "clubs": "Coding Club, Entrepreneurship Club, Cultural Club, NSS",
        "hostel": "Separate hostels for boys and girls with modern amenities",
        "library": "Digital library with 50,000+ books and journals"
    },
    
    "faqs": [
        {
            "q": "What is the eligibility for B.Tech admission?",
            "a": "12th pass with PCM, minimum 45% aggregate, and a valid JEE Main score or SVSU entrance test."
        },
        {
            "q": "What is the campus placement percentage?",
            "a": "SVSU has an excellent 85%+ placement rate with an average package of ₹6-8 LPA."
        },
        {
            "q": "Are hostel facilities available?",
            "a": "Yes, we provide separate hostels for boys and girls with modern amenities including Wi-Fi, mess facility, and security."
        },
        {
            "q": "What scholarships are available?",
            "a": "Merit-based scholarships are available up to 100% tuition fees for exceptional students."
        },
        {
            "q": "What is the admission procedure?",
            "a": "Students can apply online, submit required documents, appear for entrance test (if applicable), and complete the registration process."
        },
        {
            "q": "Are internships provided?",
            "a": "Yes, we provide mandatory internships in the final year with leading companies and organizations."
        },
        {
            "q": "What are the course durations?",
            "a": "Diploma: 3 years, Bachelor's: 3-4 years, Master's: 2 years, depending on the program."
        },
        {
            "q": "How many programmes does SVSU offer?",
            "a": "SVSU offers 5 main programmes: B.Tech, Diploma, BBA, B.Sc, and Post Graduate programmes (M.Tech, MBA, M.Sc)."
        }
    ]
}

# Simple keyword matching function
def calculate_similarity(str1, str2):
    """Calculate similarity between two strings"""
    return SequenceMatcher(None, str1.lower(), str2.lower()).ratio()

def find_best_match(user_query, keywords_list):
    """Find the best matching keyword from a list"""
    best_match = None
    best_score = 0.3  # Minimum threshold
    
    for keyword in keywords_list:
        score = calculate_similarity(user_query.lower(), keyword.lower())
        if score > best_score:
            best_score = score
            best_match = keyword
    
    return best_match

def process_query(user_message):
    """Process user query and return appropriate response"""
    message = user_message.lower().strip()
    
    # Check for general greetings
    greetings = ["hello", "hi", "hey", "namaste", "howdy", "greetings"]
    if any(greet in message for greet in greetings):
        return {
            "response": "Hello! 👋 Welcome to SVSU Helpdesk. I can help you with information about our courses, eligibility criteria, admissions, placements, campus facilities, and much more. What would you like to know?",
            "type": "greeting"
        }
    
    # Check for thank you
    thanks = ["thank", "thanks", "appreciated", "grateful", "thanks you"]
    if any(t in message for t in thanks):
        return {
            "response": "You're welcome! 😊 Feel free to ask if you have any more questions about SVSU.",
            "type": "thanks"
        }
    
    # Check for goodbye
    goodbyes = ["bye", "goodbye", "farewell", "see you", "take care"]
    if any(bye in message for bye in goodbyes):
        return {
            "response": "Goodbye! 👋 Best of luck with your academic journey at SVSU!",
            "type": "goodbye"
        }
    
    # Check for programme-related queries
    programme_keywords = ["programme", "course", "program", "engineering", "btech", "diploma", "bba", "bsc", "mtech", "mba", "specialization"]
    if any(keyword in message for keyword in programme_keywords):
        return get_programme_info(message)
    
    # Check for eligibility queries
    eligibility_keywords = ["eligibility", "eligible", "qualify", "requirement", "marks", "percentage", "10th", "12th", "aggregate"]
    if any(keyword in message for keyword in eligibility_keywords):
        return get_eligibility_info(message)
    
    # Check for admission queries
    admission_keywords = ["admission", "admit", "apply", "application", "entrance", "jee", "cat", "gate"]
    if any(keyword in message for keyword in admission_keywords):
        return get_admission_info(message)
    
    # Check for placement queries
    placement_keywords = ["placement", "job", "salary", "package", "company", "recruit"]
    if any(keyword in message for keyword in placement_keywords):
        return {
            "response": f"📊 **Placement Statistics:**\n- Placement Rate: 85%+\n- Average Package: ₹6-8 LPA\n- Highest Package: ₹15+ LPA\n- Companies: Top IT, Core, Consulting firms\n- Internships: Provided in final year\n\nWould you like more details about any specific aspect?",
            "type": "placement"
        }
    
    # Check for campus/facilities queries
    campus_keywords = ["campus", "facility", "hostel", "library", "sports", "club", "infrastructure", "amenities"]
    if any(keyword in message for keyword in campus_keywords):
        return get_campus_info(message)
    
    # Check for fee queries
    fee_keywords = ["fee", "fees", "cost", "expense", "tuition", "price", "scholarship"]
    if any(keyword in message for keyword in fee_keywords):
        return get_fee_info(message)
    
    # Check for FAQ match
    for faq in university_data["faqs"]:
        if calculate_similarity(message, faq["q"].lower()) > 0.5:
            return {
                "response": faq["a"],
                "type": "faq"
            }
    
    # Default response
    return {
        "response": "I couldn't find specific information about that. Could you please clarify your question? You can ask me about:\n- 📚 Programmes and courses\n- ✅ Eligibility criteria\n- 📝 Admission process\n- 💼 Placements\n- 🏫 Campus facilities\n- 💰 Fees and scholarships\n\nWhat would you like to know?",
        "type": "clarification"
    }

def get_programme_info(query):
    """Get information about programmes"""
    response = "📚 **Available Programmes at SVSU:**\n\n"
    
    for prog in university_data["programmes"]:
        response += f"**{prog['name']}**\n"
        response += f"Duration: {prog['duration']}\n"
        response += f"Specializations: {', '.join(prog['specializations'][:3])}" + ("..." if len(prog['specializations']) > 3 else "") + "\n"
        response += f"Fees: {prog['fees']}\n\n"
    
    response += "Would you like detailed information about any specific programme?"
    
    return {
        "response": response,
        "type": "programme"
    }

def get_eligibility_info(query):
    """Get eligibility information"""
    response = "✅ **Eligibility Criteria by Programme:**\n\n"
    
    for prog in university_data["programmes"]:
        response += f"**{prog['name']}:**\n{prog['eligibility']}\n\n"
    
    response += "*Note: Specific eligibility may vary. Check with admissions office for detailed requirements.*"
    
    return {
        "response": response,
        "type": "eligibility"
    }

def get_admission_info(query):
    """Get admission information"""
    response = "📝 **Admission Process at SVSU:**\n\n"
    response += "1️⃣ **Application:** Fill online application form on SVSU website\n"
    response += "2️⃣ **Documents:** Submit required documents (certificates, IDs, photos)\n"
    response += "3️⃣ **Entrance Test:** Appear for relevant entrance test (JEE, CAT, GATE, or SVSU test)\n"
    response += "4️⃣ **Merit List:** Check merit list on official website\n"
    response += "5️⃣ **Registration:** Complete registration and payment\n"
    response += "6️⃣ **Enrollment:** Get enrolled for the academic year\n\n"
    response += "📞 Contact admissions@svsu.ac.in for more details."
    
    return {
        "response": response,
        "type": "admission"
    }

def get_campus_info(query):
    """Get campus and facilities information"""
    response = "🏫 **Campus Facilities at SVSU:**\n\n"
    
    for key, value in university_data["general_info"].items():
        response += f"**{key.title()}:** {value}\n\n"
    
    response += "Come visit our campus to experience the learning environment!"
    
    return {
        "response": response,
        "type": "campus"
    }

def get_fee_info(query):
    """Get fee and scholarship information"""
    response = "💰 **Fee Structure and Scholarships:**\n\n"
    response += "**Fees by Programme:**\n"
    
    for prog in university_data["programmes"]:
        response += f"- {prog['name']}: {prog['fees']}\n"
    
    response += "\n**Scholarships Available:**\n"
    response += "- Merit-based: Up to 100% tuition\n"
    response += "- Need-based: Financial assistance available\n"
    response += "- Sports scholarships: For sports excellence\n\n"
    response += "For detailed fee structure and scholarship eligibility, contact: finance@svsu.ac.in"
    
    return {
        "response": response,
        "type": "fees"
    }

@app.route('/api/chat', methods=['POST'])
def chat():
    """Main chatbot endpoint"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({
                'response': 'Please enter a message.',
                'status': 'error'
            }), 400
        
        # Process the query
        result = process_query(user_message)
        
        return jsonify({
            'response': result['response'],
            'type': result['type'],
            'status': 'success',
            'timestamp': datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            'response': f'An error occurred: {str(e)}',
            'status': 'error'
        }), 500

@app.route('/api/programmes', methods=['GET'])
def get_programmes():
    """Get all programmes"""
    return jsonify(university_data["programmes"]), 200

@app.route('/api/general-info', methods=['GET'])
def get_general_info():
    """Get general university information"""
    return jsonify(university_data["general_info"]), 200

@app.route('/api/faqs', methods=['GET'])
def get_faqs():
    """Get all FAQs"""
    return jsonify(university_data["faqs"]), 200

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'SVSU Chatbot Backend',
        'timestamp': datetime.now().isoformat()
    }), 200

if __name__ == '__main__':
    # Run on localhost:5000
    app.run(debug=True, host='0.0.0.0', port=5000)
