import tkinter as tk
from tkinter import ttk
from textblob import TextBlob

# Analyze sentiment
def analyze_sentiment():
    text = text_box.get("1.0", tk.END).strip()

    if text == "":
        result_label.config(text="⚠ Please enter some text!", fg="#FFA500")
        score_label.config(text="")
        progress['value'] = 0
        return

    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    score_label.config(text=f"Sentiment Score: {polarity:.2f}")

    if polarity > 0:
        result_label.config(text="😊 Positive Sentiment", fg="#00FF9C")
        progress['value'] = polarity * 100

    elif polarity < 0:
        result_label.config(text="😞 Negative Sentiment", fg="#FF4C4C")
        progress['value'] = abs(polarity) * 100

    else:
        result_label.config(text="😐 Neutral Sentiment", fg="#FFD700")
        progress['value'] = 50


# Clear text
def clear_text():
    text_box.delete("1.0", tk.END)
    result_label.config(text="")
    score_label.config(text="")
    progress['value'] = 0


# Main window
window = tk.Tk()
window.title("AI Sentiment Analyzer")
window.geometry("650x550")
window.configure(bg="#121212")

# Title
title = tk.Label(
    window,
    text="🧠 AI Sentiment Analyzer",
    font=("Helvetica", 28, "bold"),
    bg="#121212",
    fg="white"
)
title.pack(pady=20)

# Input label
input_label = tk.Label(
    window,
    text="Enter your text:",
    font=("Arial", 16),
    bg="#121212",
    fg="white"
)
input_label.pack()

# Text box (larger)
text_box = tk.Text(
    window,
    height=8,
    width=60,
    font=("Arial", 14),
    bg="#1f1f1f",
    fg="white",
    insertbackground="white",
    relief="flat",
    padx=10,
    pady=10
)
text_box.pack(pady=15)

# Button frame
button_frame = tk.Frame(window, bg="#121212")
button_frame.pack(pady=10)

# Analyze button
analyze_btn = tk.Button(
    button_frame,
    text="Analyze Sentiment",
    command=analyze_sentiment,
    font=("Arial", 14, "bold"),
    bg="#00C853",
    fg="black",
    padx=20,
    pady=10,
    width=18
)
analyze_btn.grid(row=0, column=0, padx=15)

# Clear button
clear_btn = tk.Button(
    button_frame,
    text="Clear",
    command=clear_text,
    font=("Arial", 14, "bold"),
    bg="#FF5252",
    fg="black",
    padx=20,
    pady=10,
    width=10
)
clear_btn.grid(row=0, column=1, padx=15)

# Progress bar label
bar_label = tk.Label(
    window,
    text="Sentiment Strength",
    font=("Arial", 16),
    bg="#121212",
    fg="white"
)
bar_label.pack(pady=10)

# Larger progress bar
progress = ttk.Progressbar(
    window,
    orient="horizontal",
    length=500,
    mode="determinate"
)
progress.pack(pady=10)

# Score label
score_label = tk.Label(
    window,
    text="",
    font=("Arial", 16),
    bg="#121212",
    fg="#00E5FF"
)
score_label.pack(pady=5)

# Result label
result_label = tk.Label(
    window,
    text="",
    font=("Arial", 20, "bold"),
    bg="#121212"
)
result_label.pack(pady=20)

window.mainloop()