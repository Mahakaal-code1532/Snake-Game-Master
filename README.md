
# 🐍 Snake Game with AI & Manual Mode  

## 📌 Overview  
This project implements the **classic Snake game** in Python using **Pygame**, with two modes:  
- 🤖 **AI Mode** → Snake is controlled by a Deep Q-Learning Agent (DQN).  
- 🎮 **Manual Mode** → You control the snake with arrow keys.  

It also includes:  
✅ Pause/Resume (`P`)  
✅ Restart (`R`)  
✅ High Score saving (`highscore.txt`)  
✅ Menu system (choose AI or Manual mode at launch)  

---

## 🎯 Features  
- **AI Mode**: Reinforcement learning with Deep Q-Network (DQN).  
- **Manual Mode**: Play with arrow keys.  
- **Pause & Resume**: Press `P` to pause/resume.  
- **Restart**: Press `R` to restart instantly.  
- **High Score**: Stored persistently in `highscore.txt`.  
- **Menu System**: Pick AI or Manual mode before starting.  
- **Real-Time Training Plot**: In AI mode, matplotlib shows score trends.  

---

## 🛠 Installation  

### 1. Clone the Repo  
```bash
git clone <your-repo-url>
cd Snake-Game
```

### 2. Create Virtual Environment (Windows example)  
```bash
py -3.11 -m venv venv
venv\Scripts\activate
```

(Linux/Mac: `python3.11 -m venv venv && source venv/bin/activate`)  

### 3. Install Requirements  
```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Game  

Launch the menu:  
```bash
python main.py
```

- Press **1** → AI Mode (snake plays itself).  
- Press **2** → Manual Mode (you play with arrow keys).  
- Press **Q** or **ESC** → Quit.  

---

## 🎮 Controls  

### Manual Mode  
- ⬅️➡️⬆️⬇️ → Move Snake  
- **P** → Pause / Resume  
- **R** → Restart game  
- **ESC** → Quit  

### AI Mode  
- Runs automatically  
- Same pause/restart controls apply  

---

## 📊 AI Training Details  
- **State Space**: 11 features (danger, direction, food location)  
- **Actions**: [Straight, Left, Right]  
- **Rewards**:  
  - +10 for eating food  
  - -10 for dying  
  - 0 otherwise  
- **Model**: Simple feedforward neural network (`Linear_QNet`)  
- **Training**: Deep Q-Learning (`QTrainer`)  

---

## 📂 Project Structure  
```
Snake-Game/
├── agent.py          # AI agent and training loop
├── game.py           # Snake game logic (AI mode)
├── manual_game.py    # Snake game logic (manual mode)
├── model.py          # Neural network + trainer
├── helper.py         # Plotting function
├── score_manager.py  # High score persistence
├── main.py           # Menu system (AI / Manual mode)
├── requirements.txt  # Dependencies
└── README.md         # Documentation
```

---

## 📦 Dependencies  
- Python 3.10+ (tested with 3.11.9 ✅)  
- pygame  
- numpy  
- torch  
- matplotlib  

Install with:  
```bash
pip install -r requirements.txt
```

---

## 🚀 Future Enhancements  
- Difficulty levels (speed scaling)  
- Obstacles on the map  
- More advanced AI algorithms (Double DQN, PPO, etc.)  
- Multiplayer mode  
