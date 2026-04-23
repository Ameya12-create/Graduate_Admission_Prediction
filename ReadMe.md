# 🎓 Graduate Admission Predictor

A Machine Learning web application that predicts the probability of admission into US graduate schools based on academic and profile parameters. Built using **Python, Scikit-learn, and Streamlit**.

---

## 📌 Project Overview

Applying to graduate schools can be uncertain and confusing. This project aims to simplify that process by providing a predictive system that estimates a student's chances of admission using historical data.

The application takes user inputs such as GRE score, TOEFL score, CGPA, and research experience, and outputs a probability score indicating admission chances.

---

## 🚀 Features

* 🎯 Predicts admission probability (0–100%)
* 📊 Uses multiple input parameters (GRE, TOEFL, CGPA, etc.)
* ⚡ Fast predictions using a pre-trained model
* 🌐 Interactive web interface built with Streamlit
* 📈 Feature importance visualization (optional enhancement)

---

## 🧠 Machine Learning Models Used

* Linear Regression
* Decision Tree Regressor
* Random Forest Regressor (Final Model)

👉 The **Random Forest model** was selected due to its higher accuracy and ability to handle non-linear relationships.

---

## 📊 Dataset Information

* Source: Kaggle Graduate Admission Dataset

* Records: 500+ entries

* Features:

  * GRE Score (out of 340)
  * TOEFL Score (out of 120)
  * University Rating (1–5)
  * SOP Strength (1–5)
  * LOR Strength (1–5)
  * CGPA (out of 10)
  * Research Experience (0 or 1)

* Target:

  * Chance of Admit (0 to 1)

---

## 🛠 Tech Stack

* **Programming Language:** Python
* **Libraries:**

  * pandas
  * numpy
  * scikit-learn
  * matplotlib / seaborn
  * joblib
* **Frontend:** Streamlit

---

## 📂 Project Structure

```
admission_predictor/
│
├── app.py                  # Streamlit web app
├── model.py                # Model training script
├── model.pkl               # Trained ML model
├── Admission_Predict.csv   # Dataset
├── requirements.txt        # Dependencies
├── README.md               # Project documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/graduate-admission-predictor.git
cd graduate-admission-predictor
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate:

* Windows:

```bash
venv\Scripts\activate
```

* Mac/Linux:

```bash
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Train the Model

```bash
python model.py
```

---

### 5️⃣ Run the Application

```bash
streamlit run app.py
```

---

## 📸 Application Workflow

1. User enters academic details
2. Data is passed to trained ML model
3. Model predicts probability
4. Result is displayed with feedback

---

## 📈 Model Performance

* Evaluation Metric: R² Score
* Random Forest achieved highest accuracy (~85–90%)
* CGPA, GRE, and TOEFL are the most influential features

---

## 🔍 Key Insights

* Higher CGPA significantly increases admission chances
* Research experience boosts probability
* GRE and TOEFL scores have strong impact
* University rating also influences results

---

## 🔮 Future Enhancements

* 🌐 Deploy application online (Streamlit Cloud / Heroku)
* 📊 Add advanced visual dashboards
* 🤖 Integrate more advanced models (XGBoost)
* 🔐 Add user login system
* 📱 Make mobile-friendly UI

---

## 🎯 Real-World Applications

* Helps students shortlist universities
* Useful for admission counseling platforms
* Can be extended into a full recommendation system

---

## 🧪 Example Output

Input:

* GRE: 320
* TOEFL: 110
* CGPA: 9.0

Output:
👉 Chance of Admission: **85% (High)**

---

## 🤝 Contribution

Contributions are welcome! Feel free to fork this repository and submit pull requests.

---

## 📜 License

This project is for educational purposes.

---

## 👨‍💻 Author

**Ameya Joshi**
BE Information Technology Student

---

## ⭐ Acknowledgements

* Kaggle for dataset
* Open-source ML libraries
* Streamlit for UI framework

---

## 💬 Contact

For any queries or suggestions, feel free to reach out!

---

⭐ If you like this project, don’t forget to star the repository!
