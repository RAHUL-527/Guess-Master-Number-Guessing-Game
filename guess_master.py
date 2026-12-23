import tkinter as tk
from tkinter import messagebox
import sqlite3
import random

class NumberGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Guess Master - The Number Guessing Game")
        self.root.geometry("600x700")
        self.root.configure(bg="#f0f8ff")

        self.player_name = ""
        self.target_number = 0
        self.attempts = 0
        self.max_attempts = 0
        self.score = 0
        self.range_start = 0
        self.range_end = 0
        self.mode = ""

        # Create and connect to the database
        self.conn = sqlite3.connect("game_database.db")
        self.cursor = self.conn.cursor()
        self.create_tables()

        # Create the main frame
        self.main_frame = tk.Frame(self.root, bg="#f0f8ff")
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        self.create_start_screen()

    def create_tables(self):
        """Create the normalized database tables if they don't exist."""
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS Player (
                player_id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_name TEXT NOT NULL
            )
            """
        )

        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS GameMode (
                mode_id INTEGER PRIMARY KEY AUTOINCREMENT,
                mode_name TEXT NOT NULL,
                range_start INTEGER NOT NULL,
                range_end INTEGER NOT NULL,
                max_attempts INTEGER NOT NULL
            )
            """
        )

        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS GameScore (
                score_id INTEGER PRIMARY KEY AUTOINCREMENT,
                player_id INTEGER NOT NULL,
                mode_id INTEGER NOT NULL,
                score INTEGER NOT NULL,
                FOREIGN KEY (player_id) REFERENCES Player(player_id),
                FOREIGN KEY (mode_id) REFERENCES GameMode(mode_id)
            )
            """
        )

        # Preload game modes
        self.cursor.executemany(
            """
            INSERT OR IGNORE INTO GameMode (mode_id, mode_name, range_start, range_end, max_attempts)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (1, "Easy", 1, 50, 10),
                (2, "Medium", 1, 100, 7),
                (3, "Hard", 1, 200, 5),
            ]
        )

        self.conn.commit()

    def create_start_screen(self):
        """Create the start screen to get the player's name."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        tk.Label(self.main_frame, text="Welcome to Guess Master!", font=("Arial", 18, "bold"), bg="#f0f8ff", pady=20).pack()

        tk.Label(self.main_frame, text="Enter your name:", font=("Arial", 14), bg="#f0f8ff").pack(pady=10)
        self.name_entry = tk.Entry(self.main_frame, font=("Arial", 14), width=30)
        self.name_entry.pack(pady=10)
        self.name_entry.bind("<Return>", lambda event: self.start_game())

        tk.Button(self.main_frame, text="Start Game", font=("Arial", 14, "bold"), bg="#87ceeb", fg="white", command=self.start_game).pack(pady=20)

        tk.Button(self.main_frame, text="View Scores", font=("Arial", 14, "bold"), bg="#ffa07a", fg="white", command=self.display_scores).pack(pady=10)

    def start_game(self):
        """Start the game by getting the player's name."""
        self.player_name = self.name_entry.get().strip()
        if not self.player_name:
            messagebox.showerror("Error", "Please enter your name!")
            return

        # Ensure player exists in database
        self.cursor.execute("INSERT OR IGNORE INTO Player (player_name) VALUES (?)", (self.player_name,))
        self.conn.commit()

        self.choose_difficulty()

    def choose_difficulty(self):
        """Create the difficulty selection screen."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        tk.Label(self.main_frame, text=f"Hello {self.player_name}, choose a difficulty level:", font=("Arial", 16, "bold"), bg="#f0f8ff", pady=20).pack()

        tk.Button(self.main_frame, text="Easy", font=("Arial", 14, "bold"), bg="#98fb98", fg="black", command=lambda: self.setup_game(1)).pack(pady=10)
        tk.Button(self.main_frame, text="Medium", font=("Arial", 14, "bold"), bg="#ffa07a", fg="black", command=lambda: self.setup_game(2)).pack(pady=10)
        tk.Button(self.main_frame, text="Hard", font=("Arial", 14, "bold"), bg="#ff6347", fg="black", command=lambda: self.setup_game(3)).pack(pady=10)

    def setup_game(self, mode_id):
        """Set up the game based on the selected difficulty."""
        self.cursor.execute("SELECT range_start, range_end, max_attempts FROM GameMode WHERE mode_id = ?", (mode_id,))
        mode = self.cursor.fetchone()
        if mode:
            self.range_start, self.range_end, self.max_attempts = mode
            self.target_number = random.randint(self.range_start, self.range_end)
            self.mode = mode_id
            self.attempts = 0
            self.score = 0
            self.play_game()

    def play_game(self):
        """Create the game interface."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        tk.Label(self.main_frame, text=f"Guess the number between {self.range_start} and {self.range_end}.", font=("Arial", 16, "bold"), bg="#f0f8ff", pady=20).pack()

        self.guess_entry = tk.Entry(self.main_frame, font=("Arial", 14), width=30)
        self.guess_entry.pack(pady=10)
        self.guess_entry.bind("<Return>", lambda event: self.check_guess())

        tk.Button(self.main_frame, text="Submit Guess", font=("Arial", 14, "bold"), bg="#87ceeb", fg="white", command=self.check_guess).pack(pady=10)
        self.feedback_label = tk.Label(self.main_frame, text="", font=("Arial", 14), bg="#f0f8ff", fg="blue")
        self.feedback_label.pack(pady=10)

    def check_guess(self):
        """Check the player's guess."""
        try:
            guess = int(self.guess_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number!")
            return

        self.attempts += 1

        if guess < self.target_number:
            self.feedback_label.config(text="Too low!")
        elif guess > self.target_number:
            self.feedback_label.config(text="Too high!")
        else:
            self.score = (self.max_attempts - self.attempts + 1) * 10
            messagebox.showinfo("Congratulations!", f"You guessed it in {self.attempts} attempts! Your score: {self.score}")
            self.save_score()
            self.play_again()
            return

        if self.attempts == self.max_attempts:
            messagebox.showinfo("Game Over", f"You've used all attempts! The correct number was {self.target_number}.")
            self.play_again()

    def save_score(self):
        """Save the player's score to the database."""
        self.cursor.execute("SELECT player_id FROM Player WHERE player_name = ?", (self.player_name,))
        player_id = self.cursor.fetchone()[0]
        self.cursor.execute("INSERT INTO GameScore (player_id, mode_id, score) VALUES (?, ?, ?)", (player_id, self.mode, self.score))
        self.conn.commit()

    def play_again(self):
        """Ask the player if they want to play again."""
        if messagebox.askyesno("Play Again?", "Do you want to play another round?"):
            self.choose_difficulty()
        else:
            messagebox.showinfo("Thank You", f"Thanks for playing, {self.player_name}! Your final score is: {self.score}")
            self.create_start_screen()

    def display_scores(self):
        """Display the high scores."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        tk.Label(self.main_frame, text="High Scores", font=("Arial", 18, "bold"), bg="#f0f8ff", pady=20).grid(row=0, column=0, columnspan=3, pady=10)

        tk.Label(self.main_frame, text="Player Name", font=("Arial", 14, "bold"), bg="#f0f8ff").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        tk.Label(self.main_frame, text="Mode", font=("Arial", 14, "bold"), bg="#f0f8ff").grid(row=1, column=1, padx=10, pady=5, sticky="w")
        tk.Label(self.main_frame, text="Score", font=("Arial", 14, "bold"), bg="#f0f8ff").grid(row=1, column=2, padx=10, pady=5, sticky="w")

        self.cursor.execute(
            """
            SELECT Player.player_name, GameMode.mode_name, GameScore.score
            FROM GameScore
            INNER JOIN Player ON GameScore.player_id = Player.player_id
            INNER JOIN GameMode ON GameScore.mode_id = GameMode.mode_id
            ORDER BY GameScore.score DESC
            """
        )
        scores = self.cursor.fetchall()

        for index, score in enumerate(scores):
            tk.Label(self.main_frame, text=score[0], font=("Arial", 12), bg="#f0f8ff").grid(row=index + 2, column=0, padx=10, pady=5, sticky="w")
            tk.Label(self.main_frame, text=score[1], font=("Arial", 12), bg="#f0f8ff").grid(row=index + 2, column=1, padx=10, pady=5, sticky="w")
            tk.Label(self.main_frame, text=score[2], font=("Arial", 12), bg="#f0f8ff").grid(row=index + 2, column=2, padx=10, pady=5, sticky="w")

        tk.Button(self.main_frame, text="Back to Main Menu", font=("Arial", 14, "bold"), bg="#87ceeb", fg="white", command=self.create_start_screen).grid(row=len(scores) + 2, column=0, columnspan=3, pady=20)

# Run the game
if __name__ == "__main__":
    root = tk.Tk()
    game = NumberGuessingGame(root)
    root.mainloop()
