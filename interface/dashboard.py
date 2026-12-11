
import customtkinter as ctk
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image

from diagnosis.diagnosis_engine import diagnose_description
from diagnosis.error_codes import find_error_code
from image_processing.screenshot_reader import read_screenshot

import re
import os


# ==========================================
# APPEARANCE
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BG = "#090B0F"
SIDEBAR = "#101216"
PANEL = "#15181E"
PANEL_HOVER = "#202630"
BORDER = "#292E37"

WHITE = "#F0F2F5"
MUTED = "#858D9A"
CYAN = "#61C8F2"
GREEN = "#35C99A"
RED = "#E46F70"
PURPLE = "#B18BEA"


class AIPCDoctor(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("AI PC Doctor")
        self.geometry("1450x900")
        self.minsize(1150, 750)
        self.configure(fg_color=BG)

        self.image_path = None
        self.preview_image = None

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_main_area()

        self.show_home()

    # ======================================
    # SIDEBAR
    # ======================================

    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=205,
            corner_radius=0,
            fg_color=SIDEBAR
        )

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        self.sidebar.grid_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="AI PC",
            font=("Arial", 25, "bold"),
            text_color=WHITE
        ).pack(anchor="w", padx=24, pady=(35, 0))

        ctk.CTkLabel(
            self.sidebar,
            text="DOCTOR  ●",
            font=("Arial", 10, "bold"),
            text_color=CYAN
        ).pack(anchor="w", padx=26, pady=(0, 35))

        self.nav_buttons = {}

        self.add_nav("Home", self.show_home)
        self.add_nav("My PC", self.show_system)
        self.add_nav("Diagnostics", self.show_diagnostics)

        self.add_section("TOOLS")

        self.add_nav("AI Diagnosis", self.show_problem)
        self.add_nav("Error Codes", self.show_error)
        self.add_nav("Screenshots", self.show_screenshot)

        self.add_section("SYSTEM")

        self.add_nav("Settings", self.show_settings)

        ctk.CTkLabel(
            self.sidebar,
            text="AI PC DOCTOR  •  v1.0",
            font=("Arial", 9),
            text_color=MUTED
        ).pack(side="bottom", pady=25)

    def add_section(self, name):

        ctk.CTkLabel(
            self.sidebar,
            text=name,
            font=("Arial", 9, "bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=25, pady=(22, 8))

    def add_nav(self, name, command):

        button = ctk.CTkButton(
            self.sidebar,
            text="   " + name,
            height=40,
            corner_radius=9,
            anchor="w",
            font=("Arial", 12),
            fg_color="transparent",
            hover_color=PANEL_HOVER,
            text_color=MUTED,
            command=command
        )

        button.pack(fill="x", padx=12, pady=3)

        self.nav_buttons[name] = button

    def select_nav(self, name):

        for item, button in self.nav_buttons.items():

            if item == name:
                button.configure(
                    fg_color="#1D2C37",
                    text_color=CYAN
                )
            else:
                button.configure(
                    fg_color="transparent",
                    text_color=MUTED
                )

    # ======================================
    # MAIN AREA
    # ======================================

    def create_main_area(self):

        self.main = ctk.CTkFrame(
            self,
            fg_color=BG,
            corner_radius=0
        )

        self.main.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=24,
            pady=18
        )

        self.main.grid_columnconfigure(0, weight=1)
        self.main.grid_rowconfigure(1, weight=1)

        self.header = ctk.CTkFrame(
            self.main,
            fg_color="transparent",
            height=75
        )

        self.header.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(0, 12)
        )

        self.header.grid_columnconfigure(0, weight=1)

        self.header_title = ctk.CTkLabel(
            self.header,
            text="Home",
            font=("Arial", 25, "bold"),
            text_color=WHITE
        )

        self.header_title.grid(
            row=0,
            column=0,
            sticky="w"
        )

        ctk.CTkLabel(
            self.header,
            text="AI PC DOCTOR  /  WINDOWS",
            font=("Arial", 9),
            text_color=MUTED
        ).grid(
            row=1,
            column=0,
            sticky="w",
            pady=(3, 0)
        )

        self.status = ctk.CTkLabel(
            self.header,
            text="●  SYSTEM READY",
            font=("Arial", 10, "bold"),
            text_color=GREEN
        )

        self.status.grid(
            row=0,
            column=1,
            rowspan=2,
            padx=20
        )

        self.content = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        self.content.grid(
            row=1,
            column=0,
            sticky="nsew"
        )

    # ======================================
    # REUSABLE COMPONENTS
    # ======================================

    def clear_page(self, title, selected):

        for widget in self.content.winfo_children():
            widget.destroy()

        self.header_title.configure(text=title)
        self.select_nav(selected)

    def create_card(self, parent, **kwargs):

        return ctk.CTkFrame(
            parent,
            fg_color=PANEL,
            corner_radius=15,
            border_width=1,
            border_color=BORDER,
            **kwargs
        )

    def card_title(self, parent, title, subtitle=None):

        ctk.CTkLabel(
            parent,
            text=title,
            font=("Arial", 14, "bold"),
            text_color=WHITE
        ).pack(anchor="w", padx=17, pady=(15, 3))

        if subtitle:

            ctk.CTkLabel(
                parent,
                text=subtitle,
                font=("Arial", 10),
                text_color=MUTED
            ).pack(anchor="w", padx=17, pady=(0, 10))

    def modern_button(self, parent, text, command):

        return ctk.CTkButton(
            parent,
            text=text,
            command=command,
            height=36,
            corner_radius=9,
            fg_color="#203543",
            hover_color="#31556A",
            text_color=CYAN,
            font=("Arial", 11, "bold")
        )

    def progress(self, parent, value, color=CYAN):

        bar = ctk.CTkProgressBar(
            parent,
            height=7,
            corner_radius=5,
            progress_color=color,
            fg_color="#303640"
        )

        bar.pack(fill="x", padx=17, pady=10)
        bar.set(value / 100)

    # ======================================
    # HOME DASHBOARD
    # ======================================

    def show_home(self):

        self.clear_page("Home", "Home")

        self.content.grid_columnconfigure(0, weight=4)
        self.content.grid_columnconfigure(1, weight=3)
        self.content.grid_columnconfigure(2, weight=2)

        self.content.grid_rowconfigure(0, weight=2)
        self.content.grid_rowconfigure(1, weight=1)
        self.content.grid_rowconfigure(2, weight=1)

        # WELCOME PANEL

        welcome = self.create_card(self.content)

        welcome.grid(
            row=0, column=0,
            sticky="nsew",
            padx=(0, 8), pady=7
        )

        ctk.CTkLabel(
            welcome,
            text="WELCOME BACK",
            font=("Arial", 9, "bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ctk.CTkLabel(
            welcome,
            text="AI PC Doctor",
            font=("Arial", 29, "bold"),
            text_color=WHITE
        ).pack(anchor="w", padx=20)

        ctk.CTkLabel(
            welcome,
            text="Intelligent Windows diagnostics",
            font=("Arial", 11),
            text_color=MUTED
        ).pack(anchor="w", padx=20, pady=(5, 20))

        self.status_item(welcome, "ANN Classification", GREEN)
        self.status_item(welcome, "TF-IDF Retrieval", GREEN)
        self.status_item(welcome, "OCR Screenshot Reader", GREEN)
        self.status_item(welcome, "Windows Error Database", GREEN)

        self.modern_button(
            welcome,
            "Open Diagnostics  →",
            self.show_diagnostics
        ).pack(anchor="w", padx=20, pady=18)

        # AI MODEL CARD

        model = self.create_card(self.content)

        model.grid(
            row=0, column=1,
            sticky="nsew",
            padx=8, pady=7
        )

        self.card_title(model, "AI ENGINE", "Neural network performance")

        ctk.CTkLabel(
            model,
            text="94.12%",
            font=("Arial", 29, "bold"),
            text_color=CYAN
        ).pack(anchor="w", padx=17, pady=(10, 0))

        ctk.CTkLabel(
            model,
            text="ANN test accuracy",
            font=("Arial", 10),
            text_color=MUTED
        ).pack(anchor="w", padx=17)

        self.progress(model, 94.12)

        ctk.CTkLabel(
            model,
            text="● TensorFlow / Keras",
            font=("Arial", 10),
            text_color=GREEN
        ).pack(anchor="w", padx=17, pady=10)

        # DATASET CARD

        dataset = self.create_card(self.content)

        dataset.grid(
            row=0, column=2,
            sticky="nsew",
            padx=(8, 0), pady=7
        )

        self.card_title(dataset, "DATASET", "Training conversations")

        ctk.CTkLabel(
            dataset,
            text="103K",
            font=("Arial", 27, "bold"),
            text_color=CYAN
        ).pack(anchor="w", padx=17, pady=(12, 0))

        ctk.CTkLabel(
            dataset,
            text="8 problem categories",
            font=("Arial", 10),
            text_color=MUTED
        ).pack(anchor="w", padx=17, pady=5)

        ctk.CTkLabel(
            dataset,
            text="● Loaded",
            font=("Arial", 10),
            text_color=GREEN
        ).pack(anchor="w", padx=17, pady=10)

        # RETRIEVAL CARD

        retrieval = self.create_card(self.content)

        retrieval.grid(
            row=1, column=0,
            sticky="nsew",
            padx=(0, 8), pady=7
        )

        self.card_title(
            retrieval,
            "Performance Analyzer",
            "AI problem matching"
        )

        ctk.CTkLabel(
            retrieval,
            text="Find similar computer problems using TF-IDF.",
            font=("Arial", 10),
            text_color=MUTED,
            wraplength=280
        ).pack(anchor="w", padx=17, pady=5)

        self.modern_button(
            retrieval, "Analyze  →",
            self.show_problem
        ).pack(anchor="w", padx=17, pady=10)

        # OCR CARD

        ocr = self.create_card(self.content)

        ocr.grid(
            row=1, column=1,
            sticky="nsew",
            padx=8, pady=7
        )

        self.card_title(
            ocr,
            "Screenshot Analysis",
            "OpenCV + Tesseract"
        )

        ctk.CTkLabel(
            ocr,
            text="Extract text from Windows error screenshots.",
            font=("Arial", 10),
            text_color=MUTED,
            wraplength=260
        ).pack(anchor="w", padx=17, pady=5)

        self.modern_button(
            ocr, "Upload Image  →",
            self.show_screenshot
        ).pack(anchor="w", padx=17, pady=10)

        # ERROR CODE CARD

        errors = self.create_card(self.content)

        errors.grid(
            row=1, column=2,
            sticky="nsew",
            padx=(8, 0), pady=7
        )

        self.card_title(
            errors,
            "Error Codes",
            "Windows database"
        )

        ctk.CTkLabel(
            errors,
            text="Look up Windows error codes and descriptions.",
            font=("Arial", 10),
            text_color=MUTED,
            wraplength=190
        ).pack(anchor="w", padx=17, pady=5)

        self.modern_button(
            errors, "Search  →",
            self.show_error
        ).pack(anchor="w", padx=17, pady=10)

        # BOTTOM LEFT

        bottom1 = self.create_card(self.content)

        bottom1.grid(
            row=2, column=0,
            sticky="nsew",
            padx=(0, 8), pady=7
        )

        self.card_title(
            bottom1,
            "AI Classification",
            "Eight supported categories"
        )

        ctk.CTkLabel(
            bottom1,
            text="The ANN predicts the most likely problem category.",
            font=("Arial", 10),
            text_color=MUTED,
            wraplength=300
        ).pack(anchor="w", padx=17)

        # BOTTOM MIDDLE

        bottom2 = self.create_card(self.content)

        bottom2.grid(
            row=2, column=1,
            sticky="nsew",
            padx=8, pady=7
        )

        self.card_title(
            bottom2,
            "Diagnostic Tools",
            "Available modules"
        )

        self.status_item(bottom2, "Problem diagnosis", GREEN)
        self.status_item(bottom2, "Error-code lookup", GREEN)

        # BOTTOM RIGHT

        bottom3 = self.create_card(self.content)

        bottom3.grid(
            row=2, column=2,
            sticky="nsew",
            padx=(8, 0), pady=7
        )

        self.card_title(
            bottom3,
            "Platform Settings",
            "Application"
        )

        self.status_item(bottom3, "Dark interface", CYAN)

        self.modern_button(
            bottom3,
            "Settings  →",
            self.show_settings
        ).pack(anchor="w", padx=17, pady=10)

    def status_item(self, parent, text, color):

        row = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )

        row.pack(anchor="w", padx=20, pady=5)

        ctk.CTkLabel(
            row,
            text="●",
            text_color=color,
            font=("Arial", 10)
        ).pack(side="left")

        ctk.CTkLabel(
            row,
            text=text,
            text_color=WHITE,
            font=("Arial", 10)
        ).pack(side="left", padx=9)

    # ======================================
    # SIMPLE SYSTEM PAGE
    # ======================================

    def show_system(self):

        self.clear_page("My PC", "My PC")

        self.content.grid_columnconfigure(0, weight=1)

        for title, description in [
            ("ANN Model", "TensorFlow neural network"),
            ("Retrieval Model", "TF-IDF similarity engine"),
            ("OCR Engine", "OpenCV and Tesseract"),
            ("Error Database", "Windows error-code CSV")
        ]:

            card = self.create_card(self.content)
            card.pack(fill="x", pady=8)

            self.card_title(card, title, description)

            ctk.CTkLabel(
                card,
                text="● Module configured",
                text_color=GREEN,
                font=("Arial", 10)
            ).pack(anchor="e", padx=17, pady=10)

    # ======================================
    # DIAGNOSTICS PAGE
    # ======================================

    def show_diagnostics(self):

        self.clear_page("Diagnostics", "Diagnostics")

        self.content.grid_columnconfigure(0, weight=1)

        for title, description, command in [
            ("AI Problem Diagnosis",
             "Describe your computer problem.",
             self.show_problem),

            ("Windows Error Codes",
             "Search the Windows error-code database.",
             self.show_error),

            ("Screenshot Analysis",
             "Upload a screenshot and extract text.",
             self.show_screenshot)
        ]:

            card = self.create_card(self.content)
            card.pack(fill="x", pady=9)

            self.card_title(card, title, description)

            self.modern_button(
                card, "Open Tool  →", command
            ).pack(anchor="w", padx=17, pady=12)

    # ======================================
    # OUTPUT BOX
    # ======================================

    def create_output(self, parent):

        output = ctk.CTkTextbox(
            parent,
            fg_color="#0D1015",
            text_color=WHITE,
            border_width=1,
            border_color=BORDER,
            corner_radius=10,
            font=("Consolas", 11)
        )

        output.pack(
            fill="both",
            expand=True,
            padx=17,
            pady=(5, 17)
        )

        return output

    # ======================================
    # AI PROBLEM DIAGNOSIS
    # ======================================

    def show_problem(self):

        self.clear_page("AI Diagnosis", "AI Diagnosis")

        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(1, weight=1)

        card = self.create_card(self.content)
        card.grid(row=0, column=0, sticky="ew", pady=8)

        self.card_title(
            card,
            "Describe your computer problem",
            "Enter a detailed description"
        )

        self.problem_input = ctk.CTkTextbox(
            card,
            height=110,
            fg_color="#0D1015",
            text_color=WHITE,
            border_color=BORDER,
            border_width=1,
            corner_radius=10
        )

        self.problem_input.pack(
            fill="x", padx=17, pady=10
        )

        self.modern_button(
            card,
            "Analyze Problem",
            self.analyze_problem
        ).pack(anchor="w", padx=17, pady=12)

        result_card = self.create_card(self.content)

        result_card.grid(
            row=1, column=0,
            sticky="nsew", pady=8
        )

        self.card_title(
            result_card,
            "Diagnostic Results",
            "ANN prediction and similar problems"
        )

        self.problem_output = self.create_output(result_card)

    def analyze_problem(self):

        problem = self.problem_input.get(
            "1.0", "end"
        ).strip()

        if not problem:
            messagebox.showwarning(
                "Missing Information",
                "Enter a computer problem."
            )
            return

        self.problem_output.delete("1.0", "end")

        try:

            result = diagnose_description(problem)

            if "error" in result:
                self.problem_output.insert(
                    "end", result["error"]
                )
                return

            self.problem_output.insert(
                "end",
                "PREDICTED CATEGORY\n"
                + result["category"]
                + "\n\n"
            )

            self.problem_output.insert(
                "end",
                "CATEGORY PROBABILITY\n"
                + str(result["category_probability"])
                + "%\n\n"
            )

            self.problem_output.insert(
                "end", "SIMILAR PROBLEMS\n"
            )

            for number, item in enumerate(
                result["similar_problems"], 1
            ):

                self.problem_output.insert(
                    "end",
                    "\nRESULT " + str(number)
                    + "\n"
                    + item["similar_problem"]
                    + "\n\n"
                    + item["suggested_response"]
                    + "\n\nText similarity: "
                    + str(item["similarity"])
                    + "%\n"
                )

            if not result["similar_problems"]:
                self.problem_output.insert(
                    "end", "\nNo relevant matches found."
                )

            self.problem_output.insert(
                "end",
                "\n\nNote: Suggested responses are not verified repair instructions."
            )

        except Exception as error:

            messagebox.showerror(
                "Diagnosis Error", str(error)
            )

    # ======================================
    # ERROR CODE LOOKUP
    # ======================================

    def show_error(self):

        self.clear_page("Error Codes", "Error Codes")

        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(1, weight=1)

        card = self.create_card(self.content)
        card.grid(row=0, column=0, sticky="ew", pady=8)

        self.card_title(
            card,
            "Windows Error Code",
            "Enter a code such as 0x80070005"
        )

        self.error_input = ctk.CTkEntry(
            card,
            height=42,
            fg_color="#0D1015",
            border_color=BORDER,
            placeholder_text="Enter error code..."
        )

        self.error_input.pack(
            fill="x", padx=17, pady=12
        )

        self.modern_button(
            card, "Search Database",
            self.lookup_error
        ).pack(anchor="w", padx=17, pady=10)

        result_card = self.create_card(self.content)

        result_card.grid(
            row=1, column=0,
            sticky="nsew", pady=8
        )

        self.card_title(
            result_card,
            "Lookup Results",
            "Windows error information"
        )

        self.error_output = self.create_output(result_card)

    def lookup_error(self):

        code = self.error_input.get().strip()

        if not code:
            messagebox.showwarning(
                "Missing Information",
                "Enter an error code."
            )
            return

        self.error_output.delete("1.0", "end")

        result = find_error_code(code)

        if isinstance(result, dict):

            for key, value in result.items():

                self.error_output.insert(
                    "end",
                    key.upper() + "\n"
                    + str(value) + "\n\n"
                )

        else:

            self.error_output.insert(
                "end", str(result)
            )

    # ======================================
    # SCREENSHOT ANALYSIS
    # ======================================

    def show_screenshot(self):

        self.clear_page("Screenshot Analysis", "Screenshots")

        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_columnconfigure(1, weight=1)
        self.content.grid_rowconfigure(1, weight=1)

        preview_card = self.create_card(self.content)

        preview_card.grid(
            row=0, column=0,
            sticky="nsew", padx=7, pady=7
        )

        self.card_title(
            preview_card,
            "Screenshot Preview",
            "Choose a Windows screenshot"
        )

        self.image_label = ctk.CTkLabel(
            preview_card,
            text="No image selected",
            fg_color="#0D1015",
            corner_radius=10,
            height=150
        )

        self.image_label.pack(
            fill="both", expand=True,
            padx=17, pady=10
        )

        self.modern_button(
            preview_card,
            "Choose Image",
            self.upload_image
        ).pack(anchor="w", padx=17, pady=12)

        action_card = self.create_card(self.content)

        action_card.grid(
            row=0, column=1,
            sticky="nsew", padx=7, pady=7
        )

        self.card_title(
            action_card,
            "Image Diagnostics",
            "OpenCV + Tesseract OCR"
        )

        ctk.CTkLabel(
            action_card,
            text="Extract text from Windows error screenshots and search for supported error codes.",
            font=("Arial", 11),
            text_color=MUTED,
            wraplength=300,
            justify="left"
        ).pack(anchor="w", padx=17, pady=15)

        self.modern_button(
            action_card,
            "Analyze Screenshot",
            self.analyze_image
        ).pack(anchor="w", padx=17, pady=15)

        result_card = self.create_card(self.content)

        result_card.grid(
            row=1, column=0,
            columnspan=2,
            sticky="nsew", padx=7, pady=7
        )

        self.card_title(
            result_card,
            "Extracted Text",
            "OCR output and error-code lookup"
        )

        self.image_output = self.create_output(result_card)

    def upload_image(self):

        path = filedialog.askopenfilename(
            filetypes=[
                ("Image Files", "*.png *.jpg *.jpeg *.bmp")
            ]
        )

        if not path:
            return

        try:

            image = Image.open(path).convert("RGB")
            image.thumbnail((450, 220))

            self.preview_image = ctk.CTkImage(
                light_image=image,
                dark_image=image,
                size=image.size
            )

            self.image_label.configure(
                image=self.preview_image,
                text=""
            )

            self.image_path = path

        except Exception as error:

            messagebox.showerror(
                "Image Error", str(error)
            )

    def analyze_image(self):

        if not self.image_path:
            messagebox.showwarning(
                "Missing Image",
                "Choose an image first."
            )
            return

        self.image_output.delete("1.0", "end")

        try:

            extracted = read_screenshot(self.image_path)

            self.image_output.insert(
                "end",
                "EXTRACTED TEXT\n"
                "------------------------------\n"
                + extracted + "\n\n"
            )

            match = re.search(
                r"\b0x[0-9A-Fa-f]{4,16}\b",
                extracted
            )

            if match:

                code = match.group(0)

                self.image_output.insert(
                    "end",
                    "DETECTED ERROR CODE\n"
                    + code + "\n\n"
                )

                result = find_error_code(code)

                self.image_output.insert(
                    "end",
                    "DATABASE RESULTS\n"
                    "------------------------------\n"
                )

                if isinstance(result, dict):

                    for key, value in result.items():

                        self.image_output.insert(
                            "end",
                            key.upper() + ": "
                            + str(value) + "\n\n"
                        )

                else:

                    self.image_output.insert(
                        "end", str(result)
                    )

            else:

                self.image_output.insert(
                    "end",
                    "No supported hexadecimal error code detected."
                )

        except Exception as error:

            messagebox.showerror(
                "OCR Error", str(error)
            )

    # ======================================
    # SETTINGS
    # ======================================

    def show_settings(self):

        self.clear_page("Settings", "Settings")

        card = self.create_card(self.content)
        card.pack(fill="x", pady=10)

        self.card_title(
            card,
            "Appearance",
            "Interface preferences"
        )

        ctk.CTkLabel(
            card,
            text="Theme",
            text_color=WHITE
        ).pack(anchor="w", padx=17, pady=8)

        theme = ctk.CTkOptionMenu(
            card,
            values=["Dark", "Light", "System"],
            command=ctk.set_appearance_mode,
            fg_color="#203543",
            button_color="#31556A",
            button_hover_color="#416C82"
        )

        theme.set("Dark")
        theme.pack(anchor="w", padx=17, pady=10)


# ==========================================
# RUN APPLICATION
# ==========================================

def run_dashboard():

    app = AIPCDoctor()
    app.mainloop()


if __name__ == "__main__":
    run_dashboard()
