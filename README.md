# AI-Chatbot-Using-Hugging-face-Model
A simple AI-powered chatbot built with Streamlit and Hugging Face models for text and code generation.
[Repository](https://github.com/RevanthKumar66/AI-Chatbot-Using-Hugging-face-Model)

# AI Chatbot using Hugging Face Models

This project implements a simple interactive AI chatbot built with Streamlit. It uses Hugging Face models for text generation and code generation, allowing users to input prompts and receive intelligent responses. The chatbot interface is user-friendly and customizable.

## Features
- **Text Generation**: Generates human-like text responses to user input.
- **Code Generation**: Assists with basic code snippets and suggestions.
- **Customizable Settings**: Users can adjust temperature and max response length dynamically via a sidebar.
- **Chat History**: Maintains the conversation history for a seamless user experience.
- **Responsive Design**: Enhanced UI with custom styling for a chatbot-like look.

## Technologies Used
- **Streamlit**: For creating the web interface.
- **Hugging Face Hub**: For accessing pre-trained models via API.
- **Python**: Core language for logic and API interaction.
- **dotenv**: For managing environment variables securely.

## Prerequisites
1. Python 3.7+
2. Hugging Face Hub account
3. Environment variables set up in a `.env` file:
    ```
    HF_TOKEN=<your_huggingface_token>
    HUGGINGFACEHUB_API_TOKEN=<your_huggingfacehub_token>
    ```

## Installation

1. **Clone the Repository**:
    ```bash
    git clone (https://github.com/RevanthKumar66/AI-Chatbot-Using-Hugging-face-Model)
)
    cd ai-chatbot-huggingface
    ```

2. **Create a Virtual Environment** (optional but recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3. **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4. **Create a `.env` File**:
    Create a `.env` file in the project directory and add your Hugging Face tokens:
    ```env
    HF_TOKEN=<your_huggingface_token>
    HUGGINGFACEHUB_API_TOKEN=<your_huggingfacehub_token>
    ```

## Usage

1. **Run the Streamlit App**:
    ```bash
    streamlit run app.py
    ```

2. **Interact with the Chatbot**:
    - Type your queries or prompts in the input box.
    - Use the "Send" button to get responses.
    - Adjust the temperature and max response length from the sidebar to modify the chatbot's behavior.

3. **Clear Conversation**:
    Use the "Clear Conversation" button to reset the chat history.

## File Structure
```
├── app.py               # Main Streamlit app file
├── .env                 # Environment variables file (not included in repo)
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
```

## Example

[Chatbot Demo](https://drive.google.com/file/d/1OJ04Q2fMHvpZPKHlWjT2nuQl_MMmRlCq/view?usp=sharing)

> Click the image to watch the demo video.


## Customization
- Modify the **model repository** by changing the `repo_id` in the `app.py` file.
- Update the UI styling by editing the custom CSS in the Streamlit markdown section.

## Dependencies

Install all required dependencies using:
```bash
pip install -r requirements.txt
```
Dependencies include:
- `streamlit`
- `python-dotenv`
- `langchain_huggingface`

## Future Enhancements
- Add support for multiple Hugging Face models.
- Implement advanced NLP tasks like summarization, sentiment analysis, and Q&A.
- Enhance chatbot responses with context-aware interactions.

## License
This project is licensed under the MIT License. See the `LICENSE` file for more details.

## Contributing
Contributions are welcome! Feel free to fork this repository and submit a pull request with your improvements.

## Author
**Revanth Kumar**

Connect with me on [LinkedIn](https://www.linkedin.com/in/revanthkumar66/) or check out my other projects on [GitHub](https://github.com/RevanthKumar66).
