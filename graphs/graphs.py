import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

# =========================================================
# 📂 Setup
# =========================================================
os.makedirs("results/plots", exist_ok=True)
sns.set(style="whitegrid", context="talk", palette="viridis")

# =========================================================
# 📊 Data
# =========================================================
data = {
    "dataset_size": [10, 25, 50, 75, 100],
    "mAP": [0.148953, 0.279091, 0.364984, 0.429171, 0.410193],
    "AR": [0.626188, 0.718536, 0.783973, 0.806751, 0.782971],
    "obj_acc": [0.876507, 0.834268, 0.859747, 0.910139, 0.908886],
    "mean_loss": [12.643607, 10.591804, 9.350423, 8.766612, 8.859695],
    "box_loss": [0.566856, 0.462360, 0.395042, 0.360105, 0.363996],
    "objectness_loss": [0.086420, 0.097392, 0.086983, 0.087774, 0.096900],
}

classes = ["bed", "table", "sofa", "chair", "toilet", "desk", "dresser", "night_stand", "bookshelf", "bathtub"]

ap_data = {
    "bed": [0.571079, 0.657337, 0.707316, 0.751964, 0.710618],
    "table": [0.193087, 0.286508, 0.386509, 0.411242, 0.416771],
    "sofa": [0.164006, 0.396619, 0.419380, 0.489491, 0.470332],
    "chair": [0.373542, 0.526304, 0.635732, 0.681251, 0.650862],
    "toilet": [0.131569, 0.514618, 0.715048, 0.784826, 0.822332],
    "desk": [0.039057, 0.066553, 0.103835, 0.147438, 0.156302],
    "dresser": [0.001252, 0.014023, 0.048365, 0.089638, 0.078069],
    "night_stand": [0.006263, 0.153880, 0.158762, 0.336824, 0.204791],
    "bookshelf": [0.002712, 0.011409, 0.045276, 0.053436, 0.043945],
    "bathtub": [0.006961, 0.163657, 0.429616, 0.545603, 0.547906],
}

recall_data = {
    "bed": [0.780583, 0.864078, 0.904854, 0.920388, 0.918447],
    "table": [0.651193, 0.739779, 0.798126, 0.813884, 0.823680],
    "sofa": [0.653907, 0.803828, 0.845295, 0.853270, 0.874003],
    "chair": [0.806809, 0.831170, 0.851138, 0.859724, 0.817891],
    "toilet": [0.793103, 0.903448, 0.958621, 0.965517, 0.958621],
    "desk": [0.653029, 0.701382, 0.764081, 0.770988, 0.760893],
    "dresser": [0.477064, 0.623853, 0.678899, 0.706422, 0.642202],
    "night_stand": [0.572549, 0.686275, 0.749020, 0.835294, 0.717647],
    "bookshelf": [0.404255, 0.439716, 0.514184, 0.546099, 0.500000],
    "bathtub": [0.469388, 0.591837, 0.775510, 0.795918, 0.816327],
}

# =========================================================
# 📑 DataFrames
# =========================================================
df = pd.DataFrame(data)
df_ap = pd.DataFrame(ap_data)
df_ap["dataset_size"] = data["dataset_size"]
df_recall = pd.DataFrame(recall_data)
df_recall["dataset_size"] = data["dataset_size"]

# =========================================================
# 🖼 Plot Functions
# =========================================================
def save_plot(fig, name):
    path = f"results/plots/{name}.png"
    fig.savefig(path, dpi=300, bbox_inches="tight")
    print(f"✅ Saved: {path}")

# =========================================================
# 1️⃣ mAP and AR Trend
# =========================================================
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(df["dataset_size"], df["mAP"], marker='o', label="mAP (Precision)")
ax.plot(df["dataset_size"], df["AR"], marker='s', label="AR (Recall)")
ax.set_title("mAP and AR vs Dataset Size")
ax.set_xlabel("Dataset Size (%)")
ax.set_ylabel("Score")
ax.legend()
save_plot(fig, "map_ar_vs_dataset")
plt.close()

# =========================================================
# 2️⃣ Per-Class AP Trends
# =========================================================
fig, ax = plt.subplots(figsize=(12, 8))
for c in classes:
    ax.plot(df_ap["dataset_size"], df_ap[c], marker='o', label=c)
ax.set_title("Per-Class Average Precision vs Dataset Size")
ax.set_xlabel("Dataset Size (%)")
ax.set_ylabel("Average Precision")
ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
save_plot(fig, "per_class_ap_vs_dataset")
plt.close()

# =========================================================
# 3️⃣ Per-Class Recall Trends
# =========================================================
fig, ax = plt.subplots(figsize=(12, 8))
for c in classes:
    ax.plot(df_recall["dataset_size"], df_recall[c], marker='s', label=c)
ax.set_title("Per-Class Recall vs Dataset Size")
ax.set_xlabel("Dataset Size (%)")
ax.set_ylabel("Recall")
ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
save_plot(fig, "per_class_recall_vs_dataset")
plt.close()

# =========================================================
# 4️⃣ Loss Trends
# =========================================================
fig, ax = plt.subplots(figsize=(10, 6))
for col in ["mean_loss", "box_loss", "objectness_loss"]:
    ax.plot(df["dataset_size"], df[col], marker='o', label=col)
ax.set_title("Loss Components vs Dataset Size")
ax.set_xlabel("Dataset Size (%)")
ax.set_ylabel("Loss Value")
ax.legend()
save_plot(fig, "loss_vs_dataset")
plt.close()

# =========================================================
# 5️⃣ Objectness Accuracy
# =========================================================
fig, ax = plt.subplots(figsize=(8, 6))
ax.plot(df["dataset_size"], df["obj_acc"], marker='o', color='green')
ax.set_title("Objectness Accuracy vs Dataset Size")
ax.set_xlabel("Dataset Size (%)")
ax.set_ylabel("Objectness Accuracy")
save_plot(fig, "objectness_accuracy_vs_dataset")
plt.close()

# =========================================================
# 6️⃣ Correlation Heatmap
# =========================================================
fig, ax = plt.subplots(figsize=(8, 6))
corr = df.drop(columns="dataset_size").corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", ax=ax)
ax.set_title("Correlation between Metrics")
save_plot(fig, "correlation_heatmap")
plt.close()

print("\n🎉 All plots saved successfully in 'results/plots/' folder.")
