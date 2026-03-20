import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

# Load dataset
data = pd.read_csv("../data/college_data.csv")

# Features (input)
X = data[['math score', 'physics score', 'chemistry score', 'final_cutoff']]

# Function to assign college (target)
def assign_college(cutoff):
    if cutoff > 190:
        return "Anna University"
    elif cutoff > 180:
        return "PSG College"
    elif cutoff > 170:
        return "CIT"
    elif cutoff > 160:
        return "Kumaraguru College"
    elif cutoff > 150:
        return "Sri Krishna College"
    elif cutoff > 140:
        return "Bannari Amman Institute"
    elif cutoff > 130:
        return "Sona College"
    else:
        return "Local College"

# Create target column
data['college'] = data['final_cutoff'].apply(assign_college)

y = data['college']

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Save model
pickle.dump(model, open("model.pkl", "wb"))

print("✅ Model trained and saved successfully!")