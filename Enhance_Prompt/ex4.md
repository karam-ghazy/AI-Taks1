# Two Sum Algorithm Optimization — Python

## 1. Introduction

تهدف خوارزمية Two Sum إلى إيجاد فهرسي عنصرين داخل قائمة من الأعداد، بحيث يكون مجموع قيمتيهما مساوياً لقيمة مستهدفة `target`.

### Example

```python
nums = [2, 7, 11, 15]
target = 9
```

Expected Output:

```python
[0, 1]
```

لأن:

```python
nums[0] + nums[1] = 2 + 7 = 9
```

إذا لم يوجد عنصران يحققان الشرط، تعيد الدالة `None`.

---

## 2. Original Implementation

الكود الأصلي يعتمد على حلقتين متداخلتين للبحث عن جميع الأزواج الممكنة.

```python
def two_sum(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]

    return None
```

### How does it work?

1. الحلقة الخارجية تختار العنصر الأول.
2. الحلقة الداخلية تفحص العناصر التي تأتي بعده.
3. يتم جمع العنصرين ومقارنة الناتج مع `target`.
4. عند العثور على زوج مناسب، يتم إرجاع الفهرسين.
5. إذا انتهى البحث دون العثور على حل، يتم إرجاع `None`.

### Problem with the original implementation

المشكلة الأساسية هي استخدام Nested Loops.

لكل عنصر في القائمة، يتم البحث عن عنصر آخر من خلال المرور على بقية العناصر.

هذا يؤدي إلى زيادة عدد العمليات بشكل تربيعي مع زيادة حجم البيانات.

---

## 3. Complexity Analysis of Original Code

### Time Complexity: O(N²)

الحلقة الخارجية تنفذ N مرة تقريباً.

الحلقة الداخلية تنفذ عدداً متناقصاً من العمليات:

- في الدورة الأولى: N - 1
- في الدورة الثانية: N - 2
- في الدورة الثالثة: N - 3
- وهكذا.

إجمالي المقارنات في أسوأ حالة:

\[
T(N) = (N-1)+(N-2)+...+1
\]

وباستخدام مجموع المتتالية الحسابية:

\[
T(N) = \frac{N(N-1)}{2}
\]

بعد حذف الثوابت والحدود الأقل تأثيراً:

\[
\boxed{O(N^2)}
\]

مثلاً، عندما يكون لدينا 1000 عنصر، يمكن أن يصل عدد المقارنات إلى:

\[
\frac{1000 \times 999}{2} = 499500
\]

### Space Complexity: O(1)

الحل الأصلي لا يستخدم أي هيكل بيانات إضافي يعتمد حجمه على حجم القائمة.

يستخدم فقط متغيري الفهرس `i` و `j`.

لذلك:

\[
\boxed{O(1)}
\]

---

## 4. Optimization Strategy — Hash Map

لتحسين الأداء، سنستخدم Python Dictionary باعتباره Hash Map.

الفكرة هي تخزين الأرقام التي تمت معالجتها مع فهارسها، بدلاً من إعادة البحث عنها باستخدام حلقة داخلية.

### Complement Concept

الرقم المكمل هو الرقم الذي نحتاج إليه حتى يصبح مجموع الرقم الحالي معه مساوياً للقيمة المستهدفة.

المعادلة:

\[
Complement = Target - CurrentNumber
\]

مثال:

```python
target = 9
current_number = 7

complement = target - current_number

# complement = 2
```

بدلاً من البحث عن جميع العناصر الأخرى، نبحث مباشرة عن الرقم المكمل داخل Dictionary.

إذا وجدناه، نكون قد وجدنا الحل.

### Dictionary Structure

سنستخدم القاموس بالشكل التالي:

```python
seen = {
    number: index
}
```

مثلاً:

```python
seen = {
    2: 0,
    7: 1
}
```

- Key: قيمة الرقم.
- Value: فهرس الرقم داخل القائمة.

البحث عن مفتاح داخل Dictionary يستغرق O(1) بالمتوسط.

---

## 5. Optimized Implementation

```python
def two_sum(nums, target):
    seen = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in seen:
            return [seen[complement], i]

        seen[num] = i

    return None


print(two_sum([2, 7, 11, 15], 9))
# Output: [0, 1]
```

---

## 6. Code Explanation

### Step 1 — Initialize Dictionary

```python
seen = {}
```

