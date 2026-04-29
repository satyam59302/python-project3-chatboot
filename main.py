# GUI ChatBot using Tkinter

import re
import tkinter as tk
from tkinter import scrolledtext, font, ttk
import datetime

responses = {
    "You Exist in Their Eyes?":"Reducing dependencies,finding your authentic self; that is the key to living fearlessly.” When you blindly accept what the world says about you, you hand it power. You make the world your judge, and your master.he way our species has evolved, the way we are born, we lack direct vision of ourselves. We cannot see ourselves inwardly. So we rely on others. We look at ourselves through their eyes. And the moment we do that, we become enslaved. Our very sense of existence now depends on them. Terrible? Yes. But true. Where there is dependence, there must be fear. Is it still a mystery why we are afraid of others? It’s not a personal shortcoming. It’s the universal consequence of psychological dependence. If you want to live without fear, you must investigate your dependencies. Ask: Where have I outsourced my sense of worth? Cooperation is beautiful. Collaboration is necessary. But existential dependence is bondage. A business needing raw materials is natural. But the mind needing approval to feel worthy? That’s sickness. with them, speak with them. But can you do all that while being inwardly free? Why not? Why must relatedness come at the cost of your sovereignty? Why must love come bundled with fear?It is possible to be among others, yet not belong to them. Possible to listen, yet not be swayed. Possible to seek feedback with humility, yet not be possessed by it. That is real fearlessness.",
    "Why Do People Show Off?":"The exhibitionist mind seeks validation through others’ approval, turning life into a constant display of possessions and relationships. The need to show off betrays a deeper insecurity: a life lived for external applause, never for inner strength or freedom.” You go to a shop to buy clothes. What do you look for? Good to touch, good to wear, must look expensive, must not look cheap. That’s how you pick a shirt. And when you choose a husband or a wife, it’s the same checklist: Good to look at, feels comfortable around me, and doesn’t look cheap when we walk together. It is the same mind at work. Observe yourself in a garments shop, there you’ll see the story of your life. If you are an exhibitionist choosing clothes—A little lower neckline, a bit higher on the thigh—you’ll be the same with partners: See my new puppy! I mean my new boyfriend. Or hey, don’t you fancy my trophy wife? People display their cars. They display their houses. They display their lovers. They display their babies. It’s all one continuous marketplace of validation. Why Do People Show Off? What is the exhibitionist mind? It has lost the capacity to look directly at itself. It sees itself only through borrowed eyes. Its self-worth hangs on what others say. It lives a duplicate, second-hand life. If others praise it, it feels worthy. If others scorn it, it collapses. This is a terrible slavery: running breathless after the approval of strangers. And the saddest part? This slavery is self-chosen and entirely unnecessary. One could instead choose strength. One could choose independence. Freedom is far more joyous than any borrowed applause."

}

quick_questions = [
    "You Exist in Their Eyes?",
    "Why Do People Show Off?",
]


class ChatBotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("TRUTH WITHOUT APOLOGY")
        self.root.geometry("580x620")
        self.root.resizable(False, False)
        self.theme = "light"

        self._build_styles()
        self._build_menu()
        self._build_header()
        self._build_chat_area()
        self._build_entry_area()
        self._build_quick_buttons()
        self._build_status_bar()
        self._show_intro_messages()

    def _build_styles(self):
        self.style = ttk.Style(self.root)
        self.style.theme_use("clam")
        self.title_font = font.Font(family="Segoe UI", size=18, weight="bold")
        self.text_font = font.Font(family="Segoe UI", size=11)
        self.button_font = font.Font(family="Segoe UI", size=10, weight="bold")
        self.small_font = font.Font(family="Segoe UI", size=9)

        self.colors = {
            "light_bg": "#f5f7fb",
            "light_frame": "#ffffff",
            "light_text": "#1f2937",
            "light_accent": "#b88ea9",
            "dark_bg": "#1f2937",
            "dark_frame": "#111827",
            "dark_text": "#f8fafc",
            "dark_accent": "#818cf8"
        }

        self._apply_theme()

    def _apply_theme(self):
        palette = self.colors
        if self.theme == "dark":
            bg = palette["dark_bg"]
            frame_bg = palette["dark_frame"]
            text = palette["dark_text"]
            accent = palette["dark_accent"]
            entry_bg = "#374151"
            button_bg = accent
            button_fg = "#ffffff"
        else:
            bg = palette["light_bg"]
            frame_bg = palette["light_frame"]
            text = palette["light_text"]
            accent = palette["light_accent"]
            entry_bg = "#ffffff"
            button_bg = accent
            button_fg = "#ffffff"

        self.root.configure(bg=bg)
        self.frame_bg = frame_bg
        self.text_color = text
        self.accent_color = accent
        self.entry_bg = entry_bg
        self.button_bg = button_bg
        self.button_fg = button_fg

    def _build_menu(self):
        menu_bar = tk.Menu(self.root)
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Clear Chat", command=self.clear_chat)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        menu_bar.add_cascade(label="File", menu=file_menu)

        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about)
        menu_bar.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menu_bar)

    def _build_header(self):
        header_frame = tk.Frame(self.root, bg=self.frame_bg, bd=0)
        header_frame.pack(fill=tk.X, padx=12, pady=(12, 6))

        title_label = tk.Label(
            header_frame,
            text="Smart ChatBot",
            bg=self.frame_bg,
            fg=self.accent_color,
            font=self.title_font
        )
        title_label.pack(side=tk.LEFT)

        self.theme_button = tk.Button(
            header_frame,
            text="Dark Mode",
            command=self.toggle_theme,
            bg=self.button_bg,
            fg=self.button_fg,
            font=self.button_font,
            activebackground=self.accent_color,
            activeforeground="#ffffff",
            bd=0,
            padx=12,
            pady=8
        )
        self.theme_button.pack(side=tk.RIGHT)

    def _build_chat_area(self):
        container = tk.Frame(self.root, bg=self.frame_bg)
        container.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 6))

        self.chat_box = scrolledtext.ScrolledText(
            container,
            wrap=tk.WORD,
            state='disabled',
            font=self.text_font,
            bg=self.entry_bg,
            fg=self.text_color,
            relief=tk.FLAT,
            padx=12,
            pady=12
        )
        self.chat_box.pack(fill=tk.BOTH, expand=True)

    def _build_entry_area(self):
        entry_frame = tk.Frame(self.root, bg=self.frame_bg)
        entry_frame.pack(fill=tk.X, padx=12, pady=(0, 6))

        self.user_input = tk.Entry(
            entry_frame,
            font=self.text_font,
            bg=self.entry_bg,
            fg=self.text_color,
            relief=tk.FLAT
        )
        self.user_input.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=10, padx=(0, 10))
        self.user_input.bind('<Return>', self.on_enter_press)

        send_button = tk.Button(
            entry_frame,
            text="Send",
            command=self.send_message,
            bg=self.button_bg,
            fg=self.button_fg,
            font=self.button_font,
            relief=tk.FLAT,
            padx=18,
            pady=10
        )
        send_button.pack(side=tk.RIGHT)

    def _build_quick_buttons(self):
        quick_frame = tk.Frame(self.root, bg=self.frame_bg)
        quick_frame.pack(fill=tk.X, padx=12, pady=(0, 8))

        label = tk.Label(
            quick_frame,
            text="Quick questions:",
            bg=self.frame_bg,
            fg=self.text_color,
            font=self.small_font
        )
        label.pack(anchor='w', pady=(0, 4))

        for question in quick_questions:
            button = tk.Button(
                quick_frame,
                text=question,
                command=lambda q=question: self.ask_quick_question(q),
                bg=self.accent_color,
                fg="#ffffff",
                font=self.small_font,
                relief=tk.FLAT,
                padx=10,
                pady=6
            )
            button.pack(side=tk.LEFT, padx=4, pady=2)

    def _build_status_bar(self):
        status_frame = tk.Frame(self.root, bg=self.frame_bg)
        status_frame.pack(fill=tk.X, padx=12, pady=(0, 12))

        self.status_label = tk.Label(
            status_frame,
            text="Type a message and press Enter or Send.",
            bg=self.frame_bg,
            fg=self.text_color,
            font=self.small_font,
            anchor='w'
        )
        self.status_label.pack(fill=tk.X)

    def _show_intro_messages(self):
        self.add_message("Bot", "Namaste! Welcome to the Smart ChatBot.")
        self.add_message("Bot", self._current_greeting())
        self.add_message("Bot", "Ask a question or choose one of the quick replies.")
        self.user_input.focus()

    def _current_greeting(self):
        hour = datetime.datetime.now().hour
        if 5 <= hour <= 11:
            return "Good morning!"
        if 11 < hour <= 17:
            return "Good afternoon!"
        if 17 < hour <= 20:
            return "Good evening!"
        return "Good night!"

    def get_response(self, user_question):
        normalized_input = re.sub(r"\s+", " ", user_question.lower().strip())
        normalized_input = re.sub(r"[^a-z0-9 ]+", "", normalized_input)
        for key, value in responses.items():
            normalized_key = re.sub(r"\s+", " ", key.lower().strip())
            normalized_key = re.sub(r"[^a-z0-9 ]+", "", normalized_key)
            if normalized_key in normalized_input:
                return value
        return "I am not able to tell that yet. Mai jald hi ye sikh lunga."

    def add_message(self, sender, message):
        timestamp = datetime.datetime.now().strftime("%H:%M")
        formatted = f"[{timestamp}] {sender}: {message}\n\n"
        self.chat_box.config(state='normal')
        self.chat_box.insert(tk.END, formatted)
        self.chat_box.config(state='disabled')
        self.chat_box.see(tk.END)

    def send_message(self):
        question = self.user_input.get().strip()
        if not question:
            self.update_status("Please type a message before sending.")
            return

        self.add_message("You", question)
        self.user_input.delete(0, tk.END)

        response = self.get_response(question)
        self.add_message("Bot", response)

        if question.lower() == "bye":
            self.update_status("Shutting down in 1 second...")
            self.root.after(1000, self.root.destroy)
        else:
            self.update_status("Sent! Ask another question or choose a quick reply.")

    def on_enter_press(self, event):
        self.send_message()

    def ask_quick_question(self, question):
        self.user_input.delete(0, tk.END)
        self.user_input.insert(0, question)
        self.send_message()

    def clear_chat(self):
        self.chat_box.config(state='normal')
        self.chat_box.delete('1.0', tk.END)
        self.chat_box.config(state='disabled')
        self.update_status("Chat cleared. Start a new conversation.")

    def toggle_theme(self):
        self.theme = "dark" if self.theme == "light" else "light"
        self._apply_theme()
        self._refresh_widgets()
        self.theme_button.config(text="Light Mode" if self.theme == "dark" else "Dark Mode")
        self.update_status(f"Switched to {self.theme} theme.")

    def _refresh_widgets(self):
        self.root.configure(bg=self.frame_bg)
        for widget in self.root.winfo_children():
            if isinstance(widget, tk.Frame):
                widget.configure(bg=self.frame_bg)
                for child in widget.winfo_children():
                    self._style_widget(child)
            else:
                self._style_widget(widget)

        self.chat_box.configure(bg=self.entry_bg, fg=self.text_color)
        self.user_input.configure(bg=self.entry_bg, fg=self.text_color)

    def _style_widget(self, widget):
        if isinstance(widget, tk.Label):
            widget.configure(bg=self.frame_bg, fg=self.text_color)
        elif isinstance(widget, tk.Button):
            widget.configure(bg=self.button_bg, fg=self.button_fg, activebackground=self.accent_color, activeforeground="#ffffff")
        elif isinstance(widget, tk.Entry):
            widget.configure(bg=self.entry_bg, fg=self.text_color)

    def update_status(self, text):
        self.status_label.config(text=text)

    def show_about(self):
        self.add_message("Bot", "This chat interface is built with Tkinter and supports quick replies, themes, and a modern layout.")
        self.update_status("About information displayed.")


if __name__ == "__main__":
    root = tk.Tk()
    app = ChatBotGUI(root)
    root.mainloop()

