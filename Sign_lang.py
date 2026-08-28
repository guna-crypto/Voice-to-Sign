import speech_recognition as sr
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
import threading

class SignLanguageConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Speech to Sign Language Converter")
        self.root.geometry("900x700")
        self.root.configure(bg='#2c3e50')
        
        # Initialize speech recognizer
        self.recognizer = sr.Recognizer()
        self.is_listening = False
        
        # Sign language images directory - YOU WILL ADD YOUR IMAGES HERE
        self.sign_images_dir = "sign_language_images"
        
        # Check if directory exists
        if not os.path.exists(self.sign_images_dir):
            messagebox.showwarning(
                "Images Folder Not Found",
                f"Please create a folder named '{self.sign_images_dir}' and add your sign language images.\n\n"
                "Image naming format:\n"
                "- For letters: A.png, B.png, C.png, etc.\n"
                "- For numbers: 0.png, 1.png, 2.png, etc.\n"
                "- For words: HELLO.png, THANK.png, YOU.png, etc."
            )
            os.makedirs(self.sign_images_dir)
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Title Label
        title_label = tk.Label(
            self.root,
            text="🤟 Speech to Sign Language Converter 🤟",
            font=("Arial", 24, "bold"),
            bg='#2c3e50',
            fg='white'
        )
        title_label.pack(pady=20)
        
        # Instructions
        instructions = tk.Label(
            self.root,
            text="Click 'Start Listening' and speak clearly. The system will convert your speech to sign language!",
            font=("Arial", 11),
            bg='#2c3e50',
            fg='#ecf0f1',
            wraplength=800
        )
        instructions.pack(pady=5)
        
        # Control Frame
        control_frame = tk.Frame(self.root, bg='#2c3e50')
        control_frame.pack(pady=15)
        
        # Start Listening Button
        self.listen_btn = tk.Button(
            control_frame,
            text="🎤 Start Listening",
            font=("Arial", 14, "bold"),
            bg='#27ae60',
            fg='white',
            command=self.toggle_listening,
            padx=20,
            pady=10,
            cursor='hand2'
        )
        self.listen_btn.pack(side=tk.LEFT, padx=10)
        
        # Clear Button
        clear_btn = tk.Button(
            control_frame,
            text="🗑️ Clear",
            font=("Arial", 14, "bold"),
            bg='#e74c3c',
            fg='white',
            command=self.clear_display,
            padx=20,
            pady=10,
            cursor='hand2'
        )
        clear_btn.pack(side=tk.LEFT, padx=10)
        
        # Status Label
        self.status_label = tk.Label(
            self.root,
            text="Status: Ready",
            font=("Arial", 12),
            bg='#2c3e50',
            fg='#f39c12'
        )
        self.status_label.pack(pady=5)
        
        # Recognized Text Display
        text_frame = tk.Frame(self.root, bg='#34495e')
        text_frame.pack(pady=10, padx=20, fill=tk.X)
        
        tk.Label(
            text_frame,
            text="Recognized Text:",
            font=("Arial", 12, "bold"),
            bg='#34495e',
            fg='white'
        ).pack(anchor=tk.W, padx=10, pady=5)
        
        self.text_display = tk.Text(
            text_frame,
            height=3,
            font=("Arial", 14),
            bg='white',
            fg='#2c3e50',
            wrap=tk.WORD
        )
        self.text_display.pack(padx=10, pady=5, fill=tk.X)
        
        # Sign Language Display Frame
        sign_frame = tk.Frame(self.root, bg='#34495e')
        sign_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)
        
        tk.Label(
            sign_frame,
            text="Sign Language Display:",
            font=("Arial", 12, "bold"),
            bg='#34495e',
            fg='white'
        ).pack(anchor=tk.W, padx=10, pady=5)
        
        # Canvas for sign images with scrollbar
        canvas_frame = tk.Frame(sign_frame, bg='white')
        canvas_frame.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)
        
        self.canvas = tk.Canvas(canvas_frame, bg='white', highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL, command=self.canvas.xview)
        
        self.canvas.configure(xscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        self.canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        
        self.image_frame = tk.Frame(self.canvas, bg='white')
        self.canvas.create_window((0, 0), window=self.image_frame, anchor=tk.NW)
        
        self.image_frame.bind('<Configure>', lambda e: self.canvas.configure(scrollregion=self.canvas.bbox('all')))
        
        # Store references to images to prevent garbage collection
        self.displayed_images = []
    
    def toggle_listening(self):
        """Toggle speech recognition on/off"""
        if not self.is_listening:
            self.is_listening = True
            self.listen_btn.config(text="⏹️ Stop Listening", bg='#e74c3c')
            self.status_label.config(text="Status: Listening... Speak now!", fg='#27ae60')
            threading.Thread(target=self.listen_to_speech, daemon=True).start()
        else:
            self.is_listening = False
            self.listen_btn.config(text="🎤 Start Listening", bg='#27ae60')
            self.status_label.config(text="Status: Stopped", fg='#e74c3c')
    
    def listen_to_speech(self):
        """Listen to speech and convert to text"""
        try:
            with sr.Microphone() as source:
                self.status_label.config(text="Status: Adjusting for ambient noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                
                while self.is_listening:
                    try:
                        self.status_label.config(text="Status: Listening... Speak now!", fg='#27ae60')
                        audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                        
                        self.status_label.config(text="Status: Processing speech...")
                        text = self.recognizer.recognize_google(audio)
                        
                        # Update UI in main thread
                        self.root.after(0, self.process_text, text)
                        
                    except sr.WaitTimeoutError:
                        continue
                    except sr.UnknownValueError:
                        self.root.after(0, self.status_label.config, 
                                      {'text': 'Status: Could not understand audio', 'fg': '#e74c3c'})
                    except sr.RequestError as e:
                        self.root.after(0, messagebox.showerror, 
                                      "Error", f"Could not request results: {e}")
                        break
                        
        except Exception as e:
            self.root.after(0, messagebox.showerror, "Error", f"Microphone error: {e}")
            self.is_listening = False
            self.root.after(0, self.listen_btn.config, 
                          {'text': '🎤 Start Listening', 'bg': '#27ae60'})
    
    def process_text(self, text):
        """Process recognized text and display sign language"""
        # Display recognized text
        self.text_display.insert(tk.END, text + " ")
        self.text_display.see(tk.END)
        
        # Convert to sign language
        self.display_sign_language(text)
        
        self.status_label.config(text=f"Status: Converted '{text}' to sign language", fg='#27ae60')
    
    def display_sign_language(self, text):
        """Display sign language images for the text"""
        # Split text into words
        words = text.upper().split()
        
        for word in words:
            # Remove punctuation
            clean_word = ''.join(filter(str.isalnum, word))
            
            if not clean_word:
                continue
            
            # Check if we have a sign for the whole word
            word_image_path = os.path.join(self.sign_images_dir, f"{clean_word}.png")
            
            # Try different image extensions
            if not os.path.exists(word_image_path):
                word_image_path = os.path.join(self.sign_images_dir, f"{clean_word}.jpg")
            if not os.path.exists(word_image_path):
                word_image_path = os.path.join(self.sign_images_dir, f"{clean_word}.jpeg")
            
            if os.path.exists(word_image_path):
                # Display word sign
                self._display_image(word_image_path, clean_word, is_word=True)
            else:
                # Fingerspell the word letter by letter
                for char in clean_word:
                    # Try different extensions
                    image_path = os.path.join(self.sign_images_dir, f"{char}.png")
                    if not os.path.exists(image_path):
                        image_path = os.path.join(self.sign_images_dir, f"{char}.jpg")
                    if not os.path.exists(image_path):
                        image_path = os.path.join(self.sign_images_dir, f"{char}.jpeg")
                    
                    if os.path.exists(image_path):
                        self._display_image(image_path, char, is_word=False)
                    else:
                        # If image not found, show placeholder
                        self._show_missing_image(char)
            
            # Add space indicator after each word
            space_label = tk.Label(
                self.image_frame,
                text="⎵",
                font=("Arial", 24, "bold"),
                bg='#ecf0f1',
                fg='#7f8c8d',
                width=3,
                height=6,
                borderwidth=2,
                relief=tk.SOLID
            )
            space_label.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Update scroll region
        self.canvas.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox('all'))
        self.canvas.xview_moveto(1.0)
    
    def _display_image(self, image_path, text, is_word=False):
        """Helper function to display a sign image"""
        try:
            # Load and resize image
            img = Image.open(image_path)
            
            # Resize to fit display
            size = (200, 220) if is_word else (180, 180)
            img.thumbnail(size, Image.Resampling.LANCZOS)
            
            photo = ImageTk.PhotoImage(img)
            
            # Create frame for image
            frame = tk.Frame(self.image_frame, bg='white', borderwidth=2, relief=tk.SOLID)
            frame.pack(side=tk.LEFT, padx=5, pady=5)
            
            # Create label with image
            img_label = tk.Label(frame, image=photo, bg='white')
            img_label.image = photo
            img_label.pack()
            
            # Add text label below image
            text_label = tk.Label(
                frame,
                text=text,
                font=("Arial", 10, "bold" if is_word else "normal"),
                bg='white',
                fg='#e74c3c' if is_word else '#2c3e50'
            )
            text_label.pack(pady=(2, 5))
            
            self.displayed_images.append(photo)
        except Exception as e:
            self._show_missing_image(text)
    
    def _show_missing_image(self, text):
        """Show placeholder when image is missing"""
        frame = tk.Frame(self.image_frame, bg='#ecf0f1', borderwidth=2, relief=tk.SOLID)
        frame.pack(side=tk.LEFT, padx=5, pady=5)
        
        label = tk.Label(
            frame,
            text=f"?\n{text}\n(Image\nMissing)",
            font=("Arial", 12),
            bg='#ecf0f1',
            fg='#e74c3c',
            width=12,
            height=8
        )
        label.pack(padx=10, pady=10)
    
    def clear_display(self):
        """Clear all displays"""
        self.text_display.delete(1.0, tk.END)
        
        # Clear image frame
        for widget in self.image_frame.winfo_children():
            widget.destroy()
        
        self.displayed_images.clear()
        self.status_label.config(text="Status: Display cleared", fg='#f39c12')

def main():
    root = tk.Tk()
    app = SignLanguageConverter(root)
    root.mainloop()

if __name__ == "__main__":
    main()