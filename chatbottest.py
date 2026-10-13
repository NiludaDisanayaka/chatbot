
import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
import random

# Colors
BG = "#112a3d"
CHAT_BG = "#1c3548"
YELLOW = "#f59e0b"
WHITE = "#ffffff"


# Chatbot responses
def chatbot_response(message):
    message = message.lower().strip()

    # Greetings
    if message in ["hi", "hello", "hey", "hii", "good morning",
                   "good evening", "good afternoon"]:
        return random.choice([
            "Hello! How can I help you? 😊",
            "Hi there! Nice to meet you!",
            "Hey! What would you like to know?"
        ])

    elif "how are you" in message:
        return "I'm doing great! Thanks for asking. 😊"

    elif "your name" in message:
        return "My name is PyBot! I'm your Python assistant."

    elif "who are you" in message:
        return "I'm a simple chatbot created using Python and Tkinter."

    elif "who created you" in message:
        return "I was created by a Python developer!"

    elif "how old are you" in message:
        return "I'm a computer program, so I don't have an age!"

    elif "where are you from" in message:
        return "I live inside your computer! 💻"

    # Programming
    elif "what is python" in message:
        return "Python is a popular programming language."

    elif "what is java" in message:
        return "Java is an object-oriented programming language."

    elif "what is html" in message:
        return "HTML is used to create the structure of web pages."

    elif "what is css" in message:
        return "CSS is used to style and design websites."

    elif "what is javascript" in message:
        return "JavaScript makes websites interactive."

    elif "what is tkinter" in message:
        return "Tkinter is a Python library for building desktop GUIs."

    elif "what is ai" in message:
        return "AI means Artificial Intelligence. It helps machines perform intelligent tasks."

    elif "what is machine learning" in message:
        return "Machine learning allows computers to learn patterns from data."

    elif "what is a database" in message:
        return "A database stores and organizes information."

    elif "what is sql" in message:
        return "SQL is a language used to manage relational databases."

    elif "what is github" in message:
        return "GitHub is a platform for storing and sharing code."

    elif "what is flutter" in message:
        return "Flutter is a framework for building mobile, web, and desktop apps."

    elif "what is dart" in message:
        return "Dart is a programming language used with Flutter."

    elif "what is an algorithm" in message:
        return "An algorithm is a set of steps to solve a problem."

    elif "what is a variable" in message:
        return "A variable stores a value in a program."

    elif "what is a function" in message:
        return "A function is a reusable block of code."

    elif "what is oop" in message:
        return "OOP means Object-Oriented Programming."

    # General conversation
    elif "thank" in message:
        return "You're welcome! 😊"

    elif "joke" in message:
        return random.choice([
            "Why do programmers prefer dark mode? Because light attracts bugs! 😂",
            "Why did the computer get cold? It left its Windows open!",
            "Why do Python developers wear glasses? Because they can't C!"
        ])

    elif "motivate" in message:
        return "Keep learning! Every expert was once a beginner. 💪"

    elif "sad" in message:
        return "I'm sorry you're feeling sad. Want to talk about it?"

    elif "happy" in message:
        return "That's wonderful! Keep smiling! 😊"

    elif "love" in message:
        return "Love is about kindness, respect, and understanding. ❤️"

    elif "study" in message:
        return "Study a little every day. Consistency is important!"

    elif "exam" in message:
        return "Prepare early, practice questions, and take breaks."

    elif "project" in message:
        return "Building projects is a great way to improve programming skills!"

    elif "weather" in message:
        return "I can't check live weather yet, but I can learn!"

    elif "music" in message:
        return "Music is a great way to relax! 🎵"

    elif "food" in message:
        return "I don't eat, but pizza sounds delicious! 🍕"

    elif "time" in message:
        return "Current time: " + datetime.now().strftime("%I:%M %p")

    elif "date" in message:
        return "Today's date: " + datetime.now().strftime("%Y-%m-%d")

    elif "help" in message:
        return "Ask me about Python, Java, HTML, AI, GitHub, or daily life!"

    elif message in ["bye", "goodbye", "see you"]:
        return "Goodbye! Have a wonderful day! 👋"

    # Default response
    else:
        return random.choice([
            "Sorry, I don't understand. Can you ask differently?",
            "Interesting! Can you explain more?",
            "I'm still learning. Try another question!",
            "You can ask me about programming or daily life."
        ])


# Add message to chat
def add_message(sender, message, tag):
    chat_area.config(state=tk.NORMAL)

    chat_area.insert(tk.END, sender + "\n", tag)
    chat_area.insert(tk.END, message + "\n\n", tag)

    chat_area.config(state=tk.DISABLED)
    chat_area.see(tk.END)


# Send message
def send_message():
    message = entry.get().strip()

    if message == "":
        return

    add_message("You", message, "user")
    entry.delete(0, tk.END)

    reply = chatbot_response(message)
    add_message("PyBot", reply, "bot")


# Clear chat
def clear_chat():
    chat_area.config(state=tk.NORMAL)
    chat_area.delete("1.0", tk.END)
    chat_area.config(state=tk.DISABLED)

    add_message("PyBot", "Hello! How can I help you? 😊", "bot")


# Main window
window = tk.Tk()
window.title("PyBot - Python Chatbot")
window.geometry("550x650")
window.minsize(400, 500)
window.configure(bg=BG)

# Header
header = tk.Frame(window, bg=BG)
header.pack(fill=tk.X, pady=15)

title = tk.Label(
    header,
    text="🤖 PyBot Chatbot",
    font=("Arial", 22, "bold"),
    bg=BG,
    fg=YELLOW
)
title.pack()

subtitle = tk.Label(
    header,
    text="Your Friendly Python Assistant",
    font=("Arial", 11),
    bg=BG,
    fg=WHITE
)
subtitle.pack(pady=5)

# Chat area
chat_area = scrolledtext.ScrolledText(
    window,
    font=("Arial", 12),
    bg=CHAT_BG,
    fg=WHITE,
    wrap=tk.WORD,
    padx=15,
    pady=15,
    borderwidth=0,
    state=tk.DISABLED
)
chat_area.pack(
    fill=tk.BOTH,
    expand=True,
    padx=20,
    pady=10
)

# Message colors
chat_area.tag_config(
    "user",
    foreground=YELLOW,
    spacing3=5
)

chat_area.tag_config(
    "bot",
    foreground=WHITE,
    spacing3=5
)

# Input frame
input_frame = tk.Frame(window, bg=BG)
input_frame.pack(fill=tk.X, padx=20, pady=10)

entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    bg=WHITE,
    fg=BG,
    relief=tk.FLAT
)
entry.pack(
    side=tk.LEFT,
    fill=tk.X,
    expand=True,
    ipady=12,
    padx=(0, 10)
)

# Send button
send_button = tk.Button(
    input_frame,
    text="Send ➤",
    command=send_message,
    bg=YELLOW,
    fg=BG,
    font=("Arial", 11, "bold"),
    relief=tk.FLAT,
    padx=15,
    pady=10,
    cursor="hand2"
)
send_button.pack(side=tk.RIGHT)

# Clear button
clear_button = tk.Button(
    window,
    text="Clear Chat",
    command=clear_chat,
    bg=BG,
    fg=WHITE,
    font=("Arial", 10),
    relief=tk.FLAT,
    cursor="hand2"
)
clear_button.pack(pady=5)

# Enter key sends message
entry.bind("<Return>", lambda event: send_message())

# Welcome message
add_message(
    "PyBot",
    "Hello! 👋 Welcome to PyBot.\nAsk me anything!",
    "bot"
)

entry.focus_set()

# Start application
window.mainloop()
