import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog
import subprocess
import threading
import os
import sys

# Configure appearance
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class RepairApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("FPV DVR Repair Tool")
        self.geometry("700x550")
        self.minsize(600, 500)

        # Main Layout configuration
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)

        # --- Section 1: File Selection ---
        self.file_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.file_frame.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        self.file_frame.grid_columnconfigure(1, weight=1)

        # Healthy File
        ctk.CTkLabel(self.file_frame, text="Healthy Reference Video:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.healthy_entry = ctk.CTkEntry(self.file_frame, placeholder_text="Select a working video...")
        self.healthy_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        self.healthy_btn = ctk.CTkButton(self.file_frame, text="Browse", width=80, command=self.browse_healthy)
        self.healthy_btn.grid(row=0, column=2, padx=5, pady=5)

        # Corrupted File
        ctk.CTkLabel(self.file_frame, text="Corrupted Video:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.corrupt_entry = ctk.CTkEntry(self.file_frame, placeholder_text="Select the broken video...")
        self.corrupt_entry.grid(row=1, column=1, padx=5, pady=5, sticky="ew")
        self.corrupt_btn = ctk.CTkButton(self.file_frame, text="Browse", width=80, command=self.browse_corrupt)
        self.corrupt_btn.grid(row=1, column=2, padx=5, pady=5)

        # --- Section 2: Options ---
        self.options_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.options_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")

        self.skip_unknown_var = tk.BooleanVar(value=True)
        self.skip_checkbox = ctk.CTkCheckBox(
            self.options_frame, 
            text="Skip unknown sequences (-s) [Recommended for DVRs]", 
            variable=self.skip_unknown_var
        )
        self.skip_checkbox.pack(side="left", padx=5)

        # --- Section 3: Action Buttons ---
        self.action_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.action_frame.grid(row=2, column=0, padx=20, pady=10, sticky="ew")

        self.repair_btn = ctk.CTkButton(self.action_frame, text="Repair Video", command=self.start_repair, height=40, font=("Inter", 15, "bold"))
        self.repair_btn.pack(fill="x", padx=5)

        # --- Section 4: Output Log ---
        self.log_textbox = ctk.CTkTextbox(self, state="disabled", wrap="word", font=("Consolas", 12))
        self.log_textbox.grid(row=3, column=0, padx=20, pady=(10, 20), sticky="nsew")

    def browse_healthy(self):
        filename = filedialog.askopenfilename(title="Select Healthy Reference Video", filetypes=[("Video files", "*.mov *.mp4 *.m4v")])
        if filename:
            self.healthy_entry.delete(0, "end")
            self.healthy_entry.insert(0, filename)

    def browse_corrupt(self):
        filename = filedialog.askopenfilename(title="Select Corrupted Video", filetypes=[("Video files", "*.mov *.mp4 *.m4v")])
        if filename:
            self.corrupt_entry.delete(0, "end")
            self.corrupt_entry.insert(0, filename)

    def log(self, message):
        self.log_textbox.configure(state="normal")
        self.log_textbox.insert("end", message)
        self.log_textbox.see("end")
        self.log_textbox.configure(state="disabled")

    def resolve_untrunc_path(self):
        # Check current directory for untrunc binary
        if sys.platform == "win32":
            binary_name = "untrunc.exe"
        else:
            binary_name = "./untrunc"

        if os.path.exists(os.path.join(os.getcwd(), "untrunc")):
            return os.path.join(os.getcwd(), "untrunc")
        return "untrunc"  # Fallback to PATH

    def start_repair(self):
        healthy_file = self.healthy_entry.get()
        corrupt_file = self.corrupt_entry.get()

        if not healthy_file or not corrupt_file:
            self.log("Error: Please select both a healthy reference video and a corrupted video.\n")
            return

        untrunc_path = self.resolve_untrunc_path()
        command = [untrunc_path]
        
        if self.skip_unknown_var.get():
            command.append("-s")
            
        command.extend([healthy_file, corrupt_file])

        self.repair_btn.configure(state="disabled")
        self.log(f"Starting repair process...\nCommand: {' '.join(command)}\n\n")

        # Run in a separate thread so we don't freeze the GUI
        threading.Thread(target=self.run_untrunc, args=(command,), daemon=True).start()

    def run_untrunc(self, command):
        try:
            # Note: untrunc usually outputs to stdout and stderr
            process = subprocess.Popen(
                command, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.STDOUT, 
                text=True,
                bufsize=1
            )

            for line in process.stdout:
                # Use after() to safely update GUI from a background thread
                self.after(0, self.log, line)

            process.wait()
            
            if process.returncode == 0:
                self.after(0, self.log, "\n✅ Repair process finished successfully!\n")
            else:
                self.after(0, self.log, f"\n❌ Process exited with error code: {process.returncode}\n")

        except FileNotFoundError:
            self.after(0, self.log, "\n❌ Error: 'untrunc' binary not found. Please ensure it is in the same directory as this script or in your system PATH.\n")
        except Exception as e:
            self.after(0, self.log, f"\n❌ An unexpected error occurred: {str(e)}\n")
        finally:
            self.after(0, self.repair_btn.configure, {"state": "normal"})

if __name__ == "__main__":
    app = RepairApp()
    app.mainloop()
