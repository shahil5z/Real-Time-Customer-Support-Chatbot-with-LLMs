# Real-Time Customer Support Chatbot with LLMs
![Python](https://img.shields.io/badge/python-3.11-blue)
![OpenAI](https://img.shields.io/badge/OpenAI-API-blue)
![Flask](https://img.shields.io/badge/Flask-framework-orange)
![Docker](https://img.shields.io/badge/Docker-container-blue)
![AWS](https://img.shields.io/badge/AWS-EC2-orange)
![Ubuntu](https://img.shields.io/badge/OS-Ubuntu-orange)
![LangSmith](https://img.shields.io/badge/LangSmith-monitoring-purple)
![License](https://img.shields.io/badge/License-MIT-green)

A **real-time customer support chatbot** built using OpenAI API, capable of answering FAQs, escalating to humans when needed, and integrated with LangSmith for monitoring. The project includes a simple web interface using **Flask**, and is deployed on **AWS EC2** via **Docker**.

---

## Table of Contents

1. [Features](#features)  
2. [Project Overview](#project-overview)  
3. [Deployment](#deployment)  
4. [Monitoring](#monitoring)  
5. [Usage](#usage)    
6. [Screenshots & GIF](#screenshots--gif)  
7. [Author](#author)
8. [License](#License)

---

## Features

- Answer frequently asked questions (FAQs) from a structured dataset.
- Respond to custom user queries using OpenAI's GPT model.
- Returns structured responses with **answer** and **confidence score**.
- Escalates low-confidence queries to human support.
- Monitors usage, latency, and detects hallucinations using **LangSmith**.
- Deployed on **AWS EC2** for real-time global access.
- Runs locally for development and testing.

## Project Overview

- Built using **Python** and **Flask** for the web interface.  
- Environment variables (like OpenAI API key) are stored securely in a `.env` file.  
- Dockerized for easy deployment.  
- Supports continuous operation with Docker's auto-restart.  

## Deployment

- The chatbot is hosted on an **AWS EC2 instance**.  
- A live demo is available by request please contact me on [LinkedIn](https://www.linkedin.com/in/shohrab-haque/) for temporary access details.
- Docker ensures the app runs reliably and can be updated easily.  
- AWS ECR is used to store the Docker image, enabling versioned deployments. 

## Monitoring

- Integrated with **LangSmith** for real-time observability.  
- Tracks token usage, latency, and potential hallucinations.  
- Helps developers monitor chatbot performance in production.  

## Usage

1. Ask FAQs or custom questions through the web interface.  
2. If confidence is low, the chatbot will suggest escalation to a human agent.  
3. Logs and metrics can be viewed using LangSmith for debugging and optimization.  

---

## Screenshots & GIF

**Web Interface Screenshot:**  
-![image alt](https://github.com/shahil5z/Real-Time-Customer-Support-Chatbot-with-LLMs/blob/cb61babc7d18c22dadcd7b8b12022afdb906654e/Sample/1.png)

**Demo GIF:**  
![Chatbot Demo](https://github.com/shahil5z/Real-Time-Customer-Support-Chatbot-with-LLMs/blob/212057f44d7d536049f2433a389d13e22651d0a1/Sample/2.gif)

## Author

Shohrab Haque Shahil
Deployed on AWS EC2 using Docker & ECR

---

## License

This project is licensed under the [MIT License](./LICENSE) – see the LICENSE file for details.


