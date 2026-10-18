
import random
from datetime import datetime

import customtkinter as ctk

# ---------------------------------
# COLORS
# ---------------------------------

BG = "#0b1725"
CARD = "#142438"
BOT_COLOR = "#2c4157"
YELLOW = "#f59e0b"
WHITE = "#ffffff"
GRAY = "#a5b7c9"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ---------------------------------
# CHATBOT RESPONSES
# ---------------------------------

def chatbot_response(message):
    message = message.lower().strip()

    # Greetings
    if message in [
        "hi", "hello", "hey", "hii",
        "good morning", "good evening",
        "good afternoon"
    ]:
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
        return "I'm a chatbot created using Python and CustomTkinter."

    elif "who created you" in message:
        return "I was created by a Python developer!"

    elif "how old are you" in message:
        return "I'm a computer program, so I don't have an age!"

    elif "where are you from" in message:
        return "I live inside your computer! 💻"

    # Programming
    elif "python" in message:
        return "Python is a popular programming language used for AI, web development, and automation."

    elif "javascript" in message:
        return "JavaScript makes websites interactive."

    elif "java" in message:
        return "Java is an object-oriented programming language."

    elif "html" in message:
        return "HTML is used to create the structure of web pages."

    elif "css" in message:
        return "CSS is used to style and design websites."

    elif "tkinter" in message:
        return "Tkinter is a Python library for building desktop applications."

    elif "machine learning" in message:
        return "Machine learning allows computers to learn patterns from data."

    elif message == "ai" or "artificial intelligence" in message:
        return "AI helps computers perform tasks that normally require human intelligence."

    elif "database" in message:
        return "A database stores and organizes information."

    elif "sql" in message:
        return "SQL is used to manage relational databases."

    elif "github" in message:
        return "GitHub is a platform for storing and sharing code."

    elif "flutter" in message:
        return "Flutter is a framework for building mobile, web, and desktop applications."

    elif "dart" in message:
        return "Dart is a programming language used with Flutter."

    elif "algorithm" in message:
        return "An algorithm is a step-by-step method to solve a problem."

    elif "variable" in message:
        return "A variable stores information in a program."

    elif "function" in message:
        return "A function is a reusable block of code."

    elif "oop" in message:
        return "OOP means Object-Oriented Programming."

    # General conversation
    elif "thank" in message:
        return "You're welcome! Happy to help. 😊"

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
        return "I can't check live weather yet."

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


# ---------------------------------
# MAIN WINDOW
# ---------------------------------

app = ctk.CTk()
app.title("PyBot - Modern Chatbot")
app.geometry("650x750")
app.minsize(450, 550)
app.configure(fg_color=BG)


# ---------------------------------
# HEADER
# ---------------------------------

header = ctk.CTkFrame(
    app,
    fg_color=CARD,
    corner_radius=15
)
header.pack(fill="x", padx=20, pady=(20, 10))

logo = ctk.CTkLabel(
    header,
    text="🤖",
    font=("Arial", 35)
)
logo.pack(side="left", padx=15, pady=15)

header_text = ctk.CTkFrame(
    header,
    fg_color="transparent"
)
header_text.pack(side="left")

title = ctk.CTkLabel(
    header_text,
    text="PyBot Chatbot",
    font=("Arial", 24, "bold"),
    text_color=WHITE
)
title.pack(anchor="w")

status = ctk.CTkLabel(
    header_text,
    text="● Online  •  Your Python Assistant",
    font=("Arial", 12),
    text_color="#4ade80"
)
status.pack(anchor="w")


# ---------------------------------
# CHAT AREA
# ---------------------------------

chat_frame = ctk.CTkScrollableFrame(
    app,
    fg_color=CARD,
    corner_radius=15
)
chat_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=10
)


# ---------------------------------
# MESSAGE BUBBLES
# ---------------------------------

def add_message(sender, message):
    is_user = sender == "You"

    # Each message gets its own row
    row = ctk.CTkFrame(
        chat_frame,
        fg_color="transparent"
    )
    row.pack(fill="x", padx=10, pady=8)

    # User right, chatbot left
    bubble = ctk.CTkFrame(
        row,
        fg_color=YELLOW if is_user else BOT_COLOR,
        corner_radius=15
    )
    bubble.pack(
        side="right" if is_user else "left",
        padx=5
    )

    # Sender name
    name_label = ctk.CTkLabel(
        bubble,
        text=sender,
        font=("Arial", 11, "bold"),
        text_color=BG if is_user else YELLOW,
        anchor="w"
    )
    name_label.pack(
        fill="x",
        padx=12,
        pady=(8, 0)
    )

    # Message text
    message_label = ctk.CTkLabel(
        bubble,
        text=message,
        font=("Arial", 13),
        text_color=BG if is_user else WHITE,
        wraplength=320,
        justify="left",
        anchor="w"
    )
    message_label.pack(
        fill="x",
        padx=12,
        pady=5
    )

    # Timestamp
    time_label = ctk.CTkLabel(
        bubble,
        text=datetime.now().strftime("%I:%M %p"),
        font=("Arial", 10),
        text_color=BG if is_user else GRAY,
        anchor="e"
    )
    time_label.pack(
        fill="x",
        padx=12,
        pady=(0, 8)
    )

    # Auto-scroll
    app.after(
        100,
        lambda: chat_frame._parent_canvas.yview_moveto(1.0)
    )


# ---------------------------------
# SEND MESSAGE
# ---------------------------------

def send_message(event=None):
    message = entry.get().strip()

    if not message:
        return

    add_message("You", message)
    entry.delete(0, "end")

    reply = chatbot_response(message)
    add_message("PyBot", reply)


# ---------------------------------
# CLEAR CHAT
# ---------------------------------

def clear_chat():
    for widget in chat_frame.winfo_children():
        widget.destroy()

    add_message(
        "PyBot",
        "Hello! 👋 I'm PyBot. How can I help you?"
    )


# ---------------------------------
# INPUT AREA
# ---------------------------------

input_frame = ctk.CTkFrame(
    app,
    fg_color=CARD,
    corner_radius=15
)
input_frame.pack(
    fill="x",
    padx=20,
    pady=10
)

entry = ctk.CTkEntry(
    input_frame,
    placeholder_text="Type your message...",
    height=45,
    font=("Arial", 13),
    fg_color=BOT_COLOR,
    border_width=0,
    corner_radius=10
)
entry.pack(
    side="left",
    fill="x",
    expand=True,
    padx=10,
    pady=10
)

send_button = ctk.CTkButton(
    input_frame,
    text="Send ➤",
    command=send_message,
    width=95,
    height=45,
    fg_color=YELLOW,
    hover_color="#d97706",
    text_color=BG,
    font=("Arial", 13, "bold"),
    corner_radius=10
)
send_button.pack(
    side="right",
    padx=(0, 10)
)

# Clear button
clear_button = ctk.CTkButton(
    app,
    text="🗑 Clear Conversation",
    command=clear_chat,
    fg_color="transparent",
    hover_color=CARD,
    text_color=GRAY,
    font=("Arial", 12)
)
clear_button.pack(pady=(0, 10))

# Press Enter to send
entry.bind("<Return>", send_message)

# Welcome message
add_message(
    "PyBot",
    "Hello! 👋 Welcome to PyBot. How can I help you?"
)

entry.focus_set()

# Start application
app.mainloop()
