# Kaffee-Verkauf Chatbot (Coffee Sales Chatbot)

This project is a German-language chatbot that allows users to ask questions about coffee sales data. It uses a Retrieval-Augmented Generation (RAG) approach to answer questions based on data stored in a SQLite database.

## How it works

The application is built with Streamlit and uses the LangChain library to interact with a Large Language Model (LLM) provided by Groq.

Here's the workflow:

1.  **User Input**: The user enters a question in the chat interface (e.g., "What is the total sales over all time?").
2.  **SQL Generation**: The application takes the user's question and, using an LLM, converts it into a SQL query to be run against the `coffee_sales.db` database.
3.  **Database Query**: The generated SQL query is executed on the SQLite database to retrieve the relevant information.
4.  **Response Generation**: The retrieved data is then passed back to the LLM, which generates a user-friendly, natural-language response in German.
5.  **Display**: The chatbot's response is displayed in the Streamlit web interface.

## Project Structure

-   `app.py`: The main Streamlit application file that creates the user interface.
-   `table_rag.py`: Contains the core logic for the RAG pipeline, including functions to generate SQL, query the database, and generate the final response.
-   `coffee_sales.db`: The SQLite database containing the coffee sales data.
-   `requirements.txt`: A list of the Python dependencies required to run the project.
-   `profile_head.png`: The user avatar image.
-   `robot.jpg`: The chatbot avatar image.

## Setup and Usage

1.  **Prerequisites**:
    -   Python 3.8+
    -   An API key from [Groq](https://console.groq.com/keys).

2.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your environment variables**:
    Create a file named `.env` in the root of the project and add your Groq API key like this:
    ```
    GROQ_API_KEY="your-groq-api-key"
    ```
    The application uses `python-dotenv` to load this key automatically.

5.  **Run the application**:
    ```bash
    streamlit run app.py
    ```

    You can now open your web browser and interact with the chatbot.
