# 🔬 Lab 4: Comparison of RNN, LSTM, and GRU

## 📌 Objective

To compare the performance of Recurrent Neural Network (RNN), Long Short-Term Memory (LSTM), and Gated Recurrent Unit (GRU) models on sequence data.

---

## 🧠 Introduction

Recurrent Neural Networks (RNN), LSTM, and GRU are deep learning models used for processing sequential data such as time series and text.
RNN is the basic model but suffers from vanishing gradient problems. LSTM and GRU are improved versions that handle long-term dependencies more effectively.

---

## ⚙️ Methodology

* Generated a dummy sequence dataset using NumPy
* Built three models:

  * Simple RNN
  * LSTM
  * GRU
* Trained all models using the same parameters (epochs, optimizer, loss function)
* Compared models based on:

  * Training time
  * Loss (performance)

---

## 💻 Technologies Used

* Python
* TensorFlow / Keras
* NumPy

---

## 📂 Project Structure

```
DL-All Labs/
 └── lab-04/
      ├── lab4.py
      └── README.md
```

---

## 🚀 How to Run

```bash
cd lab-04
python lab4.py
```

---

## 📊 Results

* **RNN** → Fast training but higher loss
* **LSTM** → Best performance with lowest loss
* **GRU** → Balanced performance (good accuracy + faster than LSTM)

---

## 📈 Sample Output

* RNN Loss ≈ 0.10
* LSTM Loss ≈ 0.08
* GRU Loss ≈ 0.08–0.09

---

## 🎯 Conclusion

* RNN struggles with long-term dependencies due to vanishing gradient problem
* LSTM provides the best performance using memory gates
* GRU offers similar performance with less computational cost
* Therefore, LSTM and GRU are preferred for real-world applications

---

## 🎤 Viva Points

* RNN fails due to vanishing gradient problem
* LSTM uses 3 gates (input, forget, output)
* GRU uses 2 gates (update, reset)
* LSTM → best accuracy, GRU → best speed

---

## 👨‍💻 Author

Nitish Sablok
