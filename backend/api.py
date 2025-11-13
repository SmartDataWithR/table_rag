from flask import Flask, request, jsonify
from flask_cors import CORS
from table_rag import rag, sql_table_info

app = Flask(__name__)
CORS(app)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_query = data.get('message')
    if not user_query:
        return jsonify({'error': 'No message provided'}), 400

    bot_answer = rag(user_query=user_query, sql_table_info=sql_table_info)
    return jsonify({'response': bot_answer})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
