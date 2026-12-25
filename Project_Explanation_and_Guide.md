# شرح مشروع مقارنة Linear Regression و Logistic Regression
## + التطبيق العملي على Logistic Regression

**المقرر:** Introduction to Artificial Intelligence and Machine Learning  
**المحاضر:** Eng. Yazed Elkholy  

---

## 1. نظرة عامة

المشروع بيتكون من 3 أجزاء:

1. **Presentation** → مقارنة نظرية بين Linear و Logistic Regression
2. **Dataset Selection** → اختيار Dataset حقيقي مناسب لـ Binary Classification
3. **Practical Implementation** → بناء موديل Logistic Regression باستخدام Python + Scikit-learn

---

## 2. الـ Dataset

- **الاسم:** Cancer Patients Dataset
- **عدد الصفوف:** 100 مريض
- **الـ Target (Binary):**
  - `1` = Deceased
  - `0` = Not Deceased (Remission أو Under Treatment)

**ملاحظة مهمة:** استبعدنا عمود `Survival_Months` عشان ما يحصلش Data Leakage.

---

## 3. الـ Workflow المطلوب (وتم تنفيذه)

| الخطوة | المهمة | تم؟ |
|--------|--------|-----|
| 1 | Import libraries | ✅ |
| 2 | Load the dataset | ✅ |
| 3 | Explore the data | ✅ (مع Visualizations) |
| 4 | Select features and target | ✅ |
| 5 | Split the data | ✅ (stratify) |
| 6 | Scale the features | ✅ (داخل Pipeline) |
| 7 | Create and train the model | ✅ |
| 8 | Make predictions | ✅ + Evaluation كامل |

---

## 4. الملفات الموجودة في المشروع

| الملف | الوصف |
|-------|-------|
| `Logistic_Regression_Cancer_Project.ipynb` | النوتبوك الكامل (جاهز لـ Colab) |
| `logistic_regression_cancer.py` | السكريبت Python |
| `cancer_dataset.csv` | الداتا الأصلية |
| `Presentation_Linear_vs_Logistic.pptx` | البريزنتيشن |
| `README.md` | شرح المشروع بالإنجليزي |
| `requirements.txt` | المكتبات المطلوبة |
| `Project_Explanation_and_Guide.md` | الملف ده (شرح بالعربي) |

---

## 5. إزاي تشغل النوتبوك على Google Colab

1. ارفع الملفين:
   - `Logistic_Regression_Cancer_Project.ipynb`
   - `cancer_dataset.csv`
2. افتح النوتبوك
3. شغّل الخلايا بالترتيب أو `Runtime → Run all`

---

## 6. تحسينات اتعملت على الموديل

- استخدام **Pipeline** (أفضل ممارسة)
- **OneHotEncoder** للفئات الاسمية بدل LabelEncoder
- **class_weight='balanced'** عشان نتعامل مع الـ Class Imbalance
- استبعاد `Survival_Months` لتجنب الـ Leakage
- عرض **Feature Coefficients** عشان نفهم تأثير كل خاصية

---

## 7. نصائح مهمة للعرض والمناقشة

- كل عضو في الفريق لازم يفهم الكود والبريزنتيشن.
- ركز على:
  - ليه عملنا Binary Target بالطريقة دي
  - ليه استبعدنا Survival_Months
  - معنى الـ Confusion Matrix و الـ AUC
  - معنى الـ Coefficients
- الداتا صغيرة (100 عينة) → النتائج ممكن تتغير، وده نقطة نقاش قوية.

---

## 8. الفرق الأساسي (باختصار)

| النقطة | Linear Regression | Logistic Regression |
|--------|-------------------|---------------------|
| نوع المشكلة | Regression | Classification |
| الـ Output | أي رقم | احتمالية من 0 لـ 1 |
| الدالة | خط مستقيم | Sigmoid |
| الاستخدام | توقع سعر، درجة... | مرض/لا، موافقة/رفض... |

---

**تم إعداد المشروع بالكامل حسب الـ Guidelines.**  
بالتوفيق!