إنشاء قاموس فارغ لتخزين الأرقام التي تمت معالجتها مع فهارسها.

### Step 2 — Iterate Through the List

```python
for i, num in enumerate(nums):
```

استخدام `enumerate()` للحصول على:

- `i`: فهرس العنصر.
- `num`: قيمة العنصر.

بهذه الطريقة نمر على القائمة مرة واحدة فقط.

### Step 3 — Calculate Complement

```python
complement = target - num
```

حساب الرقم الذي نحتاج إليه للوصول إلى القيمة المستهدفة.

### Step 4 — Search for Complement

```python
if complement in seen:
    return [seen[complement], i]
```

البحث عن الرقم المكمل داخل Dictionary.

إذا كان موجوداً:

- `seen[complement]` يعيد فهرس الرقم السابق.
- `i` يمثل فهرس الرقم الحالي.

نعيد الفهرسين مباشرة.

### Step 5 — Store Current Number

```python
seen[num] = i
```

إذا لم نجد الرقم المكمل، نخزن الرقم الحالي وفهرسه حتى نتمكن من استخدامه في الدورات القادمة.

### Step 6 — Return None

```python
return None
```

إذا انتهى المرور على القائمة دون إيجاد زوج مناسب، نعيد `None`.

---

## 7. Step-by-Step Execution

لدينا:

```python
nums = [2, 7, 11, 15]
target = 9
```

| Iteration | Index | Current Number | Complement | Dictionary State |
|---|---:|---:|---:|---|
| 1 | 0 | 2 | 7 | `{2: 0}` |
| 2 | 1 | 7 | 2 | Found! |

### First Iteration

```python
num = 2
complement = 9 - 2

# complement = 7
```

الرقم 7 غير موجود في القاموس.

لذلك نخزن الرقم الحالي:

```python
seen = {
    2: 0
}
```

### Second Iteration

```python
num = 7
complement = 9 - 7

# complement = 2
```

الرقم 2 موجود في القاموس.

إذن:

```python
return [0, 1]
```

تنتهي الخوارزمية مباشرة دون الحاجة إلى فحص بقية العناصر.

---

## 8. Why Can't We Use the Same Element Twice?

ترتيب العمليات داخل الحلقة مهم جداً.

نحن نبحث عن الرقم المكمل أولاً، وبعد ذلك نخزن الرقم الحالي.

```python
if complement in seen:
    return [seen[complement], i]

seen[num] = i
```

هذا يضمن أن الرقم الحالي لا يستطيع مطابقة نفسه داخل الدورة ذاتها.

### Example 1: Single Element

```python
two_sum([3], 6)
```

النتيجة:

```python
None
```

لأننا لا نسمح باستخدام العنصر نفسه مرتين.

### Example 2: Duplicate Elements

```python
two_sum([3, 3], 6)
```

النتيجة:

```python
[0, 1]
```

لأن العنصر الأول تم تخزينه، ثم وجد العنصر الثاني الرقم المكمل في القاموس.

---

## 9. Edge Cases Testing

```python
# Normal case
assert two_sum([2, 7, 11, 15], 9) == [0, 1]

# Empty list
assert two_sum([], 9) is None

# No solution
assert two_sum([1, 2, 3], 10) is None

# Negative numbers
assert two_sum([-3, 4, 7, -1], 3) == [0, 2]

# Duplicate numbers
assert two_sum([3, 3], 6) == [0, 1]

# Single element: cannot reuse the same element
assert two_sum([3], 6) is None

# Zero values
assert two_sum([0, 4, 3, 0], 0) == [0, 3]

# Different positions
assert two_sum([10, 5, 2, 8], 7) == [1, 2]

# Negative target
assert two_sum([-5, -2, 3, 8], -7) == [0, 1]

# Single element without a valid pair
assert two_sum([5], 5) is None

print("All tests passed!")
```

---

## 10. Optimized Algorithm Complexity Analysis

### A. Time Complexity

التعقيد الزمني للحل المحسّن هو:

\[
\boxed{O(N)}
\]

بالـ Average Case.

لفهم السبب، نحلل العمليات داخل الحلقة.

| Operation | Complexity |
|---|---|
| enumerate(nums) iteration | O(1) per element |
| Calculate complement | O(1) |
| Dictionary lookup | O(1) average |
| Dictionary insertion | O(1) average |

