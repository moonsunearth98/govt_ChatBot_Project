from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

chat_history = []
stage = 0
user_input = ""

def reset_chat():
    global chat_history, stage, user_input
    chat_history = []
    stage = 0
    user_input = ""

@app.route('/')
def home():
    reset_chat()
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    global stage, user_input
    user_input = request.form['user_input']
    chat_history.append(f'User: {user_input}')
    response = handle_input()
    chat_history.append(f'Chatbot: {response}')
    stage += 1
    return jsonify({'response': response, 'chat_history': chat_history})

def handle_input():
    global stage

    if stage == 0:
        return "Hello! I'm a chatbot for citizen grievances. How can I help you today? Please choose a category of issue that you want to report or ask about. Here are some options: 'Roads', 'Electricity', 'Infrastructure', 'Safety', 'Others'"

    if stage == 1:
        if "road" in user_input.lower():
            return "Thank you for choosing 'Roads' as your category. Please provide details about the issue you are facing with the roads."
        elif "electricity" in user_input.lower():
            return "Thank you for choosing 'Electricity' as your category. Please provide details about the issue you are facing with the electricity."
        elif "infrastructure" in user_input.lower():
            return "Thank you for choosing 'Infrastructure' as your category. Please provide details about the issue you are facing with the infrastructure."
        elif "safety" in user_input.lower():
            return "Thank you for choosing 'Safety' as your category. Please provide details about the issue you are facing with safety."
        elif "others" in user_input.lower():
            return "Thank you for choosing 'Others' as your category. Please provide details about the issue you are facing with other problems."

    if stage == 2:
        return "Thank you for providing the details. Could you please tell me the location/address of the issue?"

    if stage == 3:
        return "Thank you for providing the location. Could you please describe the issue in detail?"

    if stage == 4:
        return "Thank you for the information. Your issue will be forwarded to the concerned department for necessary action. Do you have any other issues to report or ask about?if yes then choose yes and if no then choose no"

    if stage == 5:
        if "yes" in user_input.lower():
            return "Please refresh the page and type again :-)"
        elif "no" in user_input.lower():
            return "Thank you for providing the information. Your issue will be forwarded to the concerned department for necessary action."
    
    return "I'm sorry, I couldn't understand your input. Please provide more information or try refreshing your question."

  


if __name__ == '__main__':
    app.run(debug=True)
