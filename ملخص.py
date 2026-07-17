# ==========================================
# 1. أنواع البيانات والمدخلات والمخرجات (Data Types, Inputs & Outputs)
# ==========================================

# شرح: هنا نعرف الأنواع الأساسية للبيانات وطريقة طباعتها ونوعها باستخدام type
integer_num = 10          # عدد صحيح (int)
float_num = 10.5          # عدد عشري (float)
text_string = "Hassan"    # نص (str)
boolean_val = True        # قيمة منطقية (bool)

print("--- Data Types ---")
print("Integer:", integer_num, "| Type:", type(integer_num))
print("Float:", float_num, "| Type:", type(float_num))
print("String:", text_string, "| Type:", type(text_string))
print("Boolean:", boolean_val, "| Type:", type(boolean_val))


# شرح: الحتة بتاعت ربط أكثر من حاجة في حاجة واحدة (String Formatting / Concatenation)
# نستخدم حرف f قبل النص لدمج المتغيرات المختلفة داخل نص واحد بسهولة وبدون أخطاء
name = "Mohamed"
age = 17
combined_text = f"Name: {name} | Age: {age} years"
print("\n--- Data Concatenation ---")
print(combined_text)


# شرح: استقبال المدخلات من المستخدم وعرضها على الشاشة
# ملاحظة: مدخلات input() تكون نصية دائماً، لذا نحولها إلى int إذا كنا نريد أرقاماً
print("\n--- User Input ---")
user_name = input("Enter your name here: ")
user_age = int(input("Enter your age here: "))
print(f"Hello {user_name}, your next age will be {user_age + 1}")


# ==========================================
# 2. العمليات الرياضية (Mathematics)
# ==========================================

# شرح: العمليات الحسابية الأساسية في بايثون
a = 15
b = 4

print("\n--- Mathematical Operations ---")
print(f"Addition: {a} + {b} = {a + b}")
print(f"Subtraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Modulus: {a} % {b} = {a % b}")
print(f"Exponent: {a} ** {b} = {a ** b}")


# ==========================================
# 3. القوائم (Lists)
# ==========================================

# شرح: القائمة تستخدم لتخزين عناصر متعددة في متغير واحد، ويمكن تعديلها
my_list = ["Ahmed", "Ali", "Mahmoud"]

print("\n--- Lists ---")
print("Full List:", my_list)
print("First element (index 0):", my_list[0])

# إضافة عنصر جديد للقائمة
my_list.append("Hassan")
print("After adding a new element:", my_list)

# تعديل عنصر
my_list[1] = "Ihab"
print("After updating the second element:", my_list)


# ==========================================
# 4. الشروط (If, Elif, Else)
# ==========================================

# شرح: التحكم في سير البرنامج بناءً على الشروط المنطقية
score = 85

print("\n--- Conditions ---")
if score >= 90:
    print("Grade: Excellent")
elif score >= 75:
    print("Grade: Very Good")
elif score >= 50:
    print("Grade: Pass")
else:
    print("Grade: Fail")


# ==========================================
# 5. الحلقات التكرارية (For & While Loops)
# ==========================================

print("\n--- For Loop ---")
# شرح: استخدام for لتكرار الأمر عدد مرات محدد (هنا من 1 إلى 5)
for i in range(1, 6):
    print(f"Iteration number: {i}")

print("\n--- Iterating through a list using For ---")
for item in my_list:
    print(f"Current name in the list: {item}")


print("\n--- While Loop ---")
# شرح: التكرار بناءً على شرط، يستمر طالما أن الشرط صحيح
counter = 1
while counter <= 3:
    print(f"Counter value in while is: {counter}")
    counter += 1  # زيادة العداد لتجنب الحلقة اللانهائية


# ==========================================
# 6. العشوائيات (Random Module)
# ==========================================

import random  # استدعاء مكتبة العشوائيات

print("\n--- Random Module ---")
# توليد رقم صحيح عشوائي بين 1 و 100
random_int = random.randint(1, 100)
print(f"Random integer: {random_int}")

# توليد رقم عشري عشوائي بين 0 و 1
random_float = random.random()
print(f"Random float between 0 and 1: {random_float}")

# اختيار عنصر عشوائي من قائمة
random_choice = random.choice(my_list)
print(f"Random name choice from the list: {random_choice}")


# ==========================================
# 7. مكتبة السلحفاة وعرض الشاشه (Turtle Graphics)
# ==========================================

import turtle  # استدعاء مكتبة الرسم

# شرح: هذا الجزء سيفتح نافذة منفصلة للرسم على الشاشة.
# قمت بوضعه داخل تعليق تفادياً لتعطيل الكود النصي، يمكنك تفعيله بمسح علامات (#)

# # إعداد الشاشة والنافذة
window = turtle.Screen()
window.title("Turtle Drawing Window")
window.setup(width=600, height=600) # تحديد حجم الشاشة

# # إنشاء السلحفاة وإعداد خصائصها
t = turtle.Turtle()
t.shape("turtle")
t.color("blue")
t.speed(3) # سرعة الحركة

# # رسم مربع باستخدام حلقة for
for _ in range(4):
    t.forward(100) # تم تصحيح القيمة ليكون مربعاً منطقياً
    t.right(90)    # تم تصحيح الزاوية ليكون مربعاً منطقياً

#إبقاء النافذة مفتوحة حتى تضغط عليه  
window.exitonclick()

# ==========================================
# 8. الفئات والكائنات - نظام السيارات (Classes & Objects)
# ==========================================

# شرح: هنا ننشئ "القالب الموحد" (Class) الذي يمثل أي سيارة في اللعبة
# هذا السطر المربوط بمجموعة بيانات مختلفة لكل سيارة
class Car:
    # دالة البناء (__init__) هي التي تستقبل البيانات المختلفة لكل سيارة عند إنشائها
    def __init__(self, name, speed, color):
        self.name = name       # اسم السيارة
        self.speed = speed     # سرعتها القصوى
        self.color = color     # لون السيارة

    # شرح: هذه الدالة (Method) تتبع القالب وتُستخدم لطباعة بيانات السيارة كاملة بسطر واحد
    def show_info(self):
        print(f"🚗 New car in the game -> Type: {self.name} | Top Speed: {self.speed} km/h | Color: {self.color}")


print("\n--- Creating cars with uniform print (GTA-style) ---")

# شرح: الآن ننشئ السيارات (Objects) المختلفة بمرور سطر واحد فقط لكل سيارة ببياناتها
car1 = Car("Infernus", 320, "Red")
car2 = Car("Sultan", 240, "Blue")
car3 = Car("Cheetah", 300, "Black")

# شرح: تحتها مباشرة نقوم بالطباعة عبر استدعاء الدالة الموحدة لكل سيارة
car1.show_info()
car2.show_info()
car3.show_info()


# ==========================================
# 9. دمج السيارات داخل قائمة Loop & Classes
# ==========================================

print("\n--- Storing cars in a list and printing with For Loop ---")

# شرح: يمكننا وضع تلك السيارات (الكائنات) داخل قائمة واحدة لتنظيمها أكثر
garage = [car1, car2, car3]

# شرح: نمر عبر القائمة بـ For Loop ونطبع بيانات كل سيارة تلقائياً
for car in garage:
    print(f"The car currently available in the garage is: {car.name}")