عدد دورات الحلقة يساوي N في أسوأ حالة.

وفي كل دورة ننفذ عدداً ثابتاً من العمليات ذات التعقيد O(1) بالمتوسط.

إذن:

\[
T(N) = N \times O(1)
\]

وبالتالي:

\[
\boxed{T(N) = O(N)}
\]

#### Best Case: O(1)

إذا كان الحل موجوداً عند أول عنصرين.

مثال:

```python
two_sum([2, 7, 11, 15], 9)
```

نحتاج إلى دورتين فقط.

#### Average Case: O(N)

إذا كان الحل موجوداً في موقع متوسط من القائمة، أو احتجنا إلى فحص نسبة كبيرة من العناصر.

#### Worst Case: O(N)

إذا لم يوجد أي زوج يحقق الشرط، فسنمر على جميع العناصر.

**ملاحظة مهمة:**

عمليات Dictionary مثل البحث والإضافة تعقيدها O(1) بالمتوسط، لكنها قد تصل نظرياً إلى O(N) في أسوأ حالة بسبب تصادمات Hash.

لذلك وصف الخوارزمية بأنها O(N) ينطبق على متوسط الأداء المتوقع، وليس ضماناً مطلقاً لأسوأ حالة نظرية.

### B. Space Complexity

التعقيد المكاني للحل المحسّن:

\[
\boxed{O(N)}
\]

السبب هو استخدام Dictionary لتخزين الأرقام التي تمت معالجتها.

في أسوأ حالة، قد لا يوجد أي زوج مناسب، وبالتالي نخزن جميع عناصر القائمة.

مثال:

```python
nums = [1, 2, 3, 4, 5]
target = 100
```

بعد انتهاء التنفيذ:

```python
seen = {
    1: 0,
    2: 1,
    3: 2,
    4: 3,
    5: 4
}
```

إذا كان عدد العناصر N، فقد يحتوي القاموس على N عناصر.

إذن:

\[
S(N) = O(N)
\]

---

## 11. Before vs After Comparison

| Metric | Original Algorithm | Optimized Algorithm |
|---|---|---|
| Time Complexity | O(N²) | O(N) Average |
| Space Complexity | O(1) | O(N) |
| Iteration | Nested Loops | Single Pass |
| Search Mechanism | Linear Search | Hash Map Lookup |
| Data Structure | None | Dictionary |
| Complement Search | Repeated comparisons | Direct lookup |
| Large Input Performance | Less Efficient | More Efficient |

### Complexity Comparison

| Input Size (N) | O(N) | O(N²) |
|---:|---:|---:|
| 10 | 10 | 100 |
| 100 | 100 | 10,000 |
| 1,000 | 1,000 | 1,000,000 |
| 10,000 | 10,000 | 100,000,000 |
| 100,000 | 100,000 | 10,000,000,000 |

الأرقام في الجدول تمثل معدلات نمو نظرية مبسطة، وليست قياسات فعلية لزمن التنفيذ.

---

## 12. Final Conclusion

تم تحسين خوارزمية Two Sum باستخدام Python Dictionary بدلاً من الاعتماد على حلقتين متداخلتين.

### Achieved Results

- تحسين Time Complexity من O(N²) إلى O(N) بالمتوسط.
- تقليل عدد مرات المرور على القائمة إلى مرور واحد.
- استخدام Dictionary للبحث عن الرقم المكمل.
- إرجاع الفهارس بدلاً من القيم.
- منع استخدام العنصر نفسه مرتين.
- دعم الأعداد السالبة والأصفار والأرقام المكررة.
- التعامل مع القائمة الفارغة وعدم وجود حل.
- الحفاظ على القائمة الأصلية دون تعديل.

### Final Complexity

| Complexity Type | Result |
|---|---|
| Time Complexity | O(N) Average |
| Space Complexity | O(N) |

**الخلاصة الهندسية:**

التحسين لم يعتمد على تقليل عدد التعليمات فقط، بل على تغيير طريقة التفكير في حل المشكلة.

بدلاً من البحث المتكرر عن العنصر الثاني باستخدام Nested Loops، أصبحنا نحسب العنصر المطلوب مباشرة ونستخدم Hash Map للوصول إليه بكفاءة.

هذه المقايضة بين الوقت والمساحة (Time-Space Tradeoff) هي السبب الرئيسي وراء تحسن أداء الخوارزمية.