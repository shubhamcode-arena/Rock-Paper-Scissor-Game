✊✋✌️ Rock Paper Scissors Game

A simple command-line Rock, Paper, Scissors game written in Python. Enter your choice, and the computer picks randomly. The result is printed instantly.

✨ Features
Play against the computer in the terminal
Computer makes a random choice (no hidden logic or bias)
Input is case-insensitive and ignores extra spaces (Rock, rock, ROCK all work)
Clear result messages explaining why someone won (e.g. "Paper Covers Rock")
Handles invalid input with an error message

📁 Project Structure
Rock Paper Scissor Game/
├── Rock paper scissor game.py   # Main game script
└── README.md                    # Project documentation

🛠️ Requirements
Python 3.6 or higher
No external libraries needed (uses only the built-in random module)

🚀 Usage
Clone or download this project:
bash
git clone <your-repo-url>
cd "Rock Paper Scissor Game"
Run the game:
bash
python "Rock paper scissor game.py"
Enter your choice when prompted:
Enter Your Choice (Rock, Paper, Scissor): rock
User Choice = rock, Computer Choice = scissor
Rock Smashes Scissor: You Win

📜 Game Rules
Your Choice	Computer Choice	Result
Rock	Rock	Tie
Rock	Paper	Computer wins (Paper covers Rock)
Rock	Scissor	You win (Rock smashes Scissor)
Paper	Paper	Tie
Paper	Rock	You win (Paper covers Rock)
Paper	Scissor	Computer wins (Scissor cuts Paper)
Scissor	Scissor	Tie
Scissor	Rock	Computer wins (Rock smashes Scissor)
Scissor	Paper	You win (Scissor cuts Paper)

🔗 How It Works
Input from user: the player types Rock, Paper, or Scissor
Computer choice: random.choice() picks one item from the list
Print result: the script compares both choices and prints the outcome
python
item_list = ["Rock", "Paper", "Scissor"]
Computer_Choice = random.choice(item_list).strip().lower()

Both choices are converted to lowercase so they can be compared reliably.

📝 Notes
Type Scissor (singular), exactly as shown in the prompt. "Scissors" will not be recognized.
Any other input prints Unexpected Error.
The game runs for one round and then exits. Run the script again to play another round.

🔮 Future Improvements
[ ] Add a loop so the player can play multiple rounds
[ ] Keep a scoreboard (wins, losses, ties)
[ ] Accept "Scissors" as valid input
[ ] Show a friendlier message for invalid input and ask again
[ ] Add a "Play again? (y/n)" option
[ ] Build a GUI version (Tkinter / Pygame)

📄 License
This project is open source and available under the MIT License.

👤 Author
SHUBHAM
