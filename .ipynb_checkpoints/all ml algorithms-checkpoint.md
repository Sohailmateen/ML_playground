# Scikit-Learn Machine Learning Algorithm Classes: A Comprehensive Guide

While Scikit-Learn contains over 100 estimator classes, running every single one on a single dataset is impractical due to differing input requirements, assumptions, and computational costs. Instead, it is best to understand the algorithms by category.

---

## 🧠 1. Supervised Learning — Classification
*Used when your target variable is categorical.*

### Linear Models
* `LogisticRegression`
* `RidgeClassifier`
* `SGDClassifier`

### Support Vector Machines (SVM)
* `SVC`
* `LinearSVC`

### Neighbors
* `KNeighborsClassifier`
* `RadiusNeighborsClassifier`

### Tree-based Models
* `DecisionTreeClassifier`
* `ExtraTreeClassifier`

### Ensemble Methods
* `RandomForestClassifier`
* `ExtraTreesClassifier`
* `GradientBoostingClassifier`
* `HistGradientBoostingClassifier`
* `AdaBoostClassifier`
* `BaggingClassifier`
* `VotingClassifier`
* `StackingClassifier`

### Probabilistic (Naive Bayes)
* `GaussianNB`
* `MultinomialNB`
* `BernoulliNB`

### Neural Networks
* `MLPClassifier`

---

## 📈 2. Supervised Learning — Regression
*Used when your target variable is continuous.*

### Linear Models
* `LinearRegression`
* `Ridge`
* `Lasso`
* `ElasticNet`
* `SGDRegressor`

### Support Vector Regression
* `SVR`
* `LinearSVR`

### Neighbors
* `KNeighborsRegressor`

### Tree-based Models
* `DecisionTreeRegressor`

### Ensemble Methods
* `RandomForestRegressor`
* `ExtraTreesRegressor`
* `GradientBoostingRegressor`
* `HistGradientBoostingRegressor`
* `AdaBoostRegressor`
* `BaggingRegressor`
* `VotingRegressor`
* `StackingRegressor`

### Neural Networks
* `MLPRegressor`

---

## 🔍 3. Unsupervised Learning
*Used when there are no ground-truth labels.*

### Clustering
* `KMeans`
* `MiniBatchKMeans`
* `DBSCAN`
* `OPTICS`
* `MeanShift`
* `AgglomerativeClustering`
* `Birch`

### Dimensionality Reduction
* `PCA`
* `KernelPCA`
* `TruncatedSVD`
* `FastICA`
* `NMF`

### Manifold Learning
* `TSNE`
* `Isomap`
* `LocallyLinearEmbedding`

---

## ⚠️ 4. Anomaly Detection
* `IsolationForest`
* `OneClassSVM`
* `EllipticEnvelope`
* `LocalOutlierFactor`

---

## 🧮 5. Model Selection / Meta
* `GridSearchCV`
* `RandomizedSearchCV`
* `cross_val_score`

---

## 🔧 6. Preprocessing
*Essential tools to prepare data before modeling.*
* `StandardScaler`
* `MinMaxScaler`
* `OneHotEncoder`
* `LabelEncoder`
* `PolynomialFeatures`

---

## 🚫 Why you shouldn't "use all algorithms" at once
1.  **Incompatibility:** Some require classification labels, others regression.
2.  **Dataset Size:** Some models break on small datasets; others are too slow for large ones.
3.  **Data Sensitivity:** Many models require specific scaling (e.g., `StandardScaler`) to function.
4.  **Tuning:** Most models produce poor results without hyperparameter tuning.

---

## ✅ Recommended Approach: Benchmark Pipeline
Instead of running everything, test a representative sample using a pipeline:

```python
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.datasets import load_iris

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

# Load dataset
X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Define representative models
models = {
    "Logistic Regression": LogisticRegression(max_iter=200),
    "Random Forest": RandomForestClassifier(),
    "SVM": SVC()
}

# Iterate and evaluate
for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    print(f"{name} Accuracy: {accuracy_score(y_test, preds):.4f}")