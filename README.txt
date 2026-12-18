# ML Lab Explorer — Final Machine Learning Lab Project

## What's included
- Decision Tree, Naive Bayes, KNN and SVM classifiers
- K-Means clustering
- Q-learning Reinforcement Learning grid game
- FastAPI backend
- HTML, CSS and JavaScript frontend
- Trained model files

## Run on Windows

1. Install Python 3.10 or newer from https://www.python.org/downloads/
2. Extract this ZIP file.
3. Open the extracted `ML_Final_Lab_Project` folder.
4. Click the folder address bar, type `cmd`, and press Enter.
5. Create a virtual environment (recommended):

   `python -m venv venv`

6. Activate it:

   `venv\\Scripts\\activate`

7. Install packages:

   `pip install -r requirements.txt`

8. Start the FastAPI server:

   `python -m uvicorn app:app --reload`

9. Open this address in your browser:

   http://127.0.0.1:8000

10. To view the API documentation:

    http://127.0.0.1:8000/docs

Keep the terminal window open while using the website. Press Ctrl+C in the terminal to stop the server.

## Dataset
The project uses the built-in Iris dataset from Scikit-learn. Four features are used to predict one of three flower classes. K-Means groups the measurements into three clusters.

## Reinforcement Learning
The Q-learning agent is trained in a 4x4 grid. It receives a positive reward for reaching the goal and a small negative reward for each move.

## Important
Google Colab creates the project files, but the FastAPI server is intended to run locally on your laptop after you download and extract this project.
