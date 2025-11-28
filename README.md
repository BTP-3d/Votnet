
---

# 🚀 Votenet — Environment Setup, Training & Evaluation (Linux + Windows)

This guide explains how to set up the Python environment and run Votenet training/evaluation on both **Linux** and **Windows**.

---

# ✅ 1. Create Python Virtual Environment

### **Linux**

```bash
python3 -m venv votenet
source votenet/bin/activate
```

### **Windows (PowerShell)**

```powershell
python -m venv votenet
.\votenet\Scripts\Activate.ps1
```

---

# ✅ 2. Install Dependencies

### **Linux**

```bash
pip install -r requirements.txt
```

### **Windows**

```powershell
pip install -r requirements.txt
```

(Same command; Windows wheels must be available for some packages.)

---

# ✅ 3. Train the Model (Full Dataset)

### **Linux**

```bash
python3 train.py --dataset sunrgbd --log_dir log_sunrgbd --batch_size 4
```

### **Windows**

```powershell
python train.py --dataset sunrgbd --log_dir log_sunrgbd --batch_size 4
```

---

# ✅ 4. Evaluate the Model

### **Linux**

```bash
python3 eval.py \
  --dataset sunrgbd \
  --checkpoint_path log_sunrgbd_100/checkpoint.tar \
  --dump_dir eval_sunrgbd_100 \
  --cluster_sampling seed_fps \
  --use_3d_nms \
  --use_cls_nms \
  --per_class_proposal
```

### **Windows**

(PowerShell — same command but without backslashes)

```powershell
python eval.py `
  --dataset sunrgbd `
  --checkpoint_path log_sunrgbd_100/checkpoint.tar `
  --dump_dir eval_sunrgbd_100 `
  --cluster_sampling seed_fps `
  --use_3d_nms `
  --use_cls_nms `
  --per_class_proposal
```

---

# ✅ 5. Visualize Outputs (Meshlab)

### **Linux**

```bash
meshlab \
  eval_sunrgbd/000000_pc.ply \
  eval_sunrgbd/000000_pred_confident_bbox.ply \
  eval_sunrgbd/000000_gt_bbox.ply
```

### **Windows**

```powershell
meshlab.exe `
  eval_sunrgbd\000000_pc.ply `
  eval_sunrgbd\000000_pred_confident_bbox.ply `
  eval_sunrgbd\000000_gt_bbox.ply
```

---

# 📊 Training on Dataset Subsets

Below are commands for **10%, 25%, 50%, 75%, and 100%** dataset subsets.

---

# 🔟 **10% Subset**

### **Linux**

```bash
TRAIN_LIST_FILE=$(pwd)/sunrgbd/subsets/train_10.txt \
python3 train.py --dataset sunrgbd --log_dir log_sunrgbd_10 --batch_size 4
```

### **Windows**

```powershell
$env:TRAIN_LIST_FILE = "$(Get-Location)\sunrgbd\subsets\train_10.txt"
python train.py --dataset sunrgbd --log_dir log_sunrgbd_10 --batch_size 4
```

### **Evaluation**

**Linux**

```bash
python3 eval.py --dataset sunrgbd --checkpoint_path log_sunrgbd_10/checkpoint.tar --dump_dir eval_sunrgbd_10 --cluster_sampling seed_fps --use_3d_nms --use_cls_nms --per_class_proposal
```

**Windows**

```powershell
python eval.py --dataset sunrgbd --checkpoint_path log_sunrgbd_10/checkpoint.tar --dump_dir eval_sunrgbd_10 --cluster_sampling seed_fps --use_3d_nms --use_cls_nms --per_class_proposal
```

**Visualization (Linux):**

```bash
meshlab eval_sunrgbd_10/000000_pc.ply eval_sunrgbd_10/000000_pred_confident_bbox.ply eval_sunrgbd_10/000000_gt_bbox.ply
```

**Visualization (Windows):**

```powershell
meshlab.exe eval_sunrgbd_10\000000_pc.ply eval_sunrgbd_10\000000_pred_confident_bbox.ply eval_sunrgbd_10\000000_gt_bbox.ply
```

---

# 2️⃣5️⃣ **25% Subset**

### **Linux**

```bash
TRAIN_LIST_FILE=$(pwd)/sunrgbd/subsets/train_25.txt \
python3 train.py --dataset sunrgbd --log_dir log_sunrgbd_25 --batch_size 4
```

### **Windows**

```powershell
$env:TRAIN_LIST_FILE = "$(Get-Location)\sunrgbd\subsets\train_25.txt"
python train.py --dataset sunrgbd --log_dir log_sunrgbd_25 --batch_size 4
```

---

# 5️⃣0️⃣ **50% Subset**

### **Linux**

```bash
TRAIN_LIST_FILE=$(pwd)/sunrgbd/subsets/train_50.txt \
python3 train.py --dataset sunrgbd --log_dir log_sunrgbd_50 --batch_size 4
```

### **Windows**

```powershell
$env:TRAIN_LIST_FILE = "$(Get-Location)\sunrgbd\subsets\train_50.txt"
python train.py --dataset sunrgbd --log_dir log_sunrgbd_50 --batch_size 4
```

---

# 7️⃣5️⃣ **75% Subset**

### **Linux**

```bash
TRAIN_LIST_FILE=$(pwd)/sunrgbd/subsets/train_75.txt \
python3 train.py --dataset sunrgbd --log_dir log_sunrgbd_75 --batch_size 4
```

### **Windows**

```powershell
$env:TRAIN_LIST_FILE = "$(Get-Location)\sunrgbd\subsets\train_75.txt"
python train.py --dataset sunrgbd --log_dir log_sunrgbd_75 --batch_size 4
```

---

# 🔟0️⃣0️⃣ **100% Full Dataset**

### **Linux**

```bash
TRAIN_LIST_FILE=$(pwd)/sunrgbd/subsets/train_100.txt \
python3 train.py --dataset sunrgbd --log_dir log_sunrgbd_100 --batch_size 4
```

### **Windows**

```powershell
$env:TRAIN_LIST_FILE = "$(Get-Location)\sunrgbd\subsets\train_100.txt"
python train.py --dataset sunrgbd --log_dir log_sunrgbd_100 --batch_size 4
```

---