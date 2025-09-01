#!/usr/bin/env python3
"""
GUI version of the Markov Text Generator

A simple tkinter-based interface for the Markov text generator.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog, messagebox
import sys
from pathlib import Path

# Import the Markov generator functions
from markov_text_generator import (
    preprocess_text,
    build_markov_model,
    convert_counts_to_probabilities,
    generate_text,
    load_text_from_file,
)


class MarkovGeneratorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Markov Chain Text Generator")
        self.root.geometry("800x600")
        
        # Store the current model
        self.current_model = None
        self.current_order = 1
        
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the user interface."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=1)
        main_frame.rowconfigure(6, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Markov Chain Text Generator", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Input section
        input_frame = ttk.LabelFrame(main_frame, text="Input Corpus", padding="10")
        input_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        input_frame.columnconfigure(0, weight=1)
        
        # File input
        ttk.Label(input_frame, text="Load from file:").grid(row=0, column=0, sticky=tk.W)
        self.file_path_var = tk.StringVar()
        file_entry = ttk.Entry(input_frame, textvariable=self.file_path_var, width=50)
        file_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        
        file_button = ttk.Button(input_frame, text="Browse", command=self.load_file)
        file_button.grid(row=1, column=1, padx=(5, 0))
        
        # Or text input
        ttk.Label(input_frame, text="Or paste text directly:").grid(row=2, column=0, sticky=tk.W, pady=(10, 0))
        
        self.text_input = scrolledtext.ScrolledText(input_frame, height=6, width=60)
        self.text_input.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(5, 0))
        
        # Load button
        load_button = ttk.Button(input_frame, text="Load Corpus", command=self.load_corpus)
        load_button.grid(row=4, column=0, columnspan=2, pady=(10, 0))
        
        # Parameters section
        params_frame = ttk.LabelFrame(main_frame, text="Generation Parameters", padding="10")
        params_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Order
        ttk.Label(params_frame, text="Markov Chain Order:").grid(row=0, column=0, sticky=tk.W)
        self.order_var = tk.IntVar(value=1)
        order_spinbox = ttk.Spinbox(params_frame, from_=1, to=5, textvariable=self.order_var, width=10)
        order_spinbox.grid(row=0, column=1, sticky=tk.W, padx=(5, 0))
        
        # Length
        ttk.Label(params_frame, text="Output Length (words):").grid(row=0, column=2, sticky=tk.W, padx=(20, 0))
        self.length_var = tk.IntVar(value=50)
        length_spinbox = ttk.Spinbox(params_frame, from_=1, to=500, textvariable=self.length_var, width=10)
        length_spinbox.grid(row=0, column=3, sticky=tk.W, padx=(5, 0))
        
        # Seed
        ttk.Label(params_frame, text="Random Seed:").grid(row=0, column=4, sticky=tk.W, padx=(20, 0))
        self.seed_var = tk.IntVar(value=42)
        seed_spinbox = ttk.Spinbox(params_frame, from_=1, to=999999, textvariable=self.seed_var, width=10)
        seed_spinbox.grid(row=0, column=5, sticky=tk.W, padx=(5, 0))
        
        # Generate button
        generate_button = ttk.Button(params_frame, text="Generate Text", command=self.generate_text)
        generate_button.grid(row=1, column=0, columnspan=6, pady=(10, 0))
        
        # Output section
        output_frame = ttk.LabelFrame(main_frame, text="Generated Text", padding="10")
        output_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
        self.output_text = scrolledtext.ScrolledText(output_frame, height=15, width=80)
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def load_file(self):
        """Open file dialog to select a text file."""
        file_path = filedialog.askopenfilename(
            title="Select Text File",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if file_path:
            self.file_path_var.set(file_path)
            # Clear text input when file is selected
            self.text_input.delete(1.0, tk.END)
    
    def load_corpus(self):
        """Load the corpus from file or text input."""
        try:
            self.status_var.set("Loading corpus...")
            self.root.update()
            
            raw_text = ""
            
            # Try to load from file first
            file_path = self.file_path_var.get().strip()
            if file_path:
                try:
                    raw_text = load_text_from_file(file_path)
                    self.status_var.set(f"Loaded corpus from file: {Path(file_path).name}")
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to load file: {e}")
                    return
            else:
                # Load from text input
                raw_text = self.text_input.get(1.0, tk.END).strip()
                if not raw_text:
                    messagebox.showwarning("Warning", "Please provide text input or select a file.")
                    return
                self.status_var.set("Loaded corpus from text input")
            
            # Process the text
            words = preprocess_text(raw_text)
            if len(words) == 0:
                messagebox.showerror("Error", "No valid words found in the corpus.")
                return
            
            # Build the model
            order = self.order_var.get()
            transitions = build_markov_model(words, order=order)
            self.current_model = convert_counts_to_probabilities(transitions)
            self.current_order = order
            
            if not self.current_model:
                messagebox.showerror("Error", "Failed to build model. Try a larger corpus or lower order.")
                return
            
            self.status_var.set(f"Model built successfully with {len(words)} words, {len(self.current_model)} states")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load corpus: {e}")
            self.status_var.set("Error loading corpus")
    
    def generate_text(self):
        """Generate text using the current model."""
        if not self.current_model:
            messagebox.showwarning("Warning", "Please load a corpus first.")
            return
        
        try:
            self.status_var.set("Generating text...")
            self.root.update()
            
            length = self.length_var.get()
            seed = self.seed_var.get()
            
            # Generate multiple samples
            output_lines = []
            for i in range(3):
                sample_seed = seed + i
                generated = generate_text(
                    model_probs=self.current_model,
                    length=length,
                    seed=sample_seed,
                    order=self.current_order,
                )
                output_lines.append(f"Sample {i + 1} (seed={sample_seed}):")
                output_lines.append(generated)
                output_lines.append("")
            
            # Display the output
            self.output_text.delete(1.0, tk.END)
            self.output_text.insert(1.0, "\n".join(output_lines))
            
            self.status_var.set(f"Generated {length} words successfully")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate text: {e}")
            self.status_var.set("Error generating text")


def main():
    """Main function to run the GUI."""
    root = tk.Tk()
    app = MarkovGeneratorGUI(root)
    
    # Handle window closing
    def on_closing():
        root.destroy()
        sys.exit(0)
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    # Start the GUI
    root.mainloop()


if __name__ == "__main__":
    main()
