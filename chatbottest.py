
import tkinter as tk
from tkinter import scrolledtext

# Function to generate chatbot responses
def chatbot_response(message):
    message = message.lower().strip()

    if message in ["hi", "hello", "hey"]:
        return "Hello! How can I help you?"

    elif "how are you" in message:
        return "I'm doing great! How about you?"

    elif "your name" in message:
        return "My name is Python Chatbot!"

    elif "python" in message:
        return "Python is a popular programming language."

    elif message in ["bye", "goodbye"]:
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I don't understand that question."


# Function to send messages
def send_message():
    user_message = entry.get().strip()

    if not user_message:
        return

    chat_area.config(state=tk.NORMAL)

    chat_area.insert(tk.END, "You: " + user_message + "\n")
    response = chatbot_response(user_message)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")

    chat_area.config(state=tk.DISABLED)
    chat_area.see(tk.END)
    entry.delete(0, tk.END)


# Create main window
window = tk.Tk()
window.title("My Python Chatbot")
window.geometry("500x550")
window.configure(bg="#112a3d")

# Heading
title = tk.Label(
    window,
    text="Python Chatbot",
    font=("Arial", 20, "bold"),
    bg="#112a3d",
    fg="white"
)
title.pack(pady=15)

# Chat display area
chat_area = scrolledtext.ScrolledText(
    window,
    width=50,
    height=20,
    font=("Arial", 11),
    wrap=tk.WORD
)
chat_area.pack(padx=15, pady=10)
chat_area.config(state=tk.DISABLED)

# Message input
entry = tk.Entry(window, font=("Arial", 12), width=40)
entry.pack(pady=10)

# Send button
send_button = tk.Button(
    window,
    text="Send Message",
    command=send_message,
    bg="#f59e0b",
    fg="black",
    font=("Arial", 12, "bold")
)
send_button.pack(pady=10)

# Press Enter to send
entry.bind("<Return>", lambda event: send_message())

# Start application
window.mainloop()
