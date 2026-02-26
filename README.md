# Apriori Algorithm Implementation from Scratch 🛒

This repository contains a pure Python implementation of the **Apriori Algorithm** for Association Rule Learning, built entirely from scratch without relying on machine learning libraries like `mlxtend` or `scikit-learn`. 

## 📌 Project Overview
The goal of this project is to demonstrate a deep mathematical and algorithmic understanding of Market Basket Analysis. The algorithm identifies frequent itemsets in a transactional dataset and generates actionable association rules based on **Support**, **Confidence**, and **Lift** metrics.

## 🚀 Features
* **Custom Candidate Generation:** Implemented efficient candidate generation using Python's `frozenset` and set operations.
* **Dynamic Pruning:** Automatically prunes itemsets that do not meet the `min_support` threshold to optimize memory and performance.
* **Rule Generation:** Calculates mathematical relationships (Support, Confidence, Lift) for generated subsets.
* **Pandas Integration:** Reads real-world transactional data dynamically from a `.csv` file.

## 🛠️ Tech Stack
* **Python 3.x**
* **Pandas** (solely for data ingestion and tabular output formatting)
* **Itertools** (for subset combinations)

## ⚙️ How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/knkrc/Apriori-Algorithm-From-Scratch.git](https://github.com/knkrc/Apriori-Algorithm-From-Scratch.git)