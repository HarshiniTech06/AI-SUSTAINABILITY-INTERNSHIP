import tkinter as tk
from tkinter import messagebox

# Function to handle chatbot response
def get_response():
    user_text = entry.get().strip().lower()
    
    if not user_text:
        messagebox.showwarning("Input needed", "Please enter a question!")
        return
    
    if "water" in user_text:
        response = "💧 *Water-Saving Tips:*\n- Reduce shower time\n- Fix leaking taps\n- Reuse water where possible"
        output_label.config(bg="#cceeff", fg="#003366")
    elif "energy" in user_text or "electricity" in user_text:
        response = "⚡ *Energy-Saving Tips:*\n- Turn off unused lights\n- Use LED bulbs\n- Unplug idle devices"
        output_label.config(bg="#fff2cc", fg="#663300")
    elif "waste" in user_text or "plastic" in user_text:
        response = "♻ *Waste Management Tips:*\n- Segregate wet and dry waste\n- Avoid single-use plastics\n- Recycle responsibly"
        output_label.config(bg="#d9ead3", fg="#336633")
    else:
        response = "🌍 *Sustainability Tip:*\nSmall habits can make a big environmental impact!"
        output_label.config(bg="#eeeeee", fg="#333333")
    
    output_label.config(text=response)
    entry.delete(0, tk.END)

# Create main window
window = tk.Tk()
window.title("🌱 AI Sustainability Advisory Chatbot")
window.geometry("550x450")
window.configure(bg="#f5f5f5")

# Title
title_label = tk.Label(window, text="🌱 AI Sustainability Advisory Chatbot", font=("Helvetica", 16, "bold"), bg="#f5f5f5")
title_label.pack(pady=15)

# Instruction
instr_label = tk.Label(window, text="Ask about water, energy, or waste and click 'Get Advice'", font=("Helvetica", 10), bg="#f5f5f5")
instr_label.pack(pady=5)

# User input
entry = tk.Entry(window, width=50, font=("Helvetica", 12))
entry.pack(pady=10)

# Button
button = tk.Button(window, text="✨ Get Advice", command=get_response, bg="#4CAF50", fg="white", font=("Helvetica", 12, "bold"))
button.pack(pady=5)

# Output box
output_label = tk.Label(window, text="", wraplength=500, justify="left", font=("Helvetica", 12), bg="#eeeeee", anchor="w")
output_label.pack(pady=20, fill="both", expand=True)

# Footer
footer_label = tk.Label(window, text="Built for AI Sustainability Internship 🌏", font=("Helvetica", 9, "italic"), bg="#f5f5f5")
footer_label.pack(side="bottom", pady=10)

window.mainloop()