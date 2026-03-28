🤖 Aether-DAM: Intelligent Content Enrichment Pipeline
Aether-DAM is a two-stage autonomous agent designed to solve the "unstructured data" problem in Digital Asset Management (DAM) systems. It uses Computer Vision (via Selenium) to "see" assets, Generative AI (Gemini 1.5 Flash) to "think" and describe them, and Active UI Automation to "act" and enrich the metadata in a live dashboard.

🏗️ System Architecture
The project is split into two modular scripts to ensure data integrity and allow for independent scaling of the scraping and processing layers.

1. The Sensor (scraper.py)
Target: Pexels (Visual Content Provider).

Engine: undetected-chromedriver for advanced stealth and anti-bot bypass.

Output: Extracts Alt Text, Photographer attribution, and deep-learning tags into a structured metadata.json.

2. The Processor (processor.py)
Intelligence: Gemini 1.5 Flash API.

Logic: Transforms raw visual tags into high-converting SEO titles and marketing descriptions.

Action: Navigates to a target Dashboard (OrangeHRM) and performs Active UI Enrichment by programmatically updating asset records.

🛠️ Tech Stack
Language: Python 3.10+

Automation: Selenium + undetected-chromedriver

AI: Google Generative AI (Gemini 1.5 Flash)

Data: JSON-based state management

🚀 Getting Started
1. Prerequisites
Chrome Browser: Version 146+ (matching the version_main in the script).

Gemini API Key: Obtain a free key from Google AI Studio.

2. Installation
Bash
# Clone the repository
git clone https://github.com/yourusername/Aether-DAM.git
cd Aether-DAM

# Install dependencies
pip install -r requirements.txt
3. Configuration
Create a .env file in the root directory:

Code snippet
GEMINI_API_KEY=your_api_key_here
CHROME_DRIVER_PATH=C:/path/to/your/chromedriver.exe
📖 Usage
Step 1: Data Extraction
Run the scraper to gather raw visual context from the source.

Bash
python scraper.py
Expected Output: A metadata.json file populated with raw image data.

Step 2: AI Enrichment & UI Update
Run the processor to generate insights and update the DAM dashboard.

Bash
python processor.py
Expected Output: The script will log in to the dashboard and automatically update fields with AI-generated content.

🧠 Engineering Highlights
Agentic Handoff: Uses a local JSON state to bridge the gap between two disparate web environments.

Stealth Profiles: Implements custom User-Agents and human-like interaction delays to bypass modern WAFs (Web Application Firewalls).

Active UI Logic: Eschews standard .clear() methods for CONTROL + A + BACKSPACE sequences to handle React/Vue state-binding in modern web inputs.

Modular Scalability: The "Sensor" and "Actor" can be swapped for different websites (e.g., Unsplash/WordPress) without rewriting the core AI logic.

👨‍💻 Author
Atharva Kalele Automation & Agentic AI Engineer
