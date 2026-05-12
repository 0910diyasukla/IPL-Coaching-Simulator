🏏 APL Cricket Strategy Simulator
A high-fidelity, real-time Cricket Coaching Simulator built for the Agent Premier League (APL). This application allows fans to step into the shoes of a captain, making critical decisions on field placements and bowling changes during live IPL match scenarios.  

🌟 Key Features

Real-Time Decision Engine: Choose between Fast, Spin, or Medium pace bowling and Attacking, Defensive, or Spread field placements based on the current match situation.  


Tactical Merit Scoring: A custom algorithm calculates a "Merit Score" (0-100) by comparing your choices against pitch conditions, match phase (Powerplay, Middle, or Death), and historical data.  


Live Admin Panel: Built-in "Admin Overrides" allow you to sync the simulator with real-time match data, including current scores, overs, and actual captain moves.  


Dynamic UI/UX: Features a sleek, "Cyberpunk-inspired" dark theme with interactive Plotly gauges and live "Tactical Merit" history charts.  


Competitive Leaderboard: Compare your "Cricket IQ" against the top minds in the APL community.  

🛠️ Tech Stack

Frontend/App Framework: Streamlit   


Data Visualization: Plotly   


Data Handling: Pandas   


Styling: Custom CSS with Google Fonts (Orbitron, Rajdhani)   

🚀 Getting Started
1. Prerequisites
Ensure you have Python 3.9+ installed on your system.

2. Installation
Clone the repository and install the required dependencies:

Bash
git clone https:/0910diyasukla/github.com//apl-cricket-simulator.git
cd apl-cricket-simulator
pip install -r requirements.txt
3. Run the Application
Start the Streamlit server locally:

Bash
streamlit run app.py
🎮 How to Play

Analyze the Situation: Check the current score, the pitch condition (e.g., Spin Friendly, Damp/Green), and the match phase.  


Make Your Move: Select your bowling type and field setup.  


Submit: Hit "Submit Decision" to see how your tactical merit compares to the "Actual Captain's Move".  


Review Insights: Read the Strategy Insight box to understand the statistical reasoning behind your score.
