# 🍋 Little Lemon Reservation System

## 🇬🇧 English Version

A simple **restaurant reservation web application** built with **Django** and **MySQL**.  
This project allows customers to make table bookings online and enables the restaurant admin to view and manage all reservations.

---

### 🎯 Project Purpose

The goal of this project is to demonstrate how to build a **complete reservation system** using Django — from database modeling to frontend interaction via Fetch API.

This system represents an online booking page for the **Little Lemon Restaurant**, where users can:
- Enter their name
- Choose a reservation date
- Select a time slot
- Submit the form to book a table

The data is stored in the MySQL database and dynamically displayed on the page using JavaScript and Fetch API.

---

### 🧩 Features

✅ Add bookings with **Name, Date, and Time**  
✅ Prevent **duplicate bookings** for the same date and time  
✅ Display all bookings for a selected date using **JSON API**  
✅ Automatically select **today’s date** when the form loads  
✅ Display a **“No Booking”** message when there are no reservations  
✅ Use of **Fetch API** for dynamic updates  
✅ Fully integrated with Django Admin for managing bookings  

---

### ⚙️ Technologies Used

- **Backend:** Django 5.2.7  
- **Database:** MySQL  
- **Frontend:** HTML5, CSS3, JavaScript (Fetch API)  
- **Language:** Python  
- **Template Engine:** Django Templates  

---

### 🏗️ Project Structure

```
littlelemon/
│
├── bookings/
│   ├── migrations/
│   ├── static/js/booking.js
│   ├── templates/bookings/booking.html
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
│
├── reservations/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
└── manage.py
```

---

## 🇦🇿 Azərbaycan Dili Versiyası

**Django** və **MySQL** ilə hazırlanmış sadə bir **restoran rezervasiya sistemi**.  
Bu layihə müştərilərə onlayn şəkildə masa sifariş etməyə, restoran administratoruna isə bütün rezervasiyaları görməyə və idarə etməyə imkan verir.

---

### 🎯 Layihənin məqsədi

Layihənin məqsədi Django vasitəsilə tam işlək bir **rezervasiya sistemi** qurmağı nümayiş etdirməkdir — məlumat bazasının yaradılmasından tutmuş, Fetch API vasitəsilə frontend ilə qarşılıqlı əlaqəyə qədər.

Sistem **Little Lemon** restoranı üçün onlayn masa sifarişi səhifəsini təmsil edir. İstifadəçilər burada:
- Öz adını daxil edir,
- Rezervasiya tarixini seçir,
- Müvafiq saatı qeyd edir,
- Formu göndərərək masa sifarişi edə bilirlər.

Məlumatlar **MySQL** bazasında saxlanılır və **JavaScript + Fetch API** vasitəsilə səhifədə dinamik şəkildə göstərilir.

---

### 🧩 Xüsusiyyətlər

✅ Ad, tarix və saatla rezervasiya əlavə etmək  
✅ Eyni tarix və saat üçün **təkrarlanan rezervasiyaların qarşısını almaq**  
✅ Seçilmiş tarix üçün bütün rezervasiyaları **JSON API** ilə göstərmək  
✅ Form açıldıqda **bugünkü tarixin avtomatik seçilməsi**  
✅ Rezervasiya yoxdursa **“No Booking”** mesajının çıxması  
✅ **Fetch API** vasitəsilə dinamik məlumat yenilənməsi  
✅ Rezervasiyaların **Django admin paneli** vasitəsilə idarə olunması  

---

### ⚙️ İstifadə olunan texnologiyalar

- **Backend:** Django 5.2.7  
- **Məlumat bazası:** MySQL  
- **Frontend:** HTML5, CSS3, JavaScript (Fetch API)  
- **Proqramlaşdırma dili:** Python  
- **Template mühərriki:** Django Templates  

---

### 📖 Qısa yekun

Bu layihə Django vasitəsilə **tam funksional restoran rezervasiya sistemi** qurmağı nümayiş etdirir.  
İstifadəçi ad, tarix və saat daxil etməklə masa sifariş edir, admin isə bu sifarişləri idarə edə bilir.  
Layihə həm backend (Django + MySQL), həm də frontend (HTML + JS + Fetch API) qarşılıqlı əlaqəsini göstərir.

---

👤 **Author / Müəllif:** Fuad Mikayılov  
Frontend & Django Developer — Azərbaycan
