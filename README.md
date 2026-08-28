# decode-labs-project2# Automated Copywriting & Tone Transformer

## Generative AI - Project 2

This project automatically converts a raw product description into
professional marketing copy for different platforms.

## Features

- Dynamic product name input
- Platform-specific content generation
- Tone transformation
- Dynamic prompt templates
- Temperature control
- Top_P control
- Python-based implementation

## Supported Platforms

- LinkedIn
- Instagram
- Email

## Example Input

Product Name:
SmartFit Watch

Platform:
Instagram

Tone:
Exciting

Description:
A smart fitness watch that tracks heart rate, steps,
sleep and daily workouts.

Temperature:
0.7

Top_P:
0.9

## Example Output

Meet the SmartFit Watch — your everyday fitness companion! 🚀

Track your heart rate, steps, sleep and workouts while
staying on top of your fitness goals.

Start your smarter fitness journey today!

#Fitness #SmartWatch #HealthyLifestyle

## Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/generative-ai-project-2.git

Go to the project directory:

cd generative-ai-project-2

Create a virtual environment:

python -m venv venv

Activate it:

Windows:
venv\Scripts\activate

Linux/Mac:
source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Create a `.env` file and add:

OPENAI_API_KEY=your_api_key_here

Run the application:

python app.py