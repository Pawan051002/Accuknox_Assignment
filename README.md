# **Accuknox Django Assignment**

**Project Overview**

This project demonstrates the behavior of Django Signals and implements a custom Python Iterator using a Rectangle class.

The assignment covers:

1. Whether Django Signals are synchronous or asynchronous by default.
2. Whether Django Signals run in the same thread as the caller.
3. Whether Django Signals execute within the same database transaction as the caller.
4. Implementation of a Rectangle class with iterator functionality.

---

## **Question 1: Are Django Signals Synchronous or Asynchronous by Default?**

### **Approach**

A post_save signal was attached to the TestModel model.
A delay of 5 seconds was intentionally introduced inside the signal receiver using:
time.sleep(5)
If Django signals are synchronous, the HTTP response should wait until the signal completes.
If Django signals are asynchronous, the response should be returned immediately.

### **Code**

**signals.py**

<img width="500" height="500" alt="image" src="https://github.com/user-attachments/assets/31701b99-2712-422c-8217-5649bbbac3ec" />

**views.py**

<img width="500" height="500" alt="image" src="https://github.com/user-attachments/assets/f8de522f-9553-446f-8140-74511ec6a49d" />

**Terminal Output**

<img width="975" height="294" alt="image" src="https://github.com/user-attachments/assets/63936290-5762-4632-a8a7-7392c3a4c5fd" />

**Browser Output**

<img width="975" height="548" alt="image" src="https://github.com/user-attachments/assets/0887251f-2cd5-4171-8b55-aaf1607eaeb7" />



### **Conclusion**

The browser response was delayed until the signal receiver completed execution.
The request took approximately 5 seconds, matching the delay introduced inside the signal handler.
This indicates that signal execution blocked the request until completion.
Django signals execute synchronously by default.
The caller waits for the signal receiver to complete before continuing execution.

---

## **Question 2: Do Django Signals Run in the Same Thread as the Caller?**

### **Approach**

Thread IDs were printed from:
1. View function
2. Signal receiver

Python's:
threading.get_ident()
was used to retrieve thread identifiers.
If both IDs are identical, the signal executes in the same thread.


### **Code**
**views.py**

<img width="545" height="473" alt="image" src="https://github.com/user-attachments/assets/36dbcc9e-9d47-4f6e-bb77-d8f65f8a56b0" />

**signals.py**

<img width="680" height="509" alt="image" src="https://github.com/user-attachments/assets/af437d48-10fb-4f10-882b-26f0cf02ed6c" />

**Terminal Output**

<img width="775" height="280" alt="image" src="https://github.com/user-attachments/assets/f3b0e1ca-dd5e-4cc6-9044-2f64124f15b7" />

**Browser Output**

<img width="975" height="548" alt="image" src="https://github.com/user-attachments/assets/1c811a19-b5fb-4e76-9e54-e89cc7bf0090" />


### **Conclusion**
The thread ID printed by the view and signal receiver were identical.
No separate thread was created by Django.
Django signals run in the same thread as the caller by default.

---

## **Question 3: Do Django Signals Run in the Same Database Transaction as the Caller?**

### **Approach**

A transaction was created using:
transaction.atomic()

Inside the transaction:
1. A new object was created.
2. A post_save signal was triggered.
3. The signal counted visible records.
4. An exception was raised intentionally to force rollback.

### **Code**

**views.py**

<img width="613" height="595" alt="image" src="https://github.com/user-attachments/assets/c5a8694a-f66b-4603-8ab3-3a30fe1df012" />

**signals.py**

<img width="680" height="509" alt="image" src="https://github.com/user-attachments/assets/8014b0c4-a915-4582-b7a8-843dc87e9373" />

**Terminal Output**

<img width="975" height="337" alt="image" src="https://github.com/user-attachments/assets/3390eb98-0de9-4183-8a7e-27ae37af8aed" />

**Browser Output**

<img width="975" height="548" alt="image" src="https://github.com/user-attachments/assets/e78205ba-770c-4bc4-aebf-09f54d2599e8" />


### **Conclusion**

The signal was able to access the newly created record before the transaction committed.
After rollback, the record disappeared from the database.
Django signals execute within the same database transaction as the caller by default.

---

## **Rectangle Class with Iterator Functionality**

### **Approach**

A custom iterator was implemented using Python's iterator protocol.
Implemented methods:
1. __iter__()
2. __next__()

The iterator returns:
1. Length
2. Width


### **Code**

**rectangle.py**

<img width="577" height="502" alt="image" src="https://github.com/user-attachments/assets/cd488a47-c0fb-48f3-83de-e0d319759f51" />

**views.py**

<img width="675" height="633" alt="image" src="https://github.com/user-attachments/assets/6b6683e3-ed59-4c0a-918a-f50921e1e417" />

**urls.py**

<img width="975" height="357" alt="image" src="https://github.com/user-attachments/assets/bcb8c653-268b-4cb2-9943-6015fb0de645" />

**Browser Output**

<img width="975" height="548" alt="image" src="https://github.com/user-attachments/assets/b9d0e32e-1ca9-4eb3-a8fe-7c4219ded6f4" />


### **Conclusion**

Iterating over the Rectangle object returns:
10
5
The first iteration returns the length.
The second iteration returns the width.
The Rectangle class successfully implements Python's iterator protocol and returns dimensions one at a time.
