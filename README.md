# Automated Copywriting & Tone Transformer

An AI-powered copywriting application that generates platform-specific marketing content using Google's Gemini API. It transforms product descriptions into engaging marketing content for Instagram, LinkedIn and Email while allowing users to control the writing tone and generation parameters.

## 🚀 Features

- **AI-Powered Copywriting:** Generates marketing content using the Google Gemini API.
- **Multi-Platform Support:** Creates content for Instagram, LinkedIn and Email.
- **Tone Transformation:** Supports Professional, Witty, Casual, Persuasive and Friendly tones.
- **Dynamic Prompt Engineering:** Automatically adapts prompts based on the selected platform and writing tone.
- **Asynchronous Execution:** Uses Python's asyncio framework for concurrent content generation.
- **Concurrency Control:** Uses asyncio.Semaphore to limit simultaneous API requests.
- **Automatic Retry Mechanism:** Implements exponential backoff for failed API requests.
- **Bulk Processing:** Generates marketing content for multiple products using a JSON input file.
- **Input Validation:** Uses Pydantic to validate product details and generation parameters.
- **Output Validation:** Checks generated content against predefined word-count limits.
- **Configurable Generation:** Supports adjustable Temperature and Top-P parameters.
- **JSON Export:** Saves validated bulk-generation results in a structured JSON file.
- **Command-Line Interface:** Provides flexible command-line arguments through argparse.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | AI content generation |
| Google GenAI SDK | Gemini API integration |
| Pydantic | Input and output validation |
| asyncio | Asynchronous execution |
| argparse | Command-line interface |
| JSON | Bulk input and output storage |
| python-dotenv | Environment variable management |

## 📁 Project Structure

```text
task_2/
│
├── data/
│   ├── products.json
│   └── generated_content.json
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── models.py
│   ├── prompt_template.py
│   ├── generator.py
│   ├── cli.py
│   └── batch_processor.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd task_2
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```powershell
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API

Create a `.env` file in the project root directory.

Add the following:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace the placeholder with your actual Gemini API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

## 💻 Usage

### 1. Single-Platform Generation

Generate marketing content for a specific platform.

Example:

```bash
python src/main.py --product "SmartBite" --description "An offline AI-powered food recommendation system that suggests recipes based on available ingredients." --platform Instagram --tone Witty
```

### 2. Generate Content for All Platforms

Use the `--all-platforms` flag to generate content for Instagram, LinkedIn and Email simultaneously.

```bash
python src/main.py --product "SmartBite" --description "An offline AI-powered food recommendation system that suggests recipes based on available ingredients." --platform Instagram --tone Professional --all-platforms
```

### 3. Customize Generation Parameters

The application supports two configurable generation parameters.

**Temperature:** Controls the randomness of generated content.

Accepted range: 0.0 to 2.0.

**Top-P:** Controls token selection diversity.

Accepted range: Greater than 0.0 and up to 1.0.

Example:

```bash
python src/main.py --product "SmartBite" --description "An offline AI-powered food recommendation system that suggests recipes based on available ingredients." --platform Instagram --tone Professional --temperature 0.7 --top-p 0.9
```

### 4. Supported Platforms

| Platform | Content Type |
|---|---|
| Instagram | Captions, hashtags and calls to action |
| LinkedIn | Professional marketing posts |
| Email | Marketing emails with subject lines and body content |

### 5. Supported Writing Tones

- Professional
- Witty
- Casual
- Persuasive
- Friendly

## 📦 Bulk Content Generation

The application also supports bulk generation using a JSON dataset.

### Input File

Add product information to `data/products.json`.

Example:

```json
[
    {
        "product_name": "SmartBite",
        "description": "An offline AI-powered food recommendation system that suggests personalized recipes based on available ingredients.",
        "tone": "Witty"
    },
    {
        "product_name": "EcoBottle",
        "description": "A reusable stainless steel water bottle designed to keep beverages cold for 24 hours and hot for 12 hours.",
        "tone": "Professional"
    },
    {
        "product_name": "FitTrack",
        "description": "A smart fitness tracking application that monitors daily physical activity and helps users achieve their fitness goals.",
        "tone": "Friendly"
    }
]
```

### Execute Bulk Processing

```bash
python src/batch_processor.py
```

The application:

1. Reads product information from the JSON file.
2. Creates generation requests for all three platforms.
3. Processes requests asynchronously.
4. Validates generated content.
5. Saves successful results to `data/generated_content.json`.

Each product generates three outputs, one for each supported platform.

## ⚡ Asynchronous Processing

The application uses Python's `asyncio` framework to execute multiple generation requests concurrently.

Key implementation components:

- `asyncio.create_task()` creates asynchronous generation tasks.
- `asyncio.as_completed()` processes tasks as they finish.
- `asyncio.Semaphore(3)` limits concurrent API requests to three.
- Exponential backoff retries failed requests with increasing wait times.

This improves throughput when generating content for multiple products and platforms.

**Note:** This is an asynchronous Gemini bulk-processing implementation, not the OpenAI Batch API.

## ✅ Validation System

Pydantic is used to validate input parameters and generated content.

### Input Validation

- Product name length.
- Product description length.
- Supported platforms.
- Supported writing tones.
- Temperature range.
- Top-P range.

### Output Validation

Generated content is checked against the following limits:

| Validation | Requirement |
|---|---|
| Minimum character count | 20 |
| Maximum character count | 3,000 |
| Minimum word count | 30 |
| Maximum word count | 300 |

Invalid outputs are rejected during bulk processing and are not included in the final JSON results.

## 🧪 Experiments

Experiments were conducted to understand how Temperature and Top-P affect generated marketing content.

### Temperature Experiment

Temperature was tested at three different values while keeping other parameters constant.

| Temperature | Observation |
|---|---|
| 0.2 | More predictable and consistent wording |
| 0.7 | Balanced content generation |
| 1.2 | Greater variation in wording and expression |

### Top-P Experiment

Top-P was tested while keeping Temperature constant at 0.7.

| Top-P | Observation |
|---|---|
| 0.3 | More constrained token selection |
| 0.7 | Balanced vocabulary variation |
| 1.0 | Broader token selection diversity |

The experiments demonstrate how generation parameters influence the variety and style of AI-generated marketing content.

## 📊 Project Testing

The application was tested using both real-time and bulk-generation workflows.

| Test | Result |
|---|---|
| Gemini API integration | Passed |
| Single-platform generation | Passed |
| All-platform generation | Passed |
| Dynamic prompt generation | Passed |
| Multiple writing tones | Passed |
| Asynchronous execution | Passed |
| Concurrency control | Passed |
| Retry mechanism | Passed |
| Pydantic input validation | Passed |
| Output-length validation | Passed |
| Temperature experiments | Completed |
| Top-P experiments | Completed |
| Bulk generation | 9/9 successful |
| JSON output generation | Passed |

## 🔮 Future Improvements

- Add support for additional social media platforms.
- Introduce multilingual content generation.
- Add content quality and factual-consistency checks.
- Implement automatic content saving for real-time generation.
- Develop a graphical user interface.
- Add customizable word-count limits for different platforms.
- Improve retry handling by distinguishing transient API failures from permanent errors.

## 👨‍💻 Author

**Pranav Karthikeyan**

DecodeLabs Generative AI Internship

---

*Built using Python, asynchronous programming, prompt engineering and Google's Gemini API.